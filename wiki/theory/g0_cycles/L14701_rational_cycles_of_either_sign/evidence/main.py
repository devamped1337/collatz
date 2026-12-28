#!/usr/bin/env python3
"""Exact checks for L14701 (rational cycles of either sign and the maps 3x + c).

Notation: T(x) = x/2 for x of even numerator and (3x + 1)/2 for x of odd
numerator, on the rationals of odd denominator. A cycle has n points, K odd
points and mu = min |x|; s is 1 for a cycle of negative points and 0 for a
cycle of positive points; alpha = log2 3 and Lambda = n ln 2 - K ln 3.

What is checked:

 1. Cycles from parity words. For every n <= 16 and every primitive
    binary word of length n with K >= 1 ones, the point rho(w)/(2^n - 3^K)
    is a T-cycle with parity word w. On each such cycle: all points have
    one sign, the odd points of a negative cycle are below -1/3, the
    product identity 2^n prod x = prod (3x + 1) over the odd points holds,
    Lambda has the sign of the points, and (3 mu - s) |Lambda| < K.
 2. Integer cycles of y -> y/2, (3y + c)/2. For every odd c with
    1 <= |c| <= 199 detect repetitions from starts 1 <= |y| <= 1000 within
    10^5 steps, stopping if |y| exceeds 10^40. Discard the zero cycle.
    With x = y/c each remaining cycle is a T-cycle, and the same facts hold;
    the ceilings 3z < 2^53 |c| K^(31/6) (y and c of one sign) and
    3z - |c| < 2^53 |c| K^(31/6) (opposite signs), and the forms with
    8230 K^2/ln 2 and 57 K^2/ln 2, hold for the least |y| = z.
 3. The convergent clause. On every cycle of checks 1 and 2 with
    2 K^2 <= (3 mu - s) ln 2, the fraction n/K in lowest terms is a
    convergent of alpha, below alpha on negative cycles and above it on
    positive ones.
 4. The largest value of (3 mu - s) ln 2 |n/K - alpha| over all these
    cycles is below 1. It is printed with the cycle where it occurs.

With --quick, check 1 stops at n <= 10 and check 2 at |c| <= 29.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L14701_rational_cycles_of_either_sign/evidence/main.py

The full run takes under a minute and the quick run about a second. The
program uses Python integers and fractions and the repository checker,
reads no input and writes no file. Exit status 0 means every check passed.
Logarithms are enclosed between two rationals by the series of
2 atanh(1/3) for ln 2 and of 2 atanh(1/5) for ln(3/2).

These are tests of the statement on small cycles. The proof does not use
them; its only finite inputs are those of L14700 and of Corollary 6.2 of
L13505.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from itertools import product
from math import gcd

from tools import Checker, evidence_parser

WORD_LENGTH = 16
QUICK_WORD_LENGTH = 10
SHIFT_BOUND = 199
QUICK_SHIFT_BOUND = 29
START_BOUND = 1000
LOG_BITS = 256
STEP_CAP = 10**5


def atanh_enclosure(base: int, bits: int) -> tuple[int, int]:
    """Enclose 2^bits * 2 atanh(1/base) between two integers."""
    scale = 2**bits
    lower = 0
    terms = 0
    power = base
    while power <= 4 * scale:
        lower += 2 * scale // ((2 * terms + 1) * power)
        power *= base * base
        terms += 1
    return lower, lower + terms + 1


def log_enclosures(bits: int) -> tuple[Fraction, Fraction, Fraction, Fraction]:
    """Return rational bounds (ln 2 low, ln 2 high, ln 3 low, ln 3 high)."""
    two_low, two_high = atanh_enclosure(3, bits)
    half_low, half_high = atanh_enclosure(5, bits)
    scale = 2**bits
    return (
        Fraction(two_low, scale),
        Fraction(two_high, scale),
        Fraction(two_low + half_low, scale),
        Fraction(two_high + half_high, scale),
    )


def step(x: Fraction) -> Fraction:
    """Apply T to a rational of odd denominator."""
    return x / 2 if x.numerator % 2 == 0 else (3 * x + 1) / 2


def convergents(logs: tuple[Fraction, ...], count: int) -> set[tuple[int, int]]:
    """Return the first count convergents of alpha, from a certified enclosure."""
    ln2_low, ln2_high, ln3_low, ln3_high = logs
    low, high = ln3_low / ln2_high, ln3_high / ln2_low
    a, b, c, d = low.numerator, low.denominator, high.numerator, high.denominator
    found = set()
    previous_p, previous_q, p, q = 1, 0, 0, 1
    for _ in range(count):
        if b == 0 or d == 0 or a // b != c // d:
            raise ValueError('the enclosure is too wide')
        digit = a // b
        if not found:
            p, q = digit, 1
        else:
            previous_p, previous_q, p, q = (
                p,
                q,
                digit * p + previous_p,
                digit * q + previous_q,
            )
        found.add((p, q))
        a, b = b, a - digit * b
        c, d = d, c - digit * d
    return found


class Tally:
    """Collect the outcome of the per-cycle tests."""

    def __init__(
        self: Tally, logs: tuple[Fraction, ...], table: set[tuple[int, int]]
    ) -> None:
        """Store the enclosures and the convergents."""
        self.logs = logs
        self.table = table
        self.signs = {True: 0, False: 0}
        self.failures: dict[str, int] = {}
        self.convergent_cases = 0
        self.worst = (Fraction(0), None)

    def fail(self: Tally, name: str) -> None:
        """Count one failure of a named test."""
        self.failures[name] = self.failures.get(name, 0) + 1

    def cycle(self: Tally, points: list[Fraction], label: object) -> None:
        """Test one cycle given by its points in orbit order."""
        ln2_low, ln2_high, ln3_low, ln3_high = self.logs
        n = len(points)
        odd = [x for x in points if x.numerator % 2]
        count = len(odd)
        negative = points[0] < 0
        self.signs[negative] += 1
        if any((x < 0) != negative or x == 0 for x in points):
            self.fail('one sign')
        if negative and any(x >= Fraction(-1, 3) for x in odd):
            self.fail('odd points below -1/3')
        left, right = Fraction(2**n), Fraction(1)
        for x in odd:
            left *= x
            right *= 3 * x + 1
        if left != right:
            self.fail('product identity')
        if (2**n < 3**count) != negative:
            self.fail('sign of Lambda')
        mu = min(abs(x) for x in points)
        weight = 3 * mu - (1 if negative else 0)
        # an upper bound for |Lambda|
        if negative:
            size = count * ln3_high - n * ln2_low
        else:
            size = n * ln2_high - count * ln3_low
        if not weight * size < count:
            self.fail('(3 mu - s) |Lambda| < K')
        if not weight * ln2_high < 57 * count * count:
            self.fail('3 mu - s < 57 K^2/ln 2')
        if 2 * count * count <= weight * ln2_low:
            self.convergent_cases += 1
            g = gcd(n, count)
            below = 3**count > 2**n
            if (n // g, count // g) not in self.table or below != negative:
                self.fail('convergent clause')
        elif 2 * count * count <= weight * ln2_high:
            self.fail('convergent clause')
        value = weight * size / count
        if value > self.worst[0]:
            self.worst = (value, label)


def word_cycles(tally: Tally, length: int) -> int:
    """Check 1: the cycle of every primitive word of length at most length."""
    seen = 0
    for n in range(1, length + 1):
        for word in product((0, 1), repeat=n):
            count = sum(word)
            if count == 0:
                continue
            rotations = {word[i:] + word[:i] for i in range(n)}
            if len(rotations) < n or word != min(rotations):
                continue
            rho = 0
            ones = 0
            for position, bit in enumerate(word):
                if bit:
                    rho += 3 ** (count - 1 - ones) * 2**position
                    ones += 1
            x = Fraction(rho, 2**n - 3**count)
            points = []
            for bit in word:
                points.append(x)
                if x.numerator % 2 != bit:
                    tally.fail('parity word of rho(w)/(2^n - 3^K)')
                x = step(x)
            if x != points[0]:
                tally.fail('rho(w)/(2^n - 3^K) is periodic')
            tally.cycle(points, ('word', ''.join(map(str, word))))
            seen += 1
    return seen


def integer_cycles(tally: Tally, bound: int, ceilings: list[bool]) -> int:
    """Check 2: the cycles of y -> y/2, (3y + c)/2 for odd c with |c| <= bound."""
    ln2_high = tally.logs[1]
    seen = 0
    for c in range(-bound, bound + 1, 2):
        found = {}
        for start in list(range(1, START_BOUND + 1)) + list(range(-START_BOUND, 0)):
            y = start
            visited = set()
            for _ in range(STEP_CAP):
                if y in visited or abs(y) > 10**40:
                    break
                visited.add(y)
                y = y // 2 if y % 2 == 0 else (3 * y + c) // 2
            if y not in visited:
                continue
            cycle = [y]
            w = y // 2 if y % 2 == 0 else (3 * y + c) // 2
            while w != y:
                cycle.append(w)
                w = w // 2 if w % 2 == 0 else (3 * w + c) // 2
            if 0 not in cycle:
                found[min(cycle)] = cycle
        for cycle in found.values():
            points = [Fraction(y, c) for y in cycle]
            if any(
                step(points[i]) != points[(i + 1) % len(points)]
                for i in range(len(points))
            ):
                tally.fail('x = y/c is a T-cycle')
            tally.cycle(points, ('shift', c, min(cycle, key=abs)))
            count = sum(1 for y in cycle if y % 2)
            z = min(abs(y) for y in cycle)
            same = (cycle[0] > 0) == (c > 0)
            left = 3 * z - (0 if same else abs(c))
            # left < 2^53 |c| K^(31/6), compared as 6th powers
            ceilings.append(left < 0 or left**6 < 2**318 * abs(c) ** 6 * count**31)
            ceilings.append(left * ln2_high < 8230 * abs(c) * count * count)
            seen += 1
    return seen


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    logs = log_enclosures(LOG_BITS)
    tally = Tally(logs, convergents(logs, 40))
    words = word_cycles(tally, QUICK_WORD_LENGTH if args.quick else WORD_LENGTH)
    ceilings: list[bool] = []
    shifts = integer_cycles(
        tally, QUICK_SHIFT_BOUND if args.quick else SHIFT_BOUND, ceilings
    )
    checker.check(
        f'{words} cycles from primitive words and {shifts} integer cycles of 3y + c were tested',
        words > 0 and shifts > 0 and tally.signs[True] > 0 and tally.signs[False] > 0,
        f'{tally.signs[False]} positive, {tally.signs[True]} negative',
    )
    for name in (
        'parity word of rho(w)/(2^n - 3^K)',
        'rho(w)/(2^n - 3^K) is periodic',
        'x = y/c is a T-cycle',
        'one sign',
        'odd points below -1/3',
        'product identity',
        'sign of Lambda',
        '(3 mu - s) |Lambda| < K',
        '3 mu - s < 57 K^2/ln 2',
    ):
        checker.check(f'every cycle: {name}', name not in tally.failures)
    checker.check(
        'the ceilings with 2^53 |c| K^(31/6) and 8230 |c| K^2/ln 2 hold for every integer cycle',
        all(ceilings),
    )
    checker.check(
        f'convergent clause on the {tally.convergent_cases} cycles with 2 K^2 <= (3 mu - s) ln 2',
        'convergent clause' not in tally.failures and tally.convergent_cases > 0,
    )
    worst, where = tally.worst
    checker.check(
        'the largest (3 mu - s) |Lambda| / K is below 1',
        worst < 1,
        f'{float(worst):.6f} at {where}',
    )
    print(f'  largest (3 mu - s) |Lambda| / K: {float(worst):.6f} at {where}')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
