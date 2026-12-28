#!/usr/bin/env python3
"""Exact checks for L14706 (the spread bound of L14465 with exponent 25/6).

Notation is that of L14465: D = d log2 3, and the coefficient of log2 t
in the new bound is D/log2(e D) - 31/6. It is positive exactly when
3^(6d) > (e D)^31, since 2^(6D) = 3^(6d).

What is checked:

 1. Rational bounds: 2718/1000 < e < 11/4 from the exponential series,
    and 15849/10000 < log2 3 < 8/5 from 3^10000 > 2^15849 and 3^5 < 2^8.
 2. Depth 22: 3^132 5^31 > 484^31, so 3^132 > ((11/4) 22 (8/5))^31 >
    (e D)^31 and the coefficient is positive. It stays positive for all
    larger d because x/log2(e x) increases for x > 1.
 3. Depth 21: 3^126 < ((2718/1000) 21 (15849/10000))^31 < (e D)^31, so
    the coefficient is negative there.
 4. The constants: 53 + 1 = 54 in the new bound, and the leading
    coefficient of ln R grows by the factor (133/10)/(25/6) = 3.192.

The option --quick is accepted and changes nothing.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L14706_unit_toll_spread_from_depth_twenty_two/evidence/main.py

The run takes well under a second. The program uses Python integers and
fractions and the repository checker, reads no input and writes no file.
Exit status 0 means every check passed.

All four checks are finite facts the proof uses.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from math import factorial

from tools import Checker, evidence_parser

E_LOW = Fraction(2718, 1000)
E_HIGH = Fraction(11, 4)
THETA_LOW = Fraction(15849, 10000)
THETA_HIGH = Fraction(8, 5)


def check_bounds(checker: Checker) -> None:
    """Check 1: rational bounds for e and log2 3."""
    partial = sum(Fraction(1, factorial(k)) for k in range(8))
    checker.check('2718/1000 < sum_(k <= 7) 1/k! < e', partial > E_LOW)
    # e < sum_(k <= 3) 1/k! + (1/4!) (1 + 1/5 + 1/25 + ...) = 8/3 + 1/24 * 5/4
    head = sum(Fraction(1, factorial(k)) for k in range(4))
    checker.check(
        'e < 8/3 + (1/24)(5/4) < 11/4', head + Fraction(1, 24) * Fraction(5, 4) < E_HIGH
    )
    checker.check('3^10000 > 2^15849, so log2 3 > 15849/10000', 3**10000 > 2**15849)
    checker.check('3^5 < 2^8, so log2 3 < 8/5', 3**5 < 2**8)


def check_depths(checker: Checker) -> None:
    """Checks 2 and 3: the sign of the coefficient at depths 22 and 21."""
    checker.check(
        '(11/4) 22 (8/5) = 484/5', Fraction(484, 5) == E_HIGH * 22 * THETA_HIGH
    )
    checker.check(
        'd = 22: 3^132 5^31 > 484^31, so the coefficient is positive',
        3**132 * 5**31 > 484**31,
    )
    checker.check(
        'd = 21: 3^126 < (2.718 * 21 * 1.5849)^31, so the coefficient is negative',
        (E_LOW * 21 * THETA_LOW) ** 31 > 3**126,
    )


def check_constants(checker: Checker) -> None:
    """Check 4: the constants of the bound and of the asymptotic."""
    checker.check('53 + 1 = 54', 53 + 1 == 54)
    checker.check(
        '(133/10)/(25/6) = 3.192',
        Fraction(133, 10) / Fraction(25, 6) == Fraction(3192, 1000),
    )
    checker.check('25/6 + 1 = 31/6', Fraction(25, 6) + 1 == Fraction(31, 6))


def main() -> int:
    """Run every check and return the exit status."""
    evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_bounds(checker)
    check_depths(checker)
    check_constants(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
