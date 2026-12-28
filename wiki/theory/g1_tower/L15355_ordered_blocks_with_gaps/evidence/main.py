"""Check the two returns at 445 and the finite prices of L15355.

Run uv run --no-sync python wiki/theory/g1_tower/L15355_ordered_blocks_with_gaps/evidence/main.py
from the repository root. Both modes check the same data in a few seconds.
Use integers and exact rationals with python-flint for the projection.
The finite checks do not establish transcendence or eventual supply.
"""

from __future__ import annotations

from fractions import Fraction
from math import ceil, prod
from pathlib import Path

from flint import fmpq_mat, fmpz_poly

from tools import Checker, evidence_parser

ASSETS = Path(__file__).resolve().parent / 'assets'
RHO = Fraction(2, 3)
BASE = [0, 0, 0, 0, 1, 2, 0, 4, 0, 0, 8, 0, 0, 0, 16, 96, 512, 0]


def valuation(x: int) -> int:
    """Use only on nonzero coefficients or positive states."""
    return (x & -x).bit_length() - 1


def coefficients(checker: Checker) -> list[int]:
    """Compute ten returns from the gap rule and compare the explicit series."""
    x, scale = 31, 1
    f = [0]
    for j in range(1, 172):
        r = valuation(3 * x + 1) - 1
        p = (3 * x + 1) >> (r + 1)
        block, offset = divmod(j - 2, 17)
        bit = int(block in (1, 4, 8))
        h = 2 - bit if offset == 14 else 0
        if h and (x != 445 or p != 167 or h >= valuation(p + 1)):
            raise ArithmeticError('illegal return branch')
        f.append(scale * (2**r - 1))
        scale <<= r + h
        x = ((p + 1) >> h) - 1
        if offset == 16:
            if x != 47 or scale != 1024 ** (block + 1):
                raise ArithmeticError('wrong common return')

    # The ones in the first ten positions end 01, 001 and 0001.
    other = BASE[:16] + [0, 768]
    expected = [0, 0]
    for k, bit in enumerate('0100100010'):
        word = BASE if bit == '0' else other
        expected.extend(c * 1024**k for c in word[1:])
    checker.check('series through degree 171', f == expected)
    sums = [1 + sum(f[:k + 1]) for k in range(18)]
    checker.check('first nonpower', all(t & (t - 1) == 0 for t in sums[:17]) and sums[17] == 640)
    return f


def prices(checker: Checker, f: list[int], n: int) -> None:
    """Rebuild the full profile and the contact rows at one of the two orders."""
    powers = [fmpz_poly(f) ** j for j in range(1, 5)]
    columns = [(j, a) for j in range(1, 5) for a in range(n - 1)]
    rows = [
        [int(powers[j - 1][i - a]) for j, a in columns]
        for i in range(n, 2 * n - 2)
    ]
    mu = min(
        max(2 * n - 2, i) + valuation(int(power[i]))
        for power in powers
        for i in range(n, len(f))
        if power[i]
    )
    prefix = sum(c * RHO**i for i, c in enumerate(f[:n]))
    allowance = Fraction(2**mu, 3 ** (n - 1)) / (32**4 + max(1, prefix) ** 4)
    checker.check(f'complete profile at {n}', mu < len(f) and mu == {40: 87, 72: 170}[n])

    if n == 72:
        d = prod(1 + sum(map(abs, row)) for row in rows)
        h = 3565360
        checker.check('box side', (h - 1) ** 214 < d <= h**214)
        checker.check('threshold at 72', ceil(allowance) == 189912812284)
        checker.check('strict supply', len(columns) * h == 1012562240 < allowance)
        return

    checker.check('threshold at 40', ceil(allowance) == 37)
    q = list(map(int, (ASSETS / 'contact.txt').read_text().split()))
    lam = list(map(int, (ASSETS / 'multipliers.txt').read_text().split()))
    if not checker.check('dimensions', len(q) == len(columns) == 156 and len(lam) == 38):
        return

    # Eliminate Q_0 on each basis monomial, then evaluate at Y = -32.
    weights = [2**i * 3 ** (39 - i) for i in range(40)]
    w = [
        weights[a] * (-32) ** j
        - sum(weights[i] * int(powers[j - 1][i - a]) for i in range(a, 40))
        for j, a in columns
    ]
    g = 2**92
    checker.check('value divisor', all(
        (v - sum(b * row[t] for b, row in zip(lam, rows, strict=True))) % g == 0
        for t, v in enumerate(w)
    ))

    # Build the witness as polynomials, independently of the matrix evaluation.
    polys = [fmpz_poly(q[i:i + 39]) for i in range(0, 156, 39)]
    high = sum(p * power for p, power in zip(polys, powers, strict=True))
    head = fmpz_poly([-high[i] for i in range(40)])
    checker.check('contact below 78', all((head + high)[i] == 0 for i in range(78)))
    value = sum(
        weights[i] * int(poly[i]) * (-32) ** j
        for j, poly in enumerate([head, *polys])
        for i in range(40)
    )
    checker.check('attained divisor', value == g == sum(a * b for a, b in zip(w, q, strict=True)))
    checker.check('upper price', sum(map(abs, q)) == 216036)

    matrix = fmpq_mat(rows)
    col = fmpq_mat([w]).transpose()
    gram = matrix * matrix.transpose()
    residual = col - matrix.transpose() * gram.solve(matrix * col)
    checker.check('perpendicular residual', matrix * residual == fmpq_mat(38, 1))
    peak = max(abs(residual[i, 0]) for i in range(156))
    checker.check('dual lower price', 97839 * peak < g <= 97840 * peak)


def main() -> int:
    """Both modes replay both orders."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    f = coefficients(checker)
    for n in (40, 72):
        prices(checker, f, n)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
