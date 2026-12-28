"""Certificate for the sum of binary cycle margins above two floors.

From the repository root, run
uv run --no-sync python wiki/theory/g0_cycles/L15486_collective_margin_from_return_durations/evidence/main.py
The full mode integrates through 2^360 at both floors using integer
arithmetic. Allow about half a minute. Add --quick for small duration
tables, endpoint controls, and scalar checks only. The repository tools
are required. No actual nontrivial cycle is known for an instance test.
Neither mode verifies the count in L13496(a) or a finite descent range.
"""

from bisect import bisect_left, bisect_right
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import accumulate, pairwise
from math import ceil

from tools import Checker, evidence_parser

SCALE = 1 << 80
DEN = 1 << 20
NUM = DEN + 1
END = 360
ABSENT = 255
CASES = (
    (40, 502332605112959016387345, Fraction(1, 5)),
    (71, 131927568395074151495538, Fraction(21, 400)),
)


def cap(q, ratio):
    return (q * NUM * ratio // DEN).bit_length() - 1


def minima(depth, ratio):
    """Propagate least costs forward. A missing ratio omits all prefix caps."""
    costs = bytearray([ABSENT, 0, 0])
    for i in range(1, depth + 1):
        q = 3**i
        limit = 4 * i if ratio is None else cap(q, ratio)
        if limit >= ABSENT:
            raise ArithmeticError('duration exceeds byte range')
        modulus = 3 * q
        row = bytearray([ABSENT]) * modulus
        for u, previous in enumerate(costs):
            if previous >= limit:
                continue
            y = 3 * u + 1
            for h in range(previous + 1, limit + 1):
                y = (y + (y & 1) * modulus) // 2
                # A cheaper way to y can also extend its final gap.
                if row[y] <= h:
                    break
                row[y] = h
        costs = row
    return costs


@cache
def base(depth, ratio):
    counts = Counter(minima(depth, ratio))
    del counts[ABSENT]
    if ratio is None and sum(counts.values()) != 2 * 3**depth:
        raise ArithmeticError('incomplete unrestricted row')
    return list(accumulate(counts[h] for h in range(max(counts) + 1)))


def extend(previous, q, ratio):
    """Bound counts at every duration, including zero."""
    limit = cap(q, ratio)
    prefix = previous[:limit]
    prefix.extend([previous[-1]] * (limit - len(prefix)))
    row = [0, *accumulate(prefix)]
    total = 2 * q
    k = bisect_left(row, total)
    row[k:] = [total] * (len(row) - k)
    return row


def terminal_rows(top, ratio):
    depth = 10 if ratio <= 128 else 14
    cumulative = base(depth, ratio if depth == 10 else None)
    rows = {}
    for j in range(depth + 1, top + 1):
        q = 3**j
        cumulative = extend(cumulative, q, ratio)
        if j >= top - 6:
            weighted = [0]
            for a, b in pairwise(cumulative):
                weighted.append(2 * weighted[-1] + b - a)
            rows[j] = q, cumulative, weighted
    return rows


def charge(row, v, u):
    """Sum the last six classes exactly and bound the earlier ceilings."""
    q, cumulative, weighted = row
    n = NUM * v * q
    p = (n // (u * DEN)).bit_length() - 1
    if not 6 <= p < len(cumulative):
        raise ArithmeticError('invalid terminal cutoff')
    t = p - 6
    scale = DEN << t
    group = n * weighted[t] + (6 * q - u) * scale * cumulative[t]
    if group < 0:
        raise ArithmeticError('negative grouped charge')
    total = group // (6 * q * scale) + 1
    for h in range(t + 1, p + 1):
        scale *= 2
        dyadic = -(-v // (1 << h))
        span = min(n, q * dyadic * scale) - u * scale
        slots = max(0, -(-span // (6 * q * scale)))
        total += slots * (cumulative[h] - cumulative[h - 1])
    return total


def integral(f):
    d = 1 << f
    grid = [d]
    bounds = {d: 0}
    total = 200 * (SCALE >> 18)
    powers = [3**j for j in range(251)]
    for a in range(f, END):
        low = 1 << a
        top = bisect_right(powers, 2 * low) - 1
        rows = terminal_rows(top, 2 * low // d)
        points = {low + k * low // 24 for k in range(1, 25)}
        for q in powers[: top + 1]:
            for m in range(1, 6):
                if low < 6 * m * q <= 2 * low:
                    points.add(6 * m * q)
        for v in sorted(points):
            best = v
            last = bisect_right(powers, v) - 1
            regular = (d, 2 * v // 3, v // 2, 2 * v // 5, v // 3, v // 4, v // 6)
            for j in range(last - 5, last - 1):
                cuts = (*regular, *(6 * m * powers[j] for m in range(1, 6)))
                earlier = {
                    grid[bisect_right(grid, cut) - 1]
                    for cut in cuts
                    if d <= cut < v and 20 * cut >= v
                }
                for u in sorted(earlier):
                    best = min(best, bounds[u] + charge(rows[j], v, u))
            left = grid[-1]
            if not left < v:
                raise ArithmeticError('grid order')
            total += (SCALE * best * (v - left) + v * left - 1) // (v * left)
            bounds[v] = best
            grid.append(v)
    if grid[-1] != 1 << END:
        raise ArithmeticError('grid endpoint')
    return total


def backward(depth, ratio):
    """Small comparison using all last gaps, with no early exit."""
    costs = [ABSENT, 0, 0]
    for i in range(1, depth + 1):
        modulus = 3 ** (i + 1)
        limit = 4 * i if ratio is None else cap(3**i, ratio)
        row = [ABSENT] * modulus
        for y in range(modulus):
            if y % 3 == 0:
                continue
            z = y
            for g in range(1, limit + 1):
                z = 2 * z % modulus
                if z % 3 == 1:
                    duration = costs[z // 3] + g
                    if duration <= limit:
                        row[y] = min(duration, row[y])
        costs = row
    return bytearray(costs)


def controls(check):
    for ratio in (2, 8, 128, None):
        bound = base(3, ratio)
        comparisons = []
        for depth in range(4, 8):
            actual = backward(depth, ratio)
            same = minima(depth, ratio) == actual
            bound = extend(bound, 3**depth, ratio or 1 << 40)
            counts = Counter(actual)
            prefix = list(accumulate(counts[h] for h in range(len(bound))))
            comparisons.append(
                same and all(x <= y for x, y in zip(prefix, bound, strict=True))
            )
        check.check(
            f'exact and cumulative tables, depths 4 to 7, ratio {ratio}',
            all(comparisons),
        )

    rows = terminal_rows(26, 2)
    tests = 0
    strict = False
    for row in rows.values():
        q, cumulative, _ = row
        for v in (2**40 + 1, 3 * 2**39, 2**41):
            for u in sorted({2**40, v - 1}):
                total = 0
                for h, (a, b) in enumerate(pairwise(cumulative), 1):
                    real = Fraction(NUM * v, DEN << h)
                    dyadic = 1 + ((v - 1) >> h)
                    slots = max(
                        0, ceil((q * min(real, Fraction(dyadic)) - u) / (6 * q))
                    )
                    total += (b - a) * slots
                    if b > a and ceil((q * real - u) / (6 * q)) > slots:
                        strict = True
                if total > charge(row, v, u):
                    raise ArithmeticError('group underestimated direct sum')
                tests += 1
    check.check('grouped charges cover direct ceilings', tests == 35)
    check.check('dyadic endpoint lowers the charge at a positive increment', strict)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    controls(check)
    t = Fraction(250, 3 * 2**40)
    check.check('correction product', 1 / (1 - t) < Fraction(NUM, DEN))
    log_floor = Fraction(6931, 10000)
    partial = sum(Fraction(2, h * 3**h) for h in (1, 3, 5, 7))
    check.check('logarithm lower bound', partial > log_floor)
    check.check('odd depths throughout the grid', 3**25 <= 2**40 and 2**END < 3**250)
    if args.quick:
        print('Quick mode omits the two integral computations.')
    for f, expected, goal in CASES:
        if not args.quick:
            actual = integral(f)
            check.check(
                f'integral including tail above floor 2^{f}',
                actual == expected,
                str(actual),
            )
        check.check(
            f'conversion to {goal} at 2^{f}',
            Fraction(expected, SCALE) < 3 * log_floor * goal,
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
