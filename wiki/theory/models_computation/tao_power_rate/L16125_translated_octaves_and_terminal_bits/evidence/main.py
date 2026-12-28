"""Check short floor crossings, terminal cuts, and phase integrals.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16125_translated_octaves_and_terminal_bits/evidence/main.py
Use Python integers, fractions, and the shared evidence tools.
Allow a few seconds. Quick mode reduces the range of starts.
No test of the probabilistic inputs, escape, or asymptotic limits.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import pairwise

from tools import Checker, evidence_parser


def lift(x: int) -> int:
    """Apply one lifted step."""
    return 3 * x + (x & -x)


def trajectory(x: int, n: int) -> list[int]:
    """List lifted sites from zero to n."""
    row = [x]
    for _ in range(n):
        row.append(lift(row[-1]))
    return row


def check_cuts(check: Checker, limit: int) -> None:
    """Compare the bits and signed upper bounds to exact iteration."""
    for t, expected in enumerate(([], [], [8], [], [64, 80], [240]), start=1):
        hits = [m for m in range(1, 3 ** (t - 1)) if lift(m) >= 3**t]
        check.check(f'first crossing {t}', hits == expected)
    for x, first in ((3968, 0), (4097, 1)):
        row = trajectory(x, 7)
        check.check('same lift', row[-1] == 137 << 16)
        check.check('different bits', 2 + x.bit_length() - row[1].bit_length() == first)
    previous = {}
    for x in range(1, limit + 2):
        row = trajectory(x, 20)
        bits = [2 + a.bit_length() - b.bit_length() for a, b in pairwise(row)]
        for n in range(3, 21):
            y = row[n]
            unit = 1 << (y.bit_length() - 1)
            a, c = bits[n - 3], bits[n - 1]
            first = y == unit and row[n - 1] != (row[n - 1] & -row[n - 1])
            if y != unit:
                check.check(
                    f'floors {x},{n}',
                    all(
                        (y // 3**j).bit_length() == row[n - j].bit_length()
                        for j in range(1, min(n, 6) + 1)
                    ),
                )
            split = int(unit < y and (8 * y < 9 * unit or 16 * y > 27 * unit))
            code = 16 * y // unit
            check.check('first bit', a == split + first)
            check.check('last bit', c == (code >= 24) == (2 * y > 3 * unit))
            for precision in (4, 5, 9):
                missed = first or 0 < (y - unit) << precision < unit
                upper = int(
                    ((y - unit) << precision >= unit and 8 * y < 9 * unit)
                    or 16 * y > 27 * unit
                )
                if precision == 4:
                    check.check('five digits', upper == (code == 17 or code >= 27))
                key = n, precision
                if key in previous:
                    b, d, other, loss, old_code = previous[key]
                    product = (a - b) * (c - d)
                    bound = (upper - other) * (c - d)
                    check.check('loss', bound - product == missed * d + loss * c)
                    if (x, n, precision) == (28, 5, 4):
                        check.check(
                            'lost sign',
                            (product, bound, old_code, code) == (-1, 0, 26, 16),
                        )
                previous[key] = a, c, upper, missed, code
    for i in range(16, 32):
        for j in range(i, 32):
            a, b = int(i == 17 or i >= 27), int(j == 17 or j >= 27)
            value = (a - b) * ((i >= 24) - (j >= 24))
            plus = (i == 16 or 18 <= i <= 23) and j >= 27
            minus = i == 17 and 24 <= j <= 26
            check.check(f'bin table {i},{j}', value == plus - minus)


def check_integrals(check: Checker) -> None:
    """Integrate the covariance by partitioning the multiplicative angle."""
    a, c, delta = Fraction(32, 27), Fraction(4, 3), Fraction(9, 8)
    marks = (Fraction(1), Fraction(999, 1000), Fraction(99, 100), Fraction(15, 16))
    mass = Fraction(1, 12)
    cycle = Fraction(1, 3)
    mean = cycle * Fraction(5, 12)
    escape = mass * len(marks)
    cuts = {
        k * q * cut / a
        for q in marks
        for k in (1, 2, 4)
        for cut in (1, c, 1 / delta, c / delta)
    }

    def bit(t: Fraction) -> int:
        while t < 1:
            t *= 2
        while t >= 2:
            t /= 2
        return int(t < c)

    def integral(z: Fraction) -> Fraction:
        points = [z, *sorted(t for t in cuts if z < t < 2 * z), 2 * z]
        result = Fraction()
        for x, y in pairwise(points):
            midpoint = a * (x + y) / 2
            left = right = mean
            both = cycle / 4
            for q in marks:
                v, w = bit(midpoint / q), bit(midpoint * delta / q)
                left += v * mass
                right += w * mass
                both += v * w * mass
            result += (y - x) * (both - left * right)
        return result

    one = Fraction(1)
    for h in (Fraction(1, 2000), Fraction(1, 1000), Fraction(1, 100), Fraction(1, 60)):
        actual = 2 * integral(one) - integral(one - h) - integral(one + h)
        predicted = (1 - escape - mean) * mass * sum(max(h - 1 + q, 0) for q in marks)
        check.check(f'local difference {h}', actual == predicted)


def main() -> int:
    """Run both finite comparisons."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    limit = 64 if args.quick else 1024
    check_cuts(check, limit)
    check_integrals(check)
    print(
        'Neighbor pairs, terminal dates, precisions, local differences:',
        limit,
        18,
        3,
        4,
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
