"""Compare first-entry labels and subtraction on finite distinct orbits.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15553_first_visit_rows_on_a_moving_orbit/evidence/main.py
Both modes use integer and rational arithmetic and take a few seconds or less.
No escaping orbit or limit is tested.
"""

from fractions import Fraction as Q
from functools import cache

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1 if x % 2 else x) // 2


@cache
def histories(y, height):
    """Return the starts and odd counts by reversing the shortcut branches."""
    if height == 0:
        return ((y, 0),)
    result = histories(2 * y, height - 1)
    if y % 3 == 2:
        result += tuple(
            (x, h + 1) for x, h in histories((2 * y - 1) // 3, height - 1)
        )
    return result


@cache
def row(y, height):
    if height < 0:
        return Q(0), Q(0)
    words = histories(y, height)
    return sum(Q(1, x) for x, _ in words), Q(sum(3**h for _, h in words), y << height)


def by_entry(sites, height, check):
    """Replay each path, multiplying the corrections at its odd sites."""
    first = [Q(0)] * len(sites)
    marked = [Q(0)] * len(sites)
    labels = {}
    for x, _ in histories(sites[-1], height):
        v = x
        correction = Q(1)
        joined = None
        for k in range(height + 1):
            if joined is None and v in sites:
                joined = sites.index(v)
                check.check(
                    f'entry date from {x} to {sites[-1]} at {height}',
                    k - joined == height + 1 - len(sites),
                )
            if k < height:
                if v % 2:
                    correction *= Q(3 * v, 3 * v + 1)
                v = step(v)
        check.check(f'endpoint from {x} at {height}', v == sites[-1])
        first[joined] += Q(1, x)
        marked[joined] += correction / x
        labels[x] = joined
    return list(zip(first, marked, strict=True)), labels


def by_subtraction(sites, lag):
    """Transport each fixed-target row before taking consecutive differences."""
    i = len(sites) - 1
    totals = [(0, 0)]
    for j, y in enumerate(sites):
        first, marked = row(y, lag + j)
        odd = sum(v % 2 for v in sites[j:i])
        factor = Q(y * 3**odd, sites[i] << (i - j))
        totals.append((first, factor * marked))
    return [
        (a - c, b - d)
        for (a, b), (c, d) in zip(totals[1:], totals[:-1], strict=True)
    ]


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    limit, length, depth = (12, 4, 7) if args.quick else (36, 7, 11)
    rows = words = negative = multiple = extensions = 0
    for m in range(3, limit + 1):
        sites = []
        v = m
        for _ in range(100):
            if v in (1, 2):
                break
            sites.append(v)
            v = step(v)
        check.check(f'nonperiodic segment at {m}', v in (1, 2))
        previous = {}
        for i in range(min(len(sites), length + 1)):
            segment = sites[: i + 1]
            for height in range(depth + 1):
                lag = height - i
                actual, labels = by_entry(segment, height, check)
                expected = by_subtraction(segment, lag)
                check.check(f'branch sums at {m}, {i}, {height}', actual == expected)
                if lag in previous:
                    check.check(
                        f'fixed lag {lag} at {m}, {i}',
                        previous[lag].items() <= labels.items(),
                    )
                    extensions += 1
                previous[lag] = labels
                rows += 1
                words += len(labels)
                negative += lag < 0
                multiple += len(set(labels.values())) > 1
    actual = rows, words, negative, multiple, extensions
    print('Rows, starts with multiplicity, early rows, mixed labels, extensions', actual)
    expected = (
        (312, 1277, 66, 168, 203)
        if args.quick
        else (2664, 29708, 687, 1850, 2068)
    )
    check.check('complete grid and controls', actual == expected)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
