"""Check winner changes, pair cancellation and the shifted prefix identity.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15978_duration_deficit_at_unit_targets/evidence/main.py
Use --quick for 12 rows instead of 48. Expect seconds or less with tools,
standard Python integers and fractions. These finite examples use the
comparison in L14166 and do not test either asymptotic theorem.
"""

from fractions import Fraction
from math import gcd

from tools import Checker, evidence_parser


def forward(x, depth):
    """Return the odd site and duration after exactly depth odd returns."""
    h = 0
    for _ in range(depth):
        x = 3 * x + 1
        gap = (x & -x).bit_length() - 1
        x >>= gap
        h += gap
    return x, h


def winners(y, depth):
    """Test the single possible source at each duration from L14166 (1)."""
    row = [(y, 0)]
    for i in range(1, depth + 1):
        z, h = row[-1]
        candidates = []
        for duration in range(i, h + 5):
            x = ((z << duration) - 1) // (3 << h)
            if gcd(x, 6) == 1 and forward(x, i) == (y, duration):
                candidates.append((x, duration))
        row.append(min(candidates, key=lambda p: Fraction(p[0], 1 << p[1])))
    return row


def window(check, row, j):
    """Compare all prefixes in (4) and check each complete direct pair."""
    z, h = row[j]
    total = 23 * z - 11
    terms = []
    changes = []
    for t in range(j):
        x, u = row[j + t]
        y, v = row[j + t + 1]
        change = Fraction(2) ** (v - u)
        beta = change * x - 3 * y
        term = 3**t * Fraction(2) ** (h - v) * (11 * change - 23 * beta - 33)
        total += term
        expected = 3 ** (t + 1) * Fraction(2) ** (h - v) * (23 * y - 11)
        check.check(f'prefix at {row[0][0]}, {j}, {t}', total == expected)
        terms.append(term)
        changes.append(v - u)
        if changes[-2:] == [2, 3]:
            w = 23 * row[j + t - 1][0] - 11
            check.check(
                f'pair at {row[0][0]}, {j}, {t}',
                terms[-2] + term == 0 and 32 * w == 9 * (23 * y - 11),
            )


def compare(check, y, depth):
    row = winners(y, depth)
    for i, (x, h) in enumerate(row[1:], start=1):
        z, previous = row[i - 1]
        beta = Fraction(2) ** (h - previous) * z - 3 * x
        check.check(f'change at {y}, {i}', 0 < beta <= 1 and 2 * h <= 5 * i + 12)
    for j in range(1, depth // 2 + 1):
        window(check, row, j)
    return row


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    limit, depth, runs = (30, 8, 3) if args.quick else (120, 16, 9)
    rows = {}
    for y in range(2, limit):
        if gcd(y, 6) == 1:
            rows[y] = compare(check, y, depth)
    check.check('ordinary target count', len(rows) == (9 if args.quick else 39))
    check.check('smaller rival', forward(19, 2) == (11, 4) and rows[11][2] == (37, 5))
    check.check('duration decrease', rows[19][3:5] == [(709, 10), (59, 8)])
    for k in range(runs):
        modulus = 3 ** (2 * k + 9)
        power = 1 << (5 * k + 3)
        rhs = 67 * power - 13 * 3 ** (2 * k + 3)
        y = rhs * pow(736 * power, -1, modulus) % modulus
        if y % 2 == 0:
            y += modulus
        n = 8 + 2 * k
        row = compare(check, y, n)
        check.check(f'equality at {n}', 2 * row[n][1] == 5 * n + 12)
        start = 23 * row[2][0] - 11
        end = 23 * row[2 + 2 * k][0] - 11
        check.check(f'whole block at {n}', 9**k * end == 32**k * start)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
