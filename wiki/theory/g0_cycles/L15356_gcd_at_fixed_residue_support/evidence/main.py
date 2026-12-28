"""Check the three gcd calculations and the five-term comparison in L15356.

Run uv run --no-sync python wiki/theory/g0_cycles/L15356_gcd_at_fixed_residue_support/evidence/main.py
from the repository root. Full mode covers all positive coprime gap lists
with p < S < 2p and 2^S > 3^p through p = 8, quick mode through p = 5.
Both modes check five larger examples with the standard library and tools.
Allow ten seconds for full mode or three for quick mode. The finite checks
do not prove the limit.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from math import gcd

from tools import Checker, evidence_parser


def boundary(positions: tuple[int, ...], total: int) -> list[int]:
    """Fold a monomial for each odd departure, then multiply by z - 1."""
    p = len(positions)
    exponents = [p * a - i * total for i, a in enumerate(positions)]
    low = min(exponents)
    coefficients = [0] * p
    for exponent in exponents:
        depth, residue = divmod(exponent - low, p)
        coefficients[residue] += 1 << depth
    return [2 * coefficients[-1] - coefficients[0]] + [
        left - right for left, right in zip(coefficients, coefficients[1:])
    ]


def check_word(positions: tuple[int, ...], total: int) -> bool:
    """Compare direct affine iteration, integer evaluation and rational lifts."""
    p = len(positions)
    scale = 1
    offset = 0
    for start, stop in zip(positions, positions[1:] + (total,)):
        offset = 3 * offset + scale
        scale <<= stop - start
    d = scale - 3**p
    expected = gcd(d, offset)
    coefficients = boundary(positions, total)
    w = pow(total, -1, p)
    v = (1 - total * w) // p
    root = pow(2, v, d) * pow(3, w, d) % d
    value = 0
    for coefficient in reversed(coefficients):
        value = (root * value + coefficient) % d
    lifted = Fraction(0)
    for j in range(p):
        exponent, residue = divmod(j * total, p)
        lifted += coefficients[residue] * Fraction(3**j, 1 << exponent)
    return (
        coefficients[0] % 2 == 1
        and (pow(root, p, d) - 2) % d == (pow(root, total, d) - 3) % d == 0
        and (lifted.numerator - value * lifted.denominator) % d == 0
        and gcd(d, value) == gcd(d, lifted.numerator) == expected
    )


def main() -> int:
    """Enumerate cuts without identifying rotations."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    limit = 5 if args.quick else 8
    if args.quick:
        print('Quick mode checks all eligible lists through p = 5 and all five examples.')
    for p in range(3, limit + 1):
        for total in range(p + 1, 2 * p):
            if gcd(total, p) != 1 or 2**total <= 3**p:
                continue
            checker.check(
                f'all cuts at p = {p}, S = {total}',
                all(
                    check_word((0,) + cuts, total)
                    for cuts in combinations(range(1, total), p - 1)
                ),
            )
    for p in (11, 17, 29, 53, 97):
        total = (3**p).bit_length()
        positions = tuple(
            (i * total + p - 1) // p + ((-i * total) % p in (1, 3)) for i in range(p)
        )
        gaps = [b - a for a, b in zip(positions, positions[1:] + (total,))]
        checker.check(
            f'five coefficients and many odd runs at p = {p}',
            min(gaps) >= 1
            and max(gaps) <= 3
            and 2 * sum(g > 1 for g in gaps) >= total - p
            and boundary(positions, total) == [1, -1, 1, -1, 1] + [0] * (p - 5)
            and check_word(positions, total),
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
