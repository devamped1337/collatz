"""Check first contractions, witness sizes and passage dates in L16151.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16151_sizes_and_dates_of_classes/evidence/main.py
Both modes use exact integers and take a few seconds or less.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from functools import cache
from math import comb

from tools import Checker, evidence_parser


@cache
def path(start: int) -> tuple[tuple[int, int], ...]:
    """Compute the finite path up to one with cumulative odd counts."""
    x, k = start, 0
    points = []
    while x != 1:
        if len(points) == 2048:
            raise ValueError('no hit of one in the finite test')
        points.append((x, k))
        if x % 2:
            k += 1
            x = 3 * x + 1
        x //= 2
    points.append((x, k))
    return tuple(points)


def check_octave(b: int, length: int, check: Checker) -> tuple[int, int, int]:
    """Exhaust every offset and anchor, without sampling."""
    scale = 1 << b
    width = 1 << length
    counts = Counter()
    classes = witnesses = samples = 0
    valid = True
    for x in range(scale, 2 * scale):
        by_date = Counter()
        by_class = defaultdict(list)
        groups = defaultdict(list)
        for y in range(x, x + width):
            samples += 1
            points = path(y)
            hit = len(points) - 1
            key = 2 * points[-1][1] - hit
            h = min(range(len(points)), key=lambda t: points[t][0] ** 16 << t)
            by_date[h] += 1
            by_class[key].append(h)
            for power in range(1, b):
                first = next(t for t, (v, _) in enumerate(points) if v <= 1 << power)
                if points[h][0] <= 1 << power:
                    valid &= first <= h <= first + 16 * power
            for t, (v, k) in enumerate(points):
                if 1 << t >= 3**k << length:
                    counts[t, k] += 1
                    break
                if t and v % 2 and v % 3 and all(u > v for u, _ in points[:t]):
                    valid &= (
                        (1 << t) * (3 * v - t) <= 3 ** (k + 1) * y <= (1 << t) * 3 * v
                    )
                    groups[t, v, k].append(key)
            else:
                valid = False

        classes += len(by_class)
        for dates in by_class.values():
            if len(set(dates)) == 1:
                valid &= len(dates) <= by_date[dates[0]]
        for keys in groups.values():
            if len(keys) > 1:
                witnesses += 1
                valid &= len(set(keys)) == 1 and len(keys) <= len(by_class[keys[0]])

    check.check(f'passages and class inclusion at {b} {length}', valid)
    check.check(f'contraction totals at {b} {length}', counts.total() == samples)
    for (t, k), total in sorted(counts.items()):
        if t <= b:
            # The first inequality counts words. The second is the entropy bound.
            valid = (total << t) <= samples * comb(t, k)
            valid &= comb(t, k) * k**k * (t - k) ** (t - k) <= t**t
            check.check(f'first contraction at {b} {length} {t} {k}', valid)
    return samples, classes, witnesses


def main() -> int:
    """Compare counts in all selected octaves."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    rows = [
        check_octave(b, length, check)
        for b, length in (((5, 3), (7, 4)) if args.quick else ((5, 3), (7, 4), (9, 5)))
    ]
    totals = tuple(map(sum, zip(*rows, strict=True)))
    check.check(
        'sample, class and strict arrival totals',
        totals == ((2304, 1040, 880) if args.quick else (18688, 5669, 11125)),
    )
    print('Starts, classes and repeated strict arrivals', totals)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
