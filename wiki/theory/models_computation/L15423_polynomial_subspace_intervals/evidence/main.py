"""Test the rank calculation for the distinguished space over prime fields.

Run with uv run --no-sync python and this file from the repository root.
The full run uses primes through seven and takes a few seconds or less.
The quick run uses two and three. No floating point arithmetic is used.
These finite tests do not verify the height bound or the interval estimate.
"""

from itertools import combinations, permutations, product
from math import prod

from tools import Checker, evidence_parser


def spaces(p):
    """Generate each subspace of the four-dimensional space in echelon form."""
    for size in range(5):
        for pivots in combinations(range(4), size):
            slots = [
                (i, j)
                for i, col in enumerate(pivots)
                for j in range(col + 1, 4)
                if j not in pivots
            ]
            for values in product(range(p), repeat=len(slots)):
                rows = [[int(j == col) for j in range(4)] for col in pivots]
                for (i, j), value in zip(slots, values):
                    rows[i][j] = value
                yield rows


def rank(rows, p):
    basis = {}
    for row in rows:
        vector = [x % p for x in row]
        for i in range(4):
            if not vector[i]:
                continue
            if i not in basis:
                scale = pow(vector[i], -1, p)
                basis[i] = [scale * x % p for x in vector]
                break
            vector = [(x - vector[i] * y) % p for x, y in zip(vector, basis[i])]
    return len(basis)


def determinant(rows):
    return sum(
        (-1) ** sum(a > b for a, b in combinations(order, 2))
        * prod(rows[i][j] for i, j in enumerate(order))
        for order in permutations(range(4))
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    a = [1, 0, 2, 3]
    b = [0, 1, 1, 5]
    planes = []
    for first, second in ((a, b), (b, a)):
        for j in (2, 3):
            planes.append([first, [x + (i == j) for i, x in enumerate(second)]])
    flags = [*planes, [[x + y for x, y in zip(a, b)]]]

    # Differentiate each incidence determinant in the four chart directions.
    jacobian = []
    for plane in planes:
        derivatives = []
        for i, j in product(range(2), (2, 3)):
            rows = [a, b, *plane]
            rows[i] = [int(k == j) for k in range(4)]
            derivatives.append(determinant(rows))
        jacobian.append(derivatives)
    check.check('unit Jacobian determinant', abs(determinant(jacobian)) == 1)

    for p in ((2, 3) if args.quick else (2, 3, 5, 7)):
        counts = [0] * 5
        equality = []
        largest = 0
        for rows in spaces(p):
            t = len(rows)
            counts[t] += 1
            weight = sum(
                4 * (t + len(flag) - rank(rows + flag, p)) - len(flag) * t
                for flag in flags
            )
            largest = max(largest, weight + t)
            if weight + t == 4:
                equality.append(rows)
        lines = (p + 1) * (p**2 + 1)
        planes_count = (p**2 + 1) * (p**2 + p + 1)
        check.check(
            f'p={p}, subspace counts',
            counts == [1, lines, planes_count, lines, 1],
            str(counts),
        )
        check.check(f'p={p}, maximum of weight plus dimension', largest == 4)
        check.check(
            f'p={p}, distinguished plane and all equality spaces',
            any(len(rows) == 2 for rows in equality)
            and all(rank(rows + [a, b], p) == len(rows) for rows in equality),
            str(equality),
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
