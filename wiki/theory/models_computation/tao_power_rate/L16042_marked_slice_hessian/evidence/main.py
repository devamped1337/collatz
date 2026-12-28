"""Check conditional Hessians and covariance for subsets of a random prefix.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16042_marked_slice_hessian/evidence/main.py
Both modes enumerate small subsets and use exact binomial ratios on
larger model mixtures. Quick mode takes smaller grids. Allow a few
seconds with the standard library and tools. These are checks of proof
steps, not of the full start weights or of an asymptotic assertion.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from math import comb

from tools import Checker, evidence_parser


def check_subsets(check: Checker, m: int) -> None:
    """Compare counts and second derivatives with uniform subset formulas."""
    for length in range(2 * m, 2 * m + 5):
        total = comb(length, m)
        selected = 0
        second = 0
        diagonal = 0
        d = [(i % 5) - 2 for i in range(1, length + 1)]
        for subset in combinations(range(length), m):
            selected += sum(i + 1 >= 2 * m for i in subset)
            second += 2 * sum(d[i] * d[j] for i, j in combinations(subset, 2))
            diagonal += sum(d[i] ** 2 for i in subset)
        check.check(
            'mean interval count',
            length * selected == total * m * (length - 2 * m + 1),
        )
        check.check(
            'Hessian by pair inclusion',
            second == comb(length - 2, m - 2) * (sum(d) ** 2 - sum(x * x for x in d)),
        )
        check.check(
            'conditional lower bound',
            (second + diagonal) * length**2 >= total * (m * sum(d)) ** 2,
        )


def check_blocks(check: Checker, width: int, blocks: int) -> None:
    """Mix uniform subsets using the relative fair binomial probabilities."""
    m = width**2
    t = width // (2 * blocks)
    weight = Fraction(1)
    mass = Fraction()
    forms = [Fraction() for _ in range(blocks)]
    left = right = joint = Fraction()
    for r in range(width + 1):
        length = 2 * m + r
        mass += weight
        single = weight * Fraction(m, length)
        pair = single * Fraction(m - 1, length - 1)
        if r >= width // 2:
            left += single
        if r > width // 2:
            right += single
            joint += pair
        for k in range(blocks):
            size = min(2 * t, max(0, r + 1 - 2 * t * k))
            partial = min(size, 2 * t - size)
            forms[k] += pair * (partial**2 - size)
        weight *= Fraction(length + 1, 2 * (length + 1 - m))
    # At most one block is partial, so all mixed entries vanish.
    check.check(f'{blocks} positive directions', all(value > 0 for value in forms))
    check.check('positive covariance', joint * mass > left * right)


def main() -> int:
    """Run the subset and mixture calculations."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    last = 3 if args.quick else 5
    models = [(64, 2)] if args.quick else [(64, 2), (144, 3), (256, 4)]
    print(f'Enumerate degrees 2 to {last}. Mixtures (width, blocks): {models}.')
    for m in range(2, last + 1):
        check_subsets(check, m)
    for width, blocks in models:
        check_blocks(check, width, blocks)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
