"""Check dimensions and row moments by exact expansion of products of minors.

Run with uv run --no-sync python and this file from the repository root.
Both runs take a few seconds or less. The quick run uses fewer degrees.
This checks finite polynomial spaces, not the hyperplane hypothesis or
the count of exceptional scales.
"""

from collections import defaultdict
from itertools import combinations, combinations_with_replacement, permutations

from tools import Checker, evidence_parser


def expand(product):
    """Index variables by (row, column) and monomials by sorted tuples."""
    poly = {(): 1}
    for rows in product:
        result = defaultdict(int)
        for order in permutations(rows):
            inversions = sum(i > j for i, j in combinations(order, 2))
            sign = (-1) ** inversions
            terms = tuple((i, j) for j, i in enumerate(order))
            for monomial, coefficient in poly.items():
                result[tuple(sorted(monomial + terms))] += sign * coefficient
        poly = result
    return {key: value for key, value in poly.items() if value}


def insert(poly, pivots):
    """Use integer row operations to test independence over the rationals."""
    while poly:
        first = min(poly)
        if first not in pivots:
            pivots[first] = poly
            return True
        row = pivots[first]
        a, b = row[first], poly[first]
        delta = {key: a * value for key, value in poly.items()}
        for key, value in row.items():
            delta[key] = delta.get(key, 0) - b * value
        poly = {key: value for key, value in delta.items() if value}
    return False


def verify(d, size, expected, check):
    choices = list(combinations(range(d), size))
    designated = choices[len(choices) // 2]
    counts = [1]
    for r, dimension in enumerate(expected, 1):
        products = combinations_with_replacement(choices, r)
        pivots = {}
        powers = []
        degrees = []
        for product in sorted(products, key=lambda p: -p.count(designated)):
            if insert(expand(product), pivots):
                powers.append(product.count(designated))
                degrees.append([sum(i in rows for rows in product) for i in range(d)])
        label = f'{d} by {size}, {r} factors'
        count = len(pivots)
        check.check(f'{label}, dimension {dimension}', count == dimension, str(count))
        tails = [sum(a >= t for a in powers) for t in range(1, r + 1)]
        check.check(f'{label}, multiplicity tails', tails == counts[::-1], str(tails))
        counts.append(count)

        # Center the degrees after multiplying by d. Compare every covariance.
        centered = [[d * x - size * r for x in row] for row in degrees]
        check.check(f'{label}, means', all(sum(col) == 0 for col in zip(*centered)))
        target = count * size * (d - size) * (r + d) * r
        for i in range(d):
            for j in range(i, d):
                moment = sum(row[i] * row[j] for row in centered)
                check.check(
                    f'{label}, covariance {i}, {j}',
                    (d**2 - 1) * moment == target * (d * (i == j) - 1),
                    str(moment),
                )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    for d, size, expected in (
        (2, 1, [2, 3, 4, 5]),
        (3, 2, [3, 6, 10, 15]),
        (4, 2, [6, 20, 50, 105, 196, 336]),
        (5, 3, [10, 50, 175]),
    ):
        verify(d, size, expected[:2] if args.quick else expected, check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
