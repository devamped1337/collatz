"""Compare two counts of an exact jump and read truncated jumps on both grids.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15861_individual_jumps_at_binary_thresholds/evidence/main.py
Use --quick for fewer dates and sites. Integer counts and rational
sums test finite identities, not the criterion at unbounded times.
"""

from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from math import ceil

from tools import Checker, evidence_parser


@cache
def ancestors(y, n, j):
    """Count all starting sites of odd count j ending at y after n steps."""
    if not 0 <= j <= n:
        return 0
    if not j:
        return 1
    total = ancestors(2 * y, n - 1, j)
    if y % 3 == 2:
        total += ancestors((2 * y - 1) // 3, n - 1, j - 1)
    return total


def by_odd_part(y, n, j):
    """Sum the whole geometric tail over powers of two in the endpoint."""
    if j > n:
        return Q(0)
    period = 2 * 3**j
    total = sum(ancestors(y << d, n, j) << (period - d) for d in range(period))
    return Q(total * 3**j, ((1 << period) - 1) * (y << n))


def by_odd_departure(y, n, j):
    """Count opening and closing jumps directly at odd departures."""
    opens = ancestors(y, n, j)
    closes = Q(0)
    if j:
        period = 2 * 3**j
        total = sum(
            ancestors(((y << i) - 1) // 3, n, j - 1) << (period - i)
            for i in range(1, period + 1)
            if (y << i) % 3 == 1
        )
        closes = Q(total, (1 << period) - 1)
    return (opens - closes) * 3**j / (y << n)


def interval(x, n):
    """Compute both endpoint heights by forward iteration."""
    scale = Q(1)
    for _ in range(n):
        if x % 2:
            x = 3 * x + 1
            scale /= 3
        x //= 2
        scale *= 2
    return scale * x, scale * (x + Q(x % 2, 3))


def loss(intervals, phase):
    """Use the first boundary of this phase at or above each left endpoint."""
    total = Q(0)
    for lo, hi in intervals:
        b = phase
        while b / 2 >= lo:
            b /= 2
        while b < lo:
            b *= 2
        if b < hi:
            total += 1 / b
    return total


def test_grids(check, n):
    intervals = [interval(x, n) for x in range(1, 1 << (n - 2))]
    jumps = defaultdict(Q)
    for lo, hi in intervals:
        for height, sign in ((lo, 1), (hi, -1)):
            # Use (1,2] so that the last cell contains phase zero.
            phase = height
            while phase > 2:
                phase /= 2
            if phase == 1:
                phase = Q(2)
            jumps[phase] += sign / height

    for m in (3 ** (n + 1), 1 << (2 * n)):
        cells = {ceil((v - 1) * m): change for v, change in jumps.items()}
        check.check(f'isolated endpoints at {n}, {m}', len(cells) == len(jumps))
        for a, change in cells.items():
            left = loss(intervals, 1 + Q(a - 1, m))
            right = loss(intervals, 1 + Q(a, m))
            check.check(
                f'cell drift at {n}, {m}, {a}', 0 <= change - (right - left) <= Q(n, m)
            )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    depth, last, grid_depth = (3, 7, 7) if args.quick else (4, 13, 9)
    for n in range(depth + 1):
        for j in range(n + 2):
            for y in range(1, last + 1, 2):
                if j and y % 3 == 0:
                    continue
                jump = by_odd_part(y, n, j) - by_odd_part(y, n + 1, j)
                direct = by_odd_departure(y, n, j)
                check.check(f'reduced jump at {n}, {j}, {y}', jump == direct)
    for n in range(4, grid_depth + 1):
        test_grids(check, n)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
