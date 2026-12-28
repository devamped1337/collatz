"""Check reflected rows, their images on the dyadic ray, and the finite recursion.

Run from the repository root with uv run --no-sync python and this file.
Both modes use integers and fractions and take seconds or less. Add --quick
for shorter rows. Neither mode checks convergence or an asymptotic rate.
"""

from collections import Counter
from fractions import Fraction

from tools import Checker, evidence_parser


def first_visits(limit):
    """Scan all odd starts that can reach one with at most limit halvings."""
    rows = [{} for _ in range(limit + 1)]
    for v in range(1, 1 << limit, 2):
        x, t, r = v, 0, 0
        while x != 1 and x << t <= 1 << limit:
            if x % 2:
                x = (3 * x - 1) // 2
                r += 1
            else:
                x //= 2
                t += 1
        if x == 1 and t <= limit:
            rows[t][v] = r
    return rows


def endpoints(y, n, limit):
    """Count admitted inverse lists by excess and exact last value."""
    states = [(y, 0)]
    for _ in range(n):
        previous = []
        for z, t in states:
            for g in range(1, limit - t + 2):
                numerator = (z.numerator << g) - z.denominator
                if numerator % 3 == 0:
                    previous.append(
                        (Fraction(numerator // 3, z.denominator), t + g - 1)
                    )
        states = previous
    return Counter(states)


def finite_recursion(depth, check):
    """Sum every admissible gap by a full period, including its geometric tail."""
    previous = [Fraction(1)]
    for m in range(1, depth + 1):
        modulus = 3**m
        period = 2 * 3 ** (m - 1)
        row = []
        for w in range(modulus):
            value = sum(
                previous[(u // 3) % len(previous)] * (3 << (period - g))
                for g in range(1, period + 1)
                if (u := (w << g) - 1) % 3 == 0
            )
            row.append(Fraction(value, (1 << period) - 1))
        check.check(f'row {m} has mean one', sum(row) == modulus)
        check.check(
            f'shortcut recursion at every address modulo {modulus}',
            all(
                2 * row[w]
                == row[2 * w % modulus]
                + (3 * previous[(2 * w - 1) // 3 % len(previous)] if w % 3 == 2 else 0)
                for w in range(modulus)
            ),
        )
        previous = row


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    limit = 10 if args.quick else 16
    rows = first_visits(limit)
    counts = [len(row) for row in rows]
    print('Reflected rows', counts)
    expected_counts = [1, 0, 1, 0, 1, 1, 2, 2, 5, 7, 10, 14, 22, 36, 54, 70, 105]
    check.check('row sizes', counts == expected_counts[: limit + 1], str(counts))
    check.check('first visit from three', rows[2] == {3: 1})
    check.check(
        'size bound through first visit',
        all(
            v * 4**r <= 3**r << t for t, row in enumerate(rows) for v, r in row.items()
        ),
    )
    for c in (3, 5, 7, 9, 21):
        for n in range(limit + 1):
            expected = Counter(
                ((c << t) - v, t)
                for t, row in enumerate(rows)
                for v, r in row.items()
                if r <= n
            )
            y = c * Fraction(3, 2) ** n - 1
            check.check(
                f'C={c}, depth {n}, endpoints with multiplicity',
                endpoints(y, n, limit) == expected,
            )
    finite_recursion(3 if args.quick else 5, check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
