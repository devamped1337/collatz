"""Check signed sums with exact arithmetic.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15610_coprime_divisors_at_a_prescribed_ratio/evidence/main.py
Add --quick for a small sample. Allow a few seconds locally.
These finite tests do not establish the limiting assertions.
"""

from collections import Counter
from itertools import combinations, product
from math import prod
from tools import Checker, evidence_parser


def check_sums(quick):
    """Compare convolution with direct counts of collisions and shifts."""
    checks = 0
    for indices in combinations(range(2, 8 if quick else 13), 4):
        counts = Counter({0: 1})
        for i in indices:
            updated = Counter()
            for total, count in counts.items():
                for sign in (-1, 0, 1):
                    updated[total + sign * i] += count
            counts = updated
        # A sign difference d has 3 - abs(d) representations.
        collisions = sum(
            (
                prod((3 - abs(d) for d in diff))
                for diff in product(range(-2, 3), repeat=len(indices))
                if not sum((d * i for d, i in zip(diff, indices, strict=True)))
            )
        )
        if collisions != sum((v**2 for v in counts.values())):
            raise ArithmeticError(
                'failed check for collisions == sum((v ** 2 for v in counts.values()))'
            )
        for shift in range(-4, 5):
            a, b = (49, 46)
            if counts[shift - a + b] != sum(
                (
                    sum((d * i for d, i in zip(row, indices, strict=True))) + a - b
                    == shift
                    for row in product((-1, 0, 1), repeat=len(indices))
                )
            ):
                raise ArithmeticError('failed check for the shifted signed-sum count')
        checks += 1
    return checks


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    count = check_sums(args.quick)
    checker.check('supports', count == (15 if args.quick else 330), str(count))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
