"""Check the rational cover and the signed crossing formulas.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15853_central_trits_of_a_signed_cut/evidence/main.py
Both modes compute the whole cover using exact fractions. The integer
tests of finite rows take a few seconds or less and do not certify
the asymptotic estimates or the signed history hypothesis.
"""

from collections import Counter
from fractions import Fraction

from tools import Checker, evidence_parser


def cover(check):
    """Propagate the intervals reached after at most twelve steps."""
    good = [
        (Fraction(1, 6), Fraction(2, 9)),
        (Fraction(5, 6), Fraction(8, 9)),
    ]
    for _ in range(12):
        images = sorted(
            ((a + i) / m, (b + i) / m)
            for a, b in good
            for m in (1, 2, 3)
            for i in range(m)
        )
        good = []
        for u, v in images:
            if good and u <= good[-1][1]:
                good[-1] = (good[-1][0], max(v, good[-1][1]))
            else:
                good.append((u, v))
    gaps = [
        (u, v)
        for (_, u), (v, _) in zip([(0, 0), *good], [*good, (1, 1)], strict=True)
        if u < v
    ]
    check.check('number of gaps', len(gaps) == 58)
    centers = {0, 1, 2, 3, 4, 6}
    check.check('tripling', {3 * i % 8 for i in centers} == centers)
    for u, v in gaps:
        check.check(
            f'one center for both ends {u}, {v}',
            any(
                max(abs(u - Fraction(i, 72)), abs(v - Fraction(i, 72)))
                <= Fraction(1, 100000)
                for i in range(73)
                if i % 8 in centers
            ),
        )


def count(i, j, y):
    """Count all inverse words of length i from a positive site y."""
    if not y or j < 0 or j > i:
        return 0
    if not j:
        return 1
    total = count(i - 1, j, 2 * y)
    if y % 3 == 2:
        total += count(i - 1, j - 1, (2 * y - 1) // 3)
    return total


def row(p):
    """Iterate the shortcut on the complete block and cancel at each site."""
    signed = Counter()
    for x in range(1, 2**p + 1):
        y, size = x, 1
        for _ in range(p):
            if y % 2:
                y = (3 * y + 1) // 2
                size *= 3
            else:
                y //= 2
        signed[y, size] += 1 if x % 2 else -1
    return signed


def cuts(check, p, signed, denominator):
    """Compare both cumulative sums including the two sides of a crossing."""
    for b in range(denominator + 1):
        a, r = divmod(b * 2**p, denominator)
        total = int(a % 2 and 3 * r >= denominator)
        for i in range(1, p):
            for j in range(i + 1):
                y, r = divmod(b * 2 ** (p - i) * 3**j, denominator)
                if y % 2 and 3 * r < denominator:
                    total += 2 * count(i - 1, j, y) - count(i, j, y)
        loss = 0
        for j in range(1, p + 1):
            y = b * 3**j // denominator
            loss += max(0, count(p, j, y) - 2 * count(p - 1, j, y))
        ordinary = shifted = 0
        for (y, size), mass in signed.items():
            if y * denominator <= b * size:
                ordinary += mass
            if (y + (mass > 0)) * denominator <= b * size:
                shifted += mass
        check.check(f'ordinary {p}, {b}/{denominator}', total == ordinary)
        check.check(f'shifted {p}, {b}/{denominator}', total - loss == shifted)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    cover(check)
    limit = 6 if args.quick else 10
    for p in range(1, limit + 1):
        signed = row(p)
        for denominator in (24, 27, 35):
            cuts(check, p, signed, denominator)
    print('Checked the full cover and signed crossings through date', limit)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
