"""Test the finite identities, covers and coefficient bounds of L15467.

Run from the root with uv run --no-sync python and this file.
The full run uses complete periods through length 11, --quick through 7.
Both take a few seconds or less. These checks do not prove an asymptotic.
"""

from collections import Counter
from fractions import Fraction
from math import comb

from tools import Checker, evidence_parser


def log_bounds(x):
    """Enclose ln(x) on [1,2] using 20 terms of twice the atanh series."""
    t = (x - 1) / (x + 1)
    lower = 2 * sum(t**i / i for i in range(1, 40, 2))
    return lower, lower + 2 * t**41 / (41 * (1 - t * t))


def binary_log(x):
    x = Fraction(x)
    shift = 0
    while x > 2:
        x /= 2
        shift += 1
    low, high = log_bounds(x)
    a, b = log_bounds(Fraction(2))
    return shift + low / b, shift + high / a


def margins(check):
    a, b = Fraction('1.58496250'), Fraction('1.58496251')
    low, high = binary_log(3)
    check.check('theta enclosure', a < low < high < b)
    c, d = a - 1, b - 1
    check.check('eta at eight', b * (d + b / 4) < 2 * c + a / 4)
    u, v = a / 15, b / 15
    lower = 1 - b * (d + v) / (2 * c + u)
    upper = 1 - a * (c + u) / (2 * d + v)
    left = c * (1 - d - 2 * v) / (1 - 3 * u)
    right = d * (1 - c - 2 * u) / (1 - 3 * v)
    check.check(
        'quadratic gain at thirty', 0 < lower < upper < Fraction('.17') < left < right
    )
    lo, hi = lower / d, right / c
    check.check(
        'length margins', Fraction('.24') < lo < hi < Fraction('.30') and b * hi < c
    )
    check.check(
        'left end of free interval',
        1 + 2 * u / d - (3 + 3 * v / c) * hi > Fraction('.30'),
    )
    check.check(
        'right end of free interval',
        1 + 2 * v / c - (3 + 3 * u / d) * lo < Fraction('.51'),
    )
    check.check('degree margin', 1 + 2 * v / c - (2 + 3 * u / d) * lo < Fraction('.75'))
    coefficient = 1 / (2 * binary_log(30)[1] * binary_log(1 + d / left)[1])
    check.check('elementary coefficient', coefficient > Fraction('.04802'))


def cover(dates, d):
    intervals = []
    for i in dates:
        if not intervals or i > intervals[-1][1]:
            intervals.append((i, i + d - 1))
    return intervals


def packing(dates, n, d):
    # Compare skipping each last date with retaining it.
    counts = [0]
    for t in range(n):
        best = counts[-1]
        if t in dates:
            best = max(best, 1 + counts[max(0, t + 1 - d)])
        counts.append(best)
    return counts[-1]


def period(n):
    samples = {d: Counter() for d in range(1, 5)}
    for x in range(2**n, 2 ** (n + 1)):
        sites, odd, dates = [x], [0], []
        for i in range(n):
            y = sites[-1]
            if y % 2 == 0:
                dates.append(i)
            sites.append((3 * y + 1) // 2 if y % 2 else y // 2)
            odd.append(odd[-1] + y % 2)
        # The minimizing prefix at rho=3/5 has all suffix multipliers <=1.
        t = min(range(n + 1), key=lambda i: 5 * odd[i] - 3 * i)
        w = 3 ** odd[t]
        offset = 2**t * sites[t] - w * x
        if not 0 <= 3 * offset <= t * 2**t or 2**t * sites[t] > 3 * 2**n * w:
            return False

        v = 3 ** len(dates) * (sites[-1] + 1)
        shifts = sum(3 ** (n + i - j) * 2**j for i, j in enumerate(dates))
        if 3**n * (x + 1) + shifts != 2**n * v:
            return False
        rounded = [(v * 2**i + 3**i // 2) // 3**i for i in range(n, -1, -1)]
        defects = [i for i in range(n) if 2 * rounded[i + 1] != 3 * rounded[i]]
        h = 0
        while 3**h < 2**h * 3 ** len(dates):
            h += 1
        for d, counts in samples.items():
            intervals = cover(dates, d)
            if len(intervals) != packing(dates, n, d):
                return False
            if any(not any(a - h <= i <= b for a, b in intervals) for i in defects):
                return False
            counts[sum(i % d == 0 for i in dates)] += 1

    for d, counts in samples.items():
        bits = (n + d - 1) // d
        if counts != {k: comb(bits, k) * 2 ** (n - bits) for k in range(bits + 1)}:
            return False
    return True


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    margins(check)
    for n in range(1, 8 if args.quick else 12):
        check.check(
            f'prefix, shifted identity, covers and sampled counts through {n} steps',
            period(n),
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
