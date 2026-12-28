"""Compare exact block products and strip binary prefixes on visits to five.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15546_gaussian_correlations_of_block_differences/evidence/main.py
Both modes take a few seconds or less. The full run uses dates 0 through 6,
degrees through 4, lengths 1, 2, 5, and prefixes through 8. The quick run
stops at date 3, degree 3, and prefix length 5. No limit or miss is tested.
"""

from __future__ import annotations

from fractions import Fraction
from functools import cache
from itertools import pairwise

from tools import Checker, evidence_parser


@cache
def path(x: int, n: int) -> tuple[int, int]:
    """Compute both the site and its prefix count."""
    total = 0
    for _ in range(n):
        total += x % 2
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return x, total


def products(check: Checker, n: int, h: int, degree: int) -> None:
    """Compare cuts at every threshold against normalized pair gaps."""
    q = 1 << n
    widths = [3**j * h for j in range(degree + 1)]
    counts = [path(u, n)[1] for u in range(q)]

    @cache
    def gap(d: int, r: int) -> int:
        return sum(abs(d + counts[(3**d * u + r) % q] - counts[u]) for u in range(q))

    # Pair distances use the map carrying the first row to the second.
    @cache
    def cross(i: int, j: int) -> Fraction:
        if i > j:
            return cross(j, i)
        size = widths[i] * widths[j] * q
        return Fraction(
            sum(
                gap(j - i, (w - 3 ** (j - i) * v) % q)
                for v in range(widths[i])
                for w in range(widths[j])
            ),
            size,
        )

    # Compute the first differences directly on the common fair input.
    columns = []
    for x in range(q):
        for s in range(1, n + degree + 1):
            means = [
                Fraction(
                    sum(j + counts[(3**j * x + v) % q] >= s for v in range(width)),
                    width,
                )
                for j, width in enumerate(widths)
            ]
            columns.append([b - a for a, b in pairwise(means)])

    label = f'date {n}, length {h}'
    pair_formula = True
    block_formula = True
    for i in range(degree):
        for j in range(i, degree):
            gram = sum(c[i] * c[j] for c in columns) / q
            pair_formula = pair_formula and 2 * gram == (
                cross(i, j + 1) + cross(i + 1, j) - cross(i, j) - cross(i + 1, j + 1)
            )
            k = j + 1
            square = sum(sum(c[i:k]) ** 2 for c in columns) / q
            block_formula = block_formula and 2 * square == (
                2 * cross(i, k) - cross(i, i) - cross(k, k)
            )
    check.check(f'{label}, all first difference inner products', pair_formula)
    check.check(f'{label}, all sums on consecutive degrees', block_formula)


@cache
def visit(x: int) -> int:
    """On this sample reaching five or reaching one decides the mark."""
    for _ in range(1000):
        if x in (1, 5):
            return int(x == 5)
        x = path(x, 1)[0]
    raise ValueError('undecided visit to five')


def lifts(check: Checker, depth: int) -> None:
    """Compare every binary residue with its affine image."""
    q = 1 << depth
    offsets = [path(r, depth) for r in range(q)]
    check.check(
        f'depth {depth}, all intercepts in range',
        all(0 <= v < 3**j for v, j in offsets),
    )
    paths = marks = True
    for r, (v, j) in enumerate(offsets):
        for x in range(6, 22):
            start = q * x + r
            image = 3**j * x + v
            paths = paths and path(start, depth) == (image, j)
            marks = marks and visit(start) == visit(image)
    check.check(f'depth {depth}, all prefix lifts', paths)
    check.check(f'depth {depth}, visits away from the defect', marks)


def main() -> int:
    """Run every case of the selected grid."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    last, degree, depth = (3, 3, 5) if args.quick else (6, 4, 8)
    for n in range(last + 1):
        for h in (1, 2, 5):
            products(check, n, h, degree)
    for k in range(1, depth + 1):
        lifts(check, k)
    check.check(
        'defect at five survives when included', visit(5) == 1 and visit(8) == 0
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
