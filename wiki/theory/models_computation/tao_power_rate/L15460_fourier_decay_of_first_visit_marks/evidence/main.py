"""Check the equal-count progressions and first-visit profiles of L15460.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/evidence/main.py
Add --quick for fewer depths. Both modes take a few seconds or less and
use only Python and tools. Integer and fractional arithmetic is exact.
These finite identities do not establish any transform or norm estimate.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Take one positive shortcut."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def record(x: int, depth: int) -> tuple[int, int]:
    """Read the site and odd count at the common observation date."""
    odd = 0
    for _ in range(depth):
        odd += x % 2
        x = step(x)
    return x, odd


@cache
def profile(x: int, target: int) -> tuple[int, Fraction] | None:
    """Find the first visit and its coefficient, stopping at the ordinary cycle."""
    odd = 0
    for time in range(1024):
        if x == target:
            return time, Fraction(3**odd, target << time)
        if x == 1:
            return None
        odd += x % 2
        x = step(x)
    raise ValueError('sample exceeded the path budget')


def sample(depth: int, check: Checker) -> None:
    """Compare direct groups with the progressions in the logarithmic sum."""
    period = 1 << depth
    starts = range(period, 4 * period)
    records = {x: record(x, depth) for x in starts}
    groups = defaultdict(list)
    offsets = True
    for x, (site, odd) in records.items():
        groups[site, odd].append(x)
        scaled = period * site - 3**odd * x
        offsets &= 0 <= scaled <= (3**odd << (depth - odd)) - period
    check.check(f'{depth} bounds every affine offset', offsets)
    actual = {pair for group in groups.values() for pair in combinations(group, 2)}
    expected = set()
    for x in range(period, 2 * period):
        site, odd = records[x]
        for gap in range(1, 1 << (depth - odd)):
            if records[x + gap] == (site, odd):
                expected.update(
                    (y, y + gap) for y in range(x, starts.stop - gap, period)
                )
    check.check(f'{depth} recovers every off-diagonal pair', actual == expected)
    check.check(f'{depth} includes nontrivial collisions', bool(actual))

    # Remove starts visiting the target by the observation date. A whole
    # remaining class must have a single first-visit coefficient or all miss.
    restored = True
    visits = misses = early = 0
    for (site, odd), group in groups.items():
        for target in (5, 7):
            tail = profile(site, target)
            for x in group:
                hit = profile(x, target)
                if hit is not None and hit[0] <= depth:
                    early += 1
                    continue
                if hit is None:
                    misses += 1
                    restored &= tail is None
                else:
                    visits += 1
                    restored &= tail is not None and hit == (
                        depth + tail[0],
                        Fraction(3**odd, period) * tail[1],
                    )
    check.check(f'{depth} restores suffix coefficients and omissions', restored)
    check.check(
        f'{depth} exercises all three visit cases', bool(early and visits and misses)
    )
    print(
        'Depth, pairs, early visits, later visits, misses',
        depth,
        len(actual),
        early,
        visits,
        misses,
    )


def main() -> int:
    """Exhaust the three-period sample at every selected depth."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    for depth in range(4, 8 if args.quick else 13):
        sample(depth, check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
