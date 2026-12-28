"""Test four algebraic steps of the simultaneous scale bound.

Run at the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15365_simultaneous_sparse_scales/evidence/main.py
Both modes take a few seconds or less with tools and python-flint.
Exact integer matrices test the elimination minor in two variables,
dependent cuts, quotient weights and matching in two blocks. Neither
mode reaches the eventual bounds (7) and (8).
"""

from __future__ import annotations

from itertools import combinations, permutations, product
from math import prod

from flint import fmpz_mat, fmpz_poly

from tools import Checker, evidence_parser


def check_minor(checker: Checker, r: int, s: int) -> None:
    """Use one fixed square minor at every value of the extra parameter."""
    # Equations X^r Y^s, (X-1)^r (Y-1)^s, (X-U)^r.
    x = fmpz_poly([0, 1])
    box = list(product(range(3 * r), range(3 * s)))

    def columns(u: int) -> list[list[int]]:
        rows = []
        for a, b in (
            (x**r, x**s),
            ((x - 1) ** r, (x - 1) ** s),
            ((x - u) ** r, fmpz_poly([1])),
        ):
            for i, j in product(range(2 * r), range(3 * s - b.degree())):
                f, g = a * x**i, b * x**j
                rows.append([int(f[k] * g[h]) for k, h in box])
        return rows

    matrix, _, rank = fmpz_mat(columns(2)).transpose().rref()
    pivots = [
        next(j for j, entry in enumerate(row) if entry)
        for row in matrix.tolist()[:rank]
    ]
    name = f'elimination at degrees {r},{s}'
    if not checker.check(
        f'{name}, spanning and extra columns',
        rank == len(box) and sum(j >= 8 * r * s for j in pivots) == 2 * r * s,
    ):
        return

    def determinant(u: int) -> int:
        rows = columns(u)
        return int(fmpz_mat([rows[j] for j in pivots]).det())

    # Each of (0,1) and (1,0) contributes r times the local length rs.
    power = r * r * s
    value = determinant(2)
    checker.check(
        f'{name}, both root multiplicities',
        value != 0
        and all(
            2**power * determinant(u) == value * (u * (u - 1)) ** power
            for u in range(2 * power + 1)
        ),
    )


def section_length(a: tuple[int, int], b: tuple[int, int]) -> int:
    """Count the monomials left modulo two powers on a transverse plane."""
    # Dehomogenize each graded piece separately.
    z = fmpz_poly([0, 1])
    length = 0
    for d in range(5):
        rows = []
        for form, power in ((a, 3), (b, 2)):
            for i in range(d - power + 1):
                polynomial = fmpz_poly(list(form)) ** power * z**i
                rows.append([polynomial[j] for j in range(d + 1)])
        remaining = d + 1 - (fmpz_mat(rows).rank() if rows else 0)
        if d == 4 and remaining:
            raise ValueError('degree four survives')
        length += remaining
    return length


def check_cuts(checker: Checker) -> None:
    """Compare the extreme coordinate bases with all prefix and suffix ranks."""
    # Tabulate all possible transverse sections of (a.x)^3 = (b.x)^2 = 0.
    lengths = {
        (a, b): section_length(a, b)
        for a, b in permutations(((1, 0), (0, 1), (1, 1)), 2)
    }
    degrees = (12, 9, 6, 4, 3)
    forms = list(product(range(2), repeat=5))[1:]
    for a, b in permutations(forms, 2):
        kernel, dimension = fmpz_mat([a, b]).nullspace()
        rows = kernel.tolist()
        costs = []
        for j in range(1, 5):
            loss = fmpz_mat(rows[:j]).rank() + fmpz_mat(rows[j:]).rank() - dimension
            costs.append((degrees[j - 1], degrees[j], loss))

        # A coordinate basis omits exactly two positions with invertible minor.
        pairs = [
            (i, j) for i, j in combinations(range(5), 2) if a[i] * b[j] != a[j] * b[i]
        ]
        omitted = [degrees[i] * degrees[j] for i, j in pairs]
        top = prod(left**loss for left, _, loss in costs)
        bottom = prod(right**loss for _, right, loss in costs)
        # Powers three and two have local length six and weight at least 1/6.
        checker.check(
            f'cut identity and length bounds at {a}, {b}',
            dimension == 3
            and min(omitted) * top == max(omitted) * bottom
            and all(lengths[(a[i], a[j]), (b[i], b[j])] == 6 for i, j in pairs)
            and all(p <= 6 * 12**2 and 9 * p >= 6 for p in omitted)
            and top <= 36**2 * bottom,
        )


def check_weights(checker: Checker) -> None:
    """Project the three weight filtrations onto common quotients."""
    t = fmpz_poly([0, 1])
    one = fmpz_poly([1])
    for r in range(2, 6):
        flags = []
        for high, low in ((one, t), (t, one), (one + t, one)):
            basis = [high**k * low ** (r - k) for k in range(r + 1)]
            rows = [[f[i] for i in range(r + 1)] for f in basis]
            flags.extend(rows[k:] for k in range(1, r + 1))

        # Each positive integer level contributes its image dimension.
        vectors = list(product(range(2), repeat=r + 1))[1:]
        for a, b in combinations(vectors, 2):
            total = sum(fmpz_mat([a, b, *flag]).rank() - 2 for flag in flags)
            checker.check(
                f'quotient weight at degree {r} modulo {a}, {b}',
                2 * total >= 3 * r * (r - 1),
            )


def check_matching(checker: Checker) -> None:
    """Match normalized derivatives on two lines in a product of binary forms."""
    # Along (1,0) and (1,-1) use local coordinates Y=t and Y=t-1.
    t = fmpz_poly([0, 1])
    one = fmpz_poly([1])
    orders = sorted(
        (9 * i + 10 * j, i, j)
        for i, j in product(range(11), range(10))
        if 9 * i + 10 * j <= 90
    )
    size = len(orders)
    lower = sum(d < 90 for d, _, _ in orders)
    zero = [0] * size
    ranks = []
    equations = []
    for place, (high, low, threshold) in enumerate(
        ((one, t, 91), (t, one, 1), (one + t, one, 1))
    ):
        images = []
        for i, j in product(range(11), range(10)):
            if 9 * i + 10 * j < threshold:
                continue
            left = high**i * low ** (10 - i)
            right = (high**j * low ** (9 - j))(t - 1)
            row = [int(left[k] * right[h]) for _, k, h in orders]
            images.append(row)
            # Store the two differences and the first image at the lower cutoff.
            negative = [-v for v in row]
            if place == 0:
                equations.append(row + zero + row[:lower])
            elif place == 1:
                equations.append(negative + row + zero[:lower])
            else:
                equations.append(zero + negative + zero[:lower])
        ranks.append(fmpz_mat(images).rank())

    checker.check(
        'three retained ranks at the closed cutoff',
        (size, lower) == (56, 54) and ranks == [54, 55, 55],
    )
    difference_rank = fmpz_mat([row[: 2 * size] for row in equations]).rank()
    surviving = fmpz_mat(equations).rank() - difference_rank
    checker.check(
        'matching images visible at the lower cutoff',
        surviving == 52 and 2 * surviving >= lower,
    )


def main() -> int:
    """Run all four examples in either mode."""
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    for r, s in product(range(1, 4), repeat=2):
        check_minor(checker, r, s)
    check_cuts(checker)
    check_weights(checker)
    check_matching(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
