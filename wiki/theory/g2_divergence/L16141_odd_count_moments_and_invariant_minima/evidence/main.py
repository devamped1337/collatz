"""Check the basin minima, powers and finite path bounds of L16141.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16141_odd_count_moments_and_invariant_minima/evidence/main.py
Both modes use tools and Python integers to reproduce the exact finite
part of the proof. Full mode tests finite horizons for h=8 through 12.
Use --quick for h=8 alone. Each takes a second or less. Neither mode
tests the invariant density input or a limiting statement.
"""

from __future__ import annotations

from tools import Checker, evidence_parser

# Least site, period, odd sites, first start, count.
ROWS = (
    (1, 3, 1, 1, 26),
    (5, 2, 1, 5, 34),
    (19, 5, 3, 3, 91),
    (23, 5, 3, 23, 18),
    (187, 27, 17, 123, 1),
    (347, 27, 17, 171, 1),
)


def step(x: int) -> int:
    """Take the shortcut step with offset five."""
    return (3 * x + 5) // 2 if x % 2 else x // 2


def check_basins(check: Checker) -> None:
    """Classify each start through 171 by the cycle at its first repeat."""
    basins: dict[tuple[int, int, int], list[int]] = {}
    longest = 0
    for start in range(1, 172):
        positions: dict[int, int] = {}
        y = start
        while y not in positions and len(positions) < 71:
            positions[y] = len(positions)
            y = step(y)
        if y not in positions:
            check.check(f'first repeat by step 71 at {start}', False)
            return
        longest = max(longest, len(positions))
        cycle = list(positions)[positions[y] :]
        key = min(cycle), len(cycle), sum(t % 2 for t in cycle)
        basins.setdefault(key, []).append(start)
    actual = tuple((*key, min(xs), len(xs)) for key, xs in sorted(basins.items()))
    check.check('all six rows through start 171', actual == ROWS, str(actual))
    check.check('largest first repeat time', longest == 71, str(longest))


def check_path_bounds(check: Checker, h: int) -> None:
    """Check the product bound without taking any logarithms."""
    q = 6 * h
    for b in (123, 171):
        tested = 0
        bad = []
        for x in range(b, 1 << h):
            y = x
            odd = 0
            for _ in range(q):
                odd += y % 2
                y = step(y)
                if y < b:
                    break
            else:
                tested += 1
                if not (b << q) * b**odd <= (y << q) * b**odd <= x * (3 * b + 5) ** odd:
                    bad.append(x)
        check.check(
            f'product bound at h={h}, b={b}, {tested} paths',
            tested > 0 and not bad,
            str(bad[:3]),
        )


def main() -> int:
    """Run the exact finite proof and sample the path inequality."""
    args = evidence_parser(__doc__ or '').parse_args()
    check = Checker()
    check_basins(check)
    check.check('F above 610/377', 17**96512 * 2**550790 > 33**187392)
    check.check('cutoff below 72d/5', 221**377 < 2**610 * 72**377)
    check.check('beta below 8/5', 518**5 < 2**8 * 171**5)
    check.check('moment exponent above 1/144', 17**450 * 2**2519 > 33**864)
    for h in range(8, 9 if args.quick else 13):
        check_path_bounds(check, h)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
