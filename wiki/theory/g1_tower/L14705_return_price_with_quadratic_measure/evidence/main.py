#!/usr/bin/env python3
"""Exact checks for L14705 (the return price of L3803 with quadratic constants).

Notation is that of L3803: a = log2 3, theta = 49/1000, N and S the total
exponents of a return, x = N - a S > 0 and Lambda = 1 - 3^S/2^N.

What is checked:

 1. The constants. log2(16460/ln 2) < 14.54 and
    log2(16460/ln 3) < 13.88, while log2(16460/ln 3) > 13.87, so 13.87
    is not a valid rounding. Also 54 - (25/6) log2 a < 51.24, using
    3^10000 > 2^15849.
 2. The comparison with L3803: 12.3 log2 3 > 12.7, so
    2 log2 N + 13.88 < 14.3 log2 N + 1.18 for N >= 3.
 3. Instances. For every S up to 10^4 and the least N with N > a S,
    Lambda > ln 2/(16460 S) and Lambda > 2^(-54) S^(-25/6).
 4. The three retained returns of L3803, with (r, N, S, min K) equal to
    (7, 1539, 971, 183), (94, 24727, 15601, 235) and
    (91, 24727, 15601, 241): Lambda > ln 2/(16460 S), and
    theta kappa < 2 log2 N - log2 h + 13.88 at every floor h <= kappa.

With --quick, check 3 stops at S = 10^3.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L14705_return_price_with_quadratic_measure/evidence/main.py

The full run takes under a minute and the quick run under a second. The
program uses Python integers and fractions and the repository checker,
reads no input and writes no file. Exit status 0 means every check
passed. Logarithms are enclosed between two rationals by the series of
2 atanh(1/3) for ln 2 and of 2 atanh(1/5) for ln(3/2).

Checks 1 and 2 are the finite facts the proof uses. Checks 3 and 4 test
the statement at small sizes; the proof does not use them.
"""

from __future__ import annotations

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

LOG_BITS = 256
INSTANCES = 10**4
QUICK_INSTANCES = 10**3
PRICE = 16460
RETURNS = ((7, 1539, 971, 183), (94, 24727, 15601, 235), (91, 24727, 15601, 241))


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


def check_constants(checker: Checker, logs: tuple[Fraction, ...]) -> None:
    """Check 1: the constants of the edge and floor bounds."""
    ln2_low, _, ln3_low, ln3_high = logs
    checker.check('log2(16460/ln 2) < 14.54', (PRICE / ln2_low) ** 50 < 2**727)
    checker.check('log2(16460/ln 3) < 13.88', (PRICE / ln3_low) ** 50 < 2**694)
    checker.check(
        'log2(16460/ln 3) > 13.87, so 13.87 is not an upper bound',
        (PRICE / ln3_high) ** 100 > 2**1387,
    )
    checker.check('3^10000 > 2^15849, so a > 15849/10000', 3**10000 > 2**15849)
    checker.check(
        '54 - (25/6) log2 a < 51.24, that is 2^16.56 < a^25',
        2**1656 * 10000**2500 < 15849**2500,
    )


def check_comparison(checker: Checker) -> None:
    """Check 2: the new floor is below that of L3803 from N = 3."""
    checker.check('12.3 log2 3 > 12.7, that is 3^1230 > 2^1270', 3**1230 > 2**1270)


def check_instances(checker: Checker, logs: tuple[Fraction, ...], quick: bool) -> None:
    """Check 3: both lower bounds for Lambda at the least N for each S."""
    ln2_high = logs[1]
    limit = QUICK_INSTANCES if quick else INSTANCES
    holds = True
    power = 1
    for size in range(1, limit + 1):
        power *= 3
        total = power.bit_length()
        gap = 2**total - power
        # Lambda = gap/2^N with N the bit length of 3^S, the least N with 2^N > 3^S
        holds = (
            holds
            and gap * PRICE * size * ln2_high.denominator
            > ln2_high.numerator * 2**total
        )
        holds = holds and gap**6 * 2**324 * size**25 > 2 ** (6 * total)
    checker.check(
        f'Lambda > ln 2/(16460 S) and Lambda > 2^(-54) S^(-25/6) for 1 <= S <= {limit}',
        holds,
    )


def check_returns(checker: Checker, logs: tuple[Fraction, ...]) -> None:
    """Check 4: the retained returns of L3803."""
    ln2_high = logs[1]
    holds = True
    for _, total, size, least in RETURNS:
        gap = 2**total - 3**size
        holds = holds and gap > 0
        holds = (
            holds
            and gap * PRICE * size * ln2_high.denominator
            > ln2_high.numerator * 2**total
        )
        # theta kappa + log2 h < 2 log2 N + 13.88 is hardest at h = kappa
        holds = holds and 2 ** (49 * least) * least**1000 < total**2000 * 2**13880
    checker.check('the three retained returns satisfy both bounds', holds)


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    logs = log_enclosures(LOG_BITS)
    check_constants(checker, logs)
    check_comparison(checker)
    check_instances(checker, logs, args.quick)
    check_returns(checker, logs)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
