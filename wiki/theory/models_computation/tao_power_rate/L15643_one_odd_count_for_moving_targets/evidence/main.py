"""Check a moving target list, the source representation, and complete laps.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15643_one_odd_count_for_moving_targets/evidence/main.py
Both modes use exact integer and rational arithmetic and take a few seconds
or less. These finite checks do not test the limits or unobserved components.
"""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import comb

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1 if x % 2 else x) // 2


def select(limit, threshold):
    """Add sites in order, keeping every previously visited site."""
    selected = {}
    seen = set()
    sizes = Counter()
    for x in range(1, limit + 1):
        v = x
        excess = 0
        candidate = None
        path = [x]
        for h in range(1, limit + 1):
            excess += 1 if v % 2 else -1
            v = step(v)
            path.append(v)
            if excess == threshold and candidate is None:
                candidate = (v, h)
        if candidate is not None:
            y, t = candidate
            width = y.bit_length()
            if y not in seen and sizes[width] < width:
                selected[y] = (x, t)
                sizes[width] += 1
        seen.update(path)
    return selected


def by_minimum(limit, threshold):
    """Group by least visitor and first occurrence in a complete table."""
    least = {}
    candidates = []
    for x in range(1, limit + 1):
        path = [x]
        counts = [0]
        for h in range(limit):
            counts.append(counts[h] + path[h] % 2)
            path.append(step(path[h]))
        for y in path:
            least.setdefault(y, x)
        dates = [h for h, j in enumerate(counts) if 2 * j - h == threshold]
        if dates:
            t = min(dates)
            candidates.append((x, t, path[t]))
    by_size = {}
    for x, h, y in candidates:
        if least[y] == x:
            by_size.setdefault(y.bit_length(), []).append((x, h, y))
    return {
        y: (x, h)
        for width, entries in by_size.items()
        for x, h, y in sorted(entries)[:width]
    }


@cache
def ancestors(y, h):
    if not h:
        return ((y, 0),)
    words = ancestors(2 * y, h - 1)
    if y % 3 == 2:
        words += tuple((x, j + 1) for x, j in ancestors((2 * y - 1) // 3, h - 1))
    return words


def check_rows(targets, depth, check):
    entries = Counter()
    for x in range(1, (max(targets) << depth) + 1):
        y = x
        j = 0
        for h in range(depth + 1):
            if y in targets:
                entries[y, h, j] += Q(1, x)
                break
            j += y % 2
            y = step(y)
    rows = laps = 0
    for y in sorted(targets):
        source = {}
        for h in range(depth + 1):
            first = Counter()
            full = Counter()
            for x, j in ancestors(y, h):
                full[j] += Q(1, x)
                v = x
                for _ in range(h):
                    if v in targets:
                        break
                    v = step(v)
                else:
                    first[j] += Q(1, x)
            for j in range(h + 1):
                key = y, h, j
                source[h, j] = entries[key] - Q(
                    entries[y, h - 1, j] + entries[y, h - 1, j - 1], 2
                )
                recovered = sum(
                    mass * Q(comb(h - s, j - i), 1 << (h - s))
                    for (s, i), mass in source.items()
                    if 0 <= j - i <= h - s
                )
                check.check(f'first visit {key}', recovered == first[j])
                rows += 1
                if targets in ({1}, {2}):
                    predicted = sum(
                        entries[y, h - 2 * r, j - r] for r in range(h // 2 + 1)
                    )
                    check.check(f'laps {key}', predicted == full[j])
                    laps += 1
    return rows, laps


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    limit, depth = (12, 6) if args.quick else (32, 9)
    tables = labels = rows = laps = 0
    for height in range(2, limit + 1):
        for threshold in range(1, min(6, height) + 1):
            found = select(height, threshold)
            check.check(
                f'least visitors {height}, {threshold}',
                found == by_minimum(height, threshold),
            )
            tables += 1
            labels += len(found)
    for targets in ({1}, {2}, {3, 5, 7}, {4, 8, 9, 11}):
        count, repeats = check_rows(targets, depth, check)
        rows += count
        laps += repeats
    actual = tables, labels, rows, laps
    print('Tables, selected labels, first-visit cells, lap cells', actual)
    expected = (56, 53, 252, 56) if args.quick else (176, 349, 495, 110)
    check.check('complete grid and controls', actual == expected)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
