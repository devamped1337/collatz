"""Check finite four-row comparisons and survivor moments on full dyadic grids.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16119_simultaneous_survival_under_refinement/evidence/main.py
Use the shared evidence tools and exact integer counts for m=b=8
and depths 0 to 6, or m=b=5 and depths 0 to 3 with --quick.
Allow a few seconds. These identities do not test asymptotic upper bounds.
"""

from __future__ import annotations

from collections import Counter
from functools import cache
from itertools import product

from tools import Checker, evidence_parser


@cache
def path(x: int, steps: int) -> tuple[int, int]:
    """Compute the finite shortcut state without intercept arithmetic."""
    n = 0
    for _ in range(steps):
        n += x % 2
        x = (3 * x + 1 if x % 2 else x) // 2
    return x, n


def live(y: int, date: int) -> bool:
    """Test disagreement of the two endpoint records."""
    return path(y, date) != path(y + 1, date)


def bit(y: int, date: int) -> int:
    """Read a length increment directly from an odd lift."""
    for _ in range(date):
        y = 3 * y + (y & -y)
    return 2 + y.bit_length() - (3 * y + (y & -y)).bit_length()


def comparisons(m: int, depth: int, check: Checker) -> tuple[int, int]:
    """Check cross congruences and later bits of shared endpoint classes."""
    congruences = reversals = 0
    for h in range(1, depth + 1):
        length = h + m
        words = set()
        for y in range(1 << length, 2 << length):
            x = y >> h
            parents = [path(x + e, m) for e in (0, 1)]
            children = [path(y + e, length) for e in (0, 1)]
            v, k = children[0]
            words.add((k, (v << length) - 3**k * y))
            for e, (v, k) in enumerate(children):
                # Read the initial child row on the residue alone.
                z, a = path((y % (1 << h)) + e, h)
                endpoint, turns = path(3**a * x + z, m)
                check.check('child restart', (endpoint, turns + a) == (v, k))
                carry = (v << length) - 3**k * (y + e)
                for site, count in parents:
                    gap = k - count
                    if 3 * h <= 8 * gap <= 5 * h:
                        intercept = v - 3**gap * site
                        check.check(
                            'cross residue',
                            3**gap < 1 << length
                            and ((intercept << length) - carry) % 3**gap == 0,
                        )
                        congruences += 1
            if parents[0] != parents[1] and set(children) == set(parents):
                orientation = 1 if children == parents else -1
                check.check(
                    'two-class orientation',
                    all(
                        bit(y, d) - bit(y + 1, d)
                        == orientation * (bit(x, d) - bit(x + 1, d))
                        for d in (length, length + 2)
                    ),
                )
                reversals += orientation == -1
            if children[0] == children[1]:
                check.check(
                    'lengths after meeting',
                    all(bit(y, d) == bit(y + 1, d) for d in (length, length + 2)),
                )
        check.check('word injection', len(words) == 1 << length)
    return congruences, reversals


def moments(m: int, depth: int, check: Checker) -> list[int]:
    """Compare the ray distribution to direct counts over each pair of grids."""
    histogram: Counter[int] = Counter()
    for y in range(1 << (m + depth), 2 << (m + depth)):
        count = sum(live(y >> (depth - t), m + t) for t in range(depth + 1))
        histogram[count] += 1

    first = second = 0
    for t in range(depth + 1):
        scale = 1 << (m + t)
        parents = [x for x in range(scale, 2 * scale) if live(x, m + t)]
        copies = 1 << (depth - t)
        first += copies * len(parents)
        second += copies * len(parents)
        for h in range(1, depth - t + 1):
            together = sum(
                live((x << h) + i, m + t + h) for x in parents for i in range(1 << h)
            )
            second += 2 * (copies >> h) * together
    check.check('all rays', histogram.total() == 1 << (m + depth))
    check.check(
        'one level at a time', first == sum(k * v for k, v in histogram.items())
    )
    check.check(
        'two levels at a time', second == sum(k * k * v for k, v in histogram.items())
    )
    return [histogram[k] for k in range(depth + 2)]


def main() -> int:
    """Run both finite tests and the parity identity."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    for a, b, c, d in product(range(2), repeat=4):
        check.check(
            'cross moves',
            2 * (a - b) * (c - d) == (a != d) + (b != c) - (a != c) - (b != d),
        )
    m, depth = (5, 3) if args.quick else (8, 6)
    counts = comparisons(m, depth, check)
    histogram = moments(m, depth, check)
    expected = (
        ((100, 0), [0, 23, 72, 83, 78])
        if args.quick
        else ((25159, 0), [0, 138, 1186, 2543, 3806, 4584, 2614, 1513])
    )
    check.check('grid distribution', (counts, histogram) == expected)
    # A reversal just outside the grid exercises both nonzero differences.
    for e in (0, 1):
        check.check('reversed states', path(2734 + e, 11) == path(10938 - e, 13))
    for date in (13, 15):
        check.check(
            'nonzero reversed bits',
            bit(2734, date) - bit(2735, date)
            == bit(10938, date) - bit(10937, date)
            == -1,
        )
    print('Initial clock, maximum depth', m, depth)
    print(
        'Cross residues, opposite orientations, survivor histogram', counts, histogram
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
