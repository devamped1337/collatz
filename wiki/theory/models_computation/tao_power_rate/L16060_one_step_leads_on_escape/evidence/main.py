"""Compare strict arrivals and test a lead of one on a finite ray.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16060_one_step_leads_on_escape/evidence/main.py
Use all targets through nine and durations through 11, or 7 with
--quick, and a distinct segment of 19 or 13 steps from 27. Expect a
few seconds or less using integers, fractions, and the repository
evidence tools. This tests no infinite escape and no asymptotic estimates.
"""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterator
from fractions import Fraction

from tools import Checker, evidence_parser


def path(x: int, h: int) -> list[int]:
    """Record the entire finite trajectory."""
    sites = [x]
    for _ in range(h):
        x = x // 2 if x % 2 == 0 else (3 * x + 1) // 2
        sites.append(x)
    return sites


def inverse(z: int, h: int) -> Iterator[tuple[int, int]]:
    """Extend strict inverse paths one step at a time."""
    row = [(z, 0)]
    for r in range(1, h + 1):
        children = []
        for x, j in row:
            children.append((2 * x, j))
            if x % 3 == 2 and 3 ** (16 * (j + 1)) < 2 ** (15 * r):
                children.append(((2 * x - 1) // 3, j + 1))
        row = children
    yield from row


def arrivals(check: Checker, h: int) -> None:
    """Check strict words and the class test after deleting a prefix."""
    actual = defaultdict(list)
    for y in range(1, 9 * 2**h + 1):
        sites = path(y, h)
        z = sites[-1]
        if z > 9:
            continue
        odds = [x % 2 for x in sites[:-1]]
        count = sum(odds)
        # Compare the final tilted sum with all earlier dates.
        if all(
            2 ** (15 * i) * 3 ** (16 * count)
            < 2 ** (15 * h) * 3 ** (16 * sum(odds[:i]))
            for i in range(h)
        ):
            actual[z].append((y, count))
    for z in range(1, 10):
        row = sorted(inverse(z, h))
        check.check(f'all starts at {z}, {h}', row == actual[z])
        for p in range(1, min(3, h) + 1):
            shorter = set(inverse(z, h - p))
            for y, j in row:
                u = (y - 1) % 2**p + 1
                prefix = path(u, p)
                k = sum(t % 2 for t in prefix[:-1])
                w = prefix[-1] + 3**k * ((y - u) // 2**p)
                check.check(f'cut at {p} from {y} to {z}, {h}', (w, j - k) in shorter)


def entries(check: Checker, steps: int) -> int:
    """Test disjointness, entry dates, and an exact scaled height."""
    ray = path(27, steps)
    check.check('distinct segment', len(set(ray)) == len(ray))
    seen = set()
    for n in range(2, steps + 1):
        if ray[n - 1] % 2 == 0:
            continue
        h = n - 1
        for y, j in inverse(ray[n], h):
            sites = path(y, h)
            local = sum(x % 2 for x in sites[:-1])
            q = sum(x % 2 for x in ray[:n]) - j
            check.check(
                f'first entry at {n} from {y}',
                y not in seen
                and set(sites[:-1]).isdisjoint(ray)
                and sites[h] == ray[n]
                and sites[h - 1] % 2 == 0
                and local == j,
            )
            # Align both paths at the last date of the segment.
            total = sum(x % 2 for x in ray[:-1])
            tail = path(y, steps - 1)
            count = sum(x % 2 for x in tail[:-1])
            initial = Fraction(2**steps * ray[-1], 3**total)
            incoming = Fraction(2 ** (steps - 1) * tail[-1], 3**count)
            check.check(
                f'height at {n} from {y}', incoming / initial == Fraction(3) ** q / 2
            )
            seen.add(y)
    return len(seen)


def main() -> int:
    """Compare each full row and check the sample entries."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    depth, steps = (7, 13) if args.quick else (11, 19)
    for h in range(depth + 1):
        arrivals(check, h)
    visited = entries(check, steps)
    check.check('number of distinct entries', visited == (71 if args.quick else 380))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
