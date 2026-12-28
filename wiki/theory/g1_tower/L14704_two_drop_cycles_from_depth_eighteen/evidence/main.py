#!/usr/bin/env python3
"""Exact checks for L14704 (bounded drops with quadratic approximation constants).

Notation is that of L10772 at floor h = 1 with at most R = 2 letters above
the floor: Q = 3^d, theta = log2 3, t is the period, S = 1 + d theta and
M(t) = log2(1 + C (d t)^a). Under L328, (C, a) = (720/ln 2, 133/10).
Under Corollary 6.2 of L13505, for d t <= 2^8192, (C, a) = (16460/ln 2, 1).
A cycle needs t < S M(t) and 3^d - 3 < C (d t)^a.

A period ceiling T is certified when, with L the integer part of
T/S_+, 2^L > 1 + C_+ (d T)^a and d T >= 3. Here S_+ = 1 + 317 d/200 > S
and C_+ >= C uses ln 2 > 693/1000. Then M(T) < T/S, and M(t)/t decreases
from T on, so t < T. The depth is excluded when 3^d - 3 >= C_+ (d T)^a.

What is checked:

 1. The rational bounds 693/1000 < ln 2 and 3^200 < 2^317.
 2. For every depth 18 <= d <= 999: the least certified ceiling T_1
    under L328 has d T_1 <= 2^8192, and the least certified ceiling T_2
    under the constants of Corollary 6.2 has 3^d - 3 >= C_+ d T_2.
 3. The tail. For d >= 1000, t < d^2 under L328, because
    1000 > 16.05 + 63.84 log2 1000 and 1 + 317 d/200 <= 1.6 d; and
    3^1000 - 3 > 1039 * 1000^(399/10) with 1039 > 720/ln 2.
 4. Controls. At d = 17 the constants of Corollary 6.2 do not exclude
    the depth, and under L328 alone d = 212 is not excluded while
    d = 213 is, which reproduces the cutoff of L10772.

With --quick, check 2 stops at d = 120.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L14704_two_drop_cycles_from_depth_eighteen/evidence/main.py

The full run takes a few seconds and the quick run about a second.
The program uses Python integers and fractions and the repository
checker, reads no input and writes no file. Exit status 0 means every
check passed. The power 133/10 is handled through tenth powers. Each
least ceiling is found by checking the starts of constant-power intervals.

Checks 1 to 3 are the finite facts the proof uses. Check 4 shows where
the method stops; the proof does not use it.
"""

from __future__ import annotations

import sys
from collections.abc import Callable
from fractions import Fraction

from tools import Checker, evidence_parser

LN2_LOW = Fraction(693, 1000)
THETA_HIGH = Fraction(317, 200)
FIRST_DEPTH = 18
LAST_DEPTH = 999
QUICK_LAST_DEPTH = 120
TAIL_DEPTH = 1000
RHIN = Fraction(720) / LN2_LOW
QUADRATIC = Fraction(16460) / LN2_LOW


def period_sum(depth: int) -> Fraction:
    """Return S_+ = 1 + 317 d/200."""
    return 1 + THETA_HIGH * depth


def certified_rhin(depth: int, ceiling: int) -> bool:
    """Return whether t < ceiling is certified under L328."""
    power = int(ceiling / period_sum(depth))
    value = Fraction(2**power - 1)
    # 2^L - 1 > C (dT)^(133/10), compared through tenth powers
    return (
        depth * ceiling >= 3
        and value > 0
        and value**10 > RHIN**10 * (depth * ceiling) ** 133
    )


def certified_quadratic(depth: int, ceiling: int) -> bool:
    """Return whether t < ceiling is certified under Corollary 6.2."""
    power = int(ceiling / period_sum(depth))
    return depth * ceiling >= 3 and 2**power - 1 > QUADRATIC * depth * ceiling


def least_ceiling(depth: int, certified: Callable[[int, int], bool]) -> int:
    """Inspect the first integer in each interval of constant floor."""
    # Both right-hand sides increase with the candidate. Only a jump of
    # floor(T / S_+) can turn failure into success. Power zero always fails.
    step = period_sum(depth)
    power = 1
    while True:
        first = (step.numerator * power + step.denominator - 1) // step.denominator
        if certified(depth, first):
            return first
        power += 1


def excluded_rhin(depth: int, ceiling: int) -> bool:
    """Return whether 3^d - 3 >= C_+ (d T)^(133/10) under L328."""
    return (3**depth - 3) ** 10 >= RHIN**10 * (depth * ceiling) ** 133


def excluded_quadratic(depth: int, ceiling: int) -> bool:
    """Return whether 3^d - 3 >= C_+ d T under Corollary 6.2."""
    return 3**depth - 3 >= QUADRATIC * depth * ceiling


def check_bounds(checker: Checker) -> None:
    """Check 1: the rational bounds for ln 2 and log2 3."""
    # ln 2 = 2 atanh(1/3) > 2 (1/3 + 1/81 + 1/1215)
    lower = 2 * (Fraction(1, 3) + Fraction(1, 81) + Fraction(1, 1215))
    checker.check('693/1000 < 2 (1/3 + 1/81 + 1/1215) < ln 2', lower > LN2_LOW)
    checker.check('3^200 < 2^317, so log2 3 < 317/200', 3**200 < 2**317)


def check_depths(checker: Checker, quick: bool) -> None:
    """Check 2: every depth from 18 to 999."""
    last = QUICK_LAST_DEPTH if quick else LAST_DEPTH
    holds = True
    largest = 0
    for depth in range(FIRST_DEPTH, last + 1):
        first = least_ceiling(depth, certified_rhin)
        holds = holds and certified_rhin(depth, first) and depth * first <= 2**8192
        second = least_ceiling(depth, certified_quadratic)
        holds = (
            holds
            and certified_quadratic(depth, second)
            and excluded_quadratic(depth, second)
        )
        largest = max(largest, depth * first)
    checker.check(
        f'every depth {FIRST_DEPTH} <= d <= {last} is excluded, with d T_1 <= 2^8192',
        holds,
        f'largest d T_1 = {largest}',
    )


def check_tail(checker: Checker) -> None:
    """Check 3: the depths from 1000 on."""
    # 1000 > 16.05 + 63.84 log2 1000 iff 2^((1000 - 16.05)/63.84) > 1000
    checker.check(
        '1000 > 16.05 + 63.84 log2 1000, that is 2^983.95 > 1000^63.84',
        2**98395 > 1000**6384,
    )
    checker.check(
        '1 + 317 d/200 <= 1.6 d for d >= 1000',
        period_sum(TAIL_DEPTH) <= Fraction(8, 5) * TAIL_DEPTH,
    )
    checker.check(
        '720/ln 2 + 1 < 2^10.03, so M(d^2) < 10.03 + 39.9 log2 d',
        (RHIN + 1) ** 100 < 2**1003,
    )
    checker.check(
        '16.05 >= 1.6 * 10.03',
        Fraction(1605, 100) >= Fraction(8, 5) * Fraction(1003, 100),
    )
    checker.check(
        '63.84 = 1.6 * 39.9', Fraction(6384, 100) == Fraction(8, 5) * Fraction(399, 10)
    )
    checker.check(
        '63.84/ln 2 < 1000, so d - 63.84 log2 d increases from 1000',
        Fraction(6384, 100) / LN2_LOW < TAIL_DEPTH,
    )
    checker.check('720/ln 2 < 1039', RHIN < 1039)
    checker.check(
        '3^1000 - 3 > 1039 * 1000^(399/10), through tenth powers',
        (3**TAIL_DEPTH - 3) ** 10 > 1039**10 * TAIL_DEPTH**399,
    )
    # (d/1000)^39.9 <= exp(39.9 (d - 1000)/1000) <= 3^(d - 1000) since 39.9/1000 < ln 3,
    # and ln 3 = ln 2 + 2 atanh(1/5) > 693/1000 + 2/5
    checker.check(
        '39.9/1000 < 693/1000 + 2/5 < ln 3, so 3^d/d^39.9 increases from 1000',
        Fraction(399, 10000) < LN2_LOW + Fraction(2, 5),
    )


def check_controls(checker: Checker) -> None:
    """Check 4: where the method stops."""
    checker.check(
        'the quadratic test can fail after its first success at depth 59',
        least_ceiling(59, certified_quadratic) == 3025
        and not certified_quadratic(59, 3100)
        and certified_quadratic(59, 3119),
    )
    checker.check(
        'the first ceiling under L328 at depth 39 is 16772',
        least_ceiling(39, certified_rhin) == 16772,
    )
    ceiling = least_ceiling(17, certified_quadratic)
    checker.check(
        'd = 17 is not excluded by the constants of Corollary 6.2',
        not excluded_quadratic(17, ceiling),
        f'T_2 = {ceiling}',
    )
    low = least_ceiling(212, certified_rhin)
    high = least_ceiling(213, certified_rhin)
    checker.check(
        'd = 212 is not excluded under L328 alone',
        not excluded_rhin(212, low),
        f'T_1 = {low}',
    )
    checker.check(
        'd = 213 is excluded under L328 alone',
        excluded_rhin(213, high),
        f'T_1 = {high}',
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_bounds(checker)
    check_depths(checker, args.quick)
    check_tail(checker)
    check_controls(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
