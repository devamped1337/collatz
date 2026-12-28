#!/usr/bin/env python3
"""Finite checks for L14648: starts whose first descent is late, on every interval.

T is the shortcut map and D(x) is the least j >= 1 with T^j(x) < x. For
q = floor(44 h/25) the proof shows that a start x >= q with D(x) > q has at
least p_0 q odd terms among its first q terms, with p_0 = 15773/25000, once
q >= 39566. It then counts such starts on every set of 2^h consecutive integers
with the certificate of L13632 and gets the exponent nu below.

Checks, in exact integer and rational arithmetic:

1. nu = (44/25) (523769205109/10^12 + 1/10^6) is 5761472256199/6250000000000,
   and nu < 92183557/10^8.
2. 2^485 > 3^306, so 306/485 < log_3 2; and 306/485 > p_0.
3. (7/5)^100 < 3^31, so log_3(7/5) < 31/100.
4. e < 2744/1000 = (7/5)^3, from the series of e with a bound for its tail.
5. q (306/485 - p_0) >= 31/100 at q = 39566, and not at q = 39565.
6. The step from the late descent to the count of odd terms, on small starts:
   for every start q <= x < 2^bits and every q <= 35 with D(x) > q, the odd
   count a among the first q terms has 7 3^a > 5 2^q.

The program also prints, for 4 <= h <= bits, the largest number of starts with
D(x) > 44 h/25 in an aligned block of 2^h integers below 2^bits. These counts
are at sizes far below the threshold of the claim, which is not effective, so
they give no evidence for it. No check reads them.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L14648_late_first_descents_on_every_interval/evidence/main.py

Runtime: about half a minute; with --quick the starts stop at 2^14.
"""

from __future__ import annotations

from fractions import Fraction
from math import factorial

from tools import Checker, evidence_parser

HORIZON = Fraction(44, 25)
DENSITY = Fraction(15773, 25000)
RATE = Fraction(523769205109, 10**12)
SLACK = Fraction(1, 10**6)
CLAIMED = Fraction(92183557, 10**8)
LAMBDA_LOW = Fraction(306, 485)
THRESHOLD = 39566
LAST_DEADLINE = 35


def shortcut(x: int) -> int:
    """Return T(x)."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def check_constants(chk: Checker) -> None:
    """Check the exponent and the enclosures of the proof."""
    nu = HORIZON * (RATE + SLACK)
    chk.check(
        'nu = 5761472256199/6250000000000', nu == Fraction(5761472256199, 6250000000000)
    )
    chk.check('nu < 0.92183557', nu < CLAIMED)
    chk.check('2^485 > 3^306', 2**485 > 3**306)
    chk.check('306/485 > p_0', LAMBDA_LOW > DENSITY)
    chk.check('(7/5)^100 < 3^31', 7**100 < 3**31 * 5**100)
    # e < sum_(k <= n) 1/k! + 1/(n! n)
    n = 20
    e_upper = sum(Fraction(1, factorial(k)) for k in range(n + 1)) + Fraction(
        1, factorial(n) * n
    )
    chk.check(
        'e < 2744/1000 = (7/5)^3', e_upper < Fraction(2744, 1000) == Fraction(7, 5) ** 3
    )
    gap = LAMBDA_LOW - DENSITY
    chk.check(
        'q (306/485 - p_0) >= 31/100 exactly from q = 39566',
        THRESHOLD * gap >= Fraction(31, 100) > (THRESHOLD - 1) * gap,
    )


def first_terms(x: int) -> tuple[int, list[int]]:
    """Return min(D(x), LAST_DEADLINE + 1) and the odd counts through it."""
    counts, odd, y = [0], 0, x
    for j in range(1, LAST_DEADLINE + 2):
        odd += y % 2
        counts.append(odd)
        y = shortcut(y)
        if y < x:
            return j, counts
    return LAST_DEADLINE + 1, counts


def check_starts(chk: Checker, bits: int) -> None:
    """Check the odd-count step and print the counts in aligned blocks."""
    good, tested = True, 0
    late = [[] for _ in range(bits + 1)]
    for h in range(4, bits + 1):
        late[h] = [0] * 2 ** (bits - h)
    for x in range(1, 2**bits):
        descent, counts = first_terms(x)
        for q in range(1, min(descent, x + 1)):
            if q <= LAST_DEADLINE:
                tested += 1
                good = good and 7 * 3 ** counts[q] > 5 * 2**q
        for h in range(4, bits + 1):
            if descent > HORIZON * h:
                late[h][x >> h] += 1
    chk.check(
        f'7 3^a > 5 2^q on {tested} pairs with q <= x and D(x) > q', good and tested > 0
    )
    for h in range(4, bits + 1):
        bound = 2 ** float(CLAIMED * h)
        print(
            f'  h = {h}: at most {max(late[h])} late starts per block, against 2^(0.92183557 h) = {bound:.1f}'
        )


def main() -> int:
    """Run every check."""
    args = evidence_parser(__doc__ or 'Check the steps of L14648.').parse_args()
    chk = Checker()
    bits = 14 if args.quick else 20
    check_constants(chk)
    check_starts(chk, bits)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
