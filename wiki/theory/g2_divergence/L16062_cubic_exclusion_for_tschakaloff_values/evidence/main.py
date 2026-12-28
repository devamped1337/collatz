"""Check centered single-value determinants and the expanding word.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16062_cubic_exclusion_for_tschakaloff_values/evidence/main.py
Exact integers, rational numbers, python-flint polynomials, and repository
tools. Both modes take a few seconds or less. Use --quick to stop the
polynomial tests at size six instead of nine. Finite identities do not
establish asymptotic dominance or exclude algebraic values.
"""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import combinations
from math import prod

from flint import fmpq, fmpq_mat, fmpz_poly

from tools import Checker, evidence_parser


def triangular(j: int) -> int:
    """Return the exponent of the homogeneous solution."""
    return j * (j + 1) // 2


def determinant(n: int, z: int, x: int) -> fmpz_poly:
    """Sum signed minors of the first rows after clearing powers of z."""
    h = n // 3
    u = fmpz_poly([0, 1])
    entries = {-1: fmpz_poly([x * z**h])}
    for s in range(-1, -h, -1):
        entries[s - 1] = u ** (-s) * (entries[s] + z ** (s + h))
    for s in range(2 * n - 1 - h):
        entries[s] = u**s * entries[s - 1] - z ** (s + h)

    minors = {0: fmpz_poly([1])}
    for i in range(n):
        extended = {}
        for mask, minor in minors.items():
            for j in range(n):
                if mask & (1 << j):
                    continue
                sign = (-1) ** (mask >> j).bit_count()
                new = mask + (1 << j)
                term = sign * minor * entries[i + j - h]
                extended[new] = extended.get(new, 0) + term
        minors = extended
    return minors[(1 << n) - 1]


def check_polynomials(check: Checker, n: int) -> None:
    """Check the factors at zero and roots of unity as polynomial divisors."""
    h = n // 3
    upper = sum(triangular(2 * i - h) for i in range(n))
    b = sum(min(i, h) * (2 * h - 1 - min(i, h)) for i in range(n))
    check.check(f'upper degree n={n}', 18 * upper == 7 * n**3 - 6 * n**2 - 3 * n)
    check.check(f'zero order n={n}', 3 * b == h * (h - 1) * (8 * h - 1))
    divisor = fmpz_poly([0, 1]) ** b
    for m in range(1, n + 1):
        power = sum(max(0, n - m * (k + (k + 1) // 2)) for k in range(1, n + 1))
        costs = [sum(i // m for i in range(d)) for d in range(n + 1)]
        best = min(costs[n - d] + 2 * costs[d] for d in range(n + 1))
        check.check(f'minor costs n={n}, m={m}', power == best)
        divisor *= fmpz_poly.cyclotomic(m) ** power
    for z in (-3, 2):
        values = [determinant(n, z, x) for x in range(n + 1)]
        check.check(
            f'upper degree attained n={n}, z={z}',
            max(value.degree() for value in values) == upper,
        )
        check.check(
            f'polynomial divisibility n={n}, z={z}',
            all(value % divisor == 0 for value in values),
        )


def check_expansion(check: Checker, n: int, q: fmpq, z: fmpq) -> None:
    """Compare a finite tail matrix with the signed sum of squared alternants."""
    h = n // 3
    levels = range(1, n + 3)
    values = {
        s: sum(z ** (s + r) * q ** (-triangular(r) - s * r) for r in levels)
        for s in range(-h, 2 * n - 1 - h)
    }
    direct = fmpq_mat([[values[i + j - h] for j in range(n)] for i in range(n)]).det()
    total = fmpq(0)
    for subset in combinations(levels, n):
        weights = prod(z**r * q ** (h * r - triangular(r)) for r in subset)
        det = prod(q ** (-s) - q ** (-r) for r, s in combinations(subset, 2))
        total += weights * det**2
    check.check(
        f'tail expansion n={n}, q={q}, z={z}',
        direct != 0 and direct == z ** (n * (n - 1 - h)) * total,
    )
    cost = sum(triangular(j) + (2 * (n - j) - h) * j for j in range(1, n + 1))
    check.check(f'first cost n={n}, q={q}', 3 * cost == n**2 * (n + 1))


def check_word(check: Checker, offset: int) -> None:
    """Compare the truncated single series with inverse branches at its fixed point."""
    unit, spacer = '110' * 3 + '10', '101'
    a, k, count = 2, 3, 4

    def apply(word: str, x: Q) -> Q:
        for bit in word:
            x = (3 * x + offset) / 2 if bit == '1' else x / 2
        return x

    slope = Q(3 ** unit.count('1'), 2 ** len(unit))
    other = Q(3 ** spacer.count('1'), 2 ** len(spacer))
    y = apply(unit, Q(0)) / (1 - slope)
    gamma = apply(spacer, y) - y
    z = slope ** (-a) / other
    value = sum(z**j * slope ** (-k * triangular(j)) for j in range(count))
    word = ''.join(unit * (a + j * k) + spacer for j in range(count))
    x = y
    for bit in reversed(word):
        x = (2 * x - offset) / 3 if bit == '1' else 2 * x
    check.check(
        f'expanding word c={offset}',
        slope > 1 and gamma != 0 and x == y - gamma * z * value,
    )


def main() -> int:
    """Check the finite comparisons and both signs."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    upper = sum((Q(1, j * j) for j in range(1, 7)), Q(1, 6))
    check.check('upper bound on zeta', upper < Q(5, 3))
    lower = Q(1, 54) + (Q(1, 4) + Q(1, 25) + Q(1, 24)) / 10
    degree = Q(13, 18) / (Q(7, 18) - Q(8, 81) - lower)
    check.check(
        'degree threshold', lower == Q(2791, 54000) and degree == Q(117000, 38627)
    )
    check.check(
        'expanding word range',
        3**2966 < 2**4701 and 3 < Q(21 * 4701, 11 * 2966) < degree,
    )
    for n in (3, 6) if args.quick else (3, 6, 9):
        check_polynomials(check, n)
        for q, z in ((fmpq(-2), fmpq(3, 2)), (fmpq(-3, 2), fmpq(-2))):
            check_expansion(check, n, q, z)
    for offset in (1, -5):
        check_word(check, offset)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
