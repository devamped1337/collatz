"""Check exact basis volumes and complementary minors at low degrees.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15528_signed_differences_of_exponential_labels/evidence/main.py
Both modes use rational matrices in python-flint and take a few seconds
or less. These are algebraic controls, not tests of asymptotic estimates.
"""

from math import comb

from flint import fmpq as Q
from flint import fmpq_mat as Matrix

from tools import Checker, evidence_parser

R, H, P, A, GAMMA = 6, Q(1, 3), Q(5, 7), Q(2, 3), Q(1, 11)


def indices(n):
    return [(i, j) for i in range(n + 1) for j in range(n + 1 - i)]


def ordinary(x, y, n):
    return [Q(x) ** i * Q(y) ** j for i, j in indices(n)]


def bounded(x, y, n, e):
    u = Q(x + 1, R)
    v = (y - 2 - P * (x + 1)) / H
    z = (v - A * u**2 - GAMMA * u * v) / e
    return [u ** (i % 2) * v**j * z ** (i // 2) for i, j in indices(n)]


def volume(check, n, e):
    """Interpolate the ordinary monomials on a triangular grid."""
    x = Matrix([ordinary(i, j, n) for i, j in indices(n)])
    b = Matrix([bounded(i, j, n, e) for i, j in indices(n)])
    change = (b.inv() * x).transpose()
    count = sum(comb(n - 2 * r + 2, 2) for r in range(1, n // 2 + 1))
    expected = (R * H) ** comb(n + 2, 3) * (e / A) ** count
    check.check(f'basis volume at degree {n}, e={e}', abs(change.det()) == expected)
    return x, b, change


def minor(matrix, columns):
    return Matrix(
        [[matrix[i, j] for j in columns] for i in range(matrix.nrows())]
    ).det()


def test_factor(check, d, n, e):
    """Use 2x^d + 3x - 5y. Its degree drops modulo two."""
    x, b, change = volume(check, n, e)
    _, _, lower = volume(check, n - d, e)
    grid = indices(n)
    selected = [k for k, (i, _) in enumerate(grid) if i >= d]
    other = [k for k, (i, _) in enumerate(grid) if i < d]

    def multiples(values, basis):
        rows = []
        for i, j in grid:
            coeff = 2 * i**d + 3 * i - 5 * j
            rows.append([coeff * v for v in basis(i, j, n - d)])
        return (values.inv() * Matrix(rows)).transpose()

    cx = multiples(x, ordinary)
    c = multiples(b, lambda i, j, m: bounded(i, j, m, e))
    name = f'd={d}, n={n}, e={e}'
    check.check(f'multiplication matrix {name}', cx * change == lower * c)
    points = [(i, (2 * i**d + 3 * i) // 5) for i in range(5, 5 * len(other) + 1, 5)]
    ex = Matrix([ordinary(i, j, n) for i, j in points])
    ev = Matrix([bounded(i, j, n, e) for i, j in points])
    check.check(f'evaluation matrix {name}', ex == ev * change.transpose())

    numerator, denominator = minor(ex, other), minor(cx, selected)
    ratio = abs(numerator / denominator)
    check.check(f'integral multiplier {name}', ratio > 0 and ratio.denominator == 1)
    transformed = abs(minor(ev, other))
    predicted = ratio * abs(minor(c, selected) * lower.det() / change.det())
    check.check(f'complementary minors {name}', transformed == predicted > 0)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    for d in (2, 3):
        for n in range(d + 1, d + (2 if args.quick else 4)):
            for e in (Q(1, 5), Q(1, 125)):
                test_factor(check, d, n, e)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
