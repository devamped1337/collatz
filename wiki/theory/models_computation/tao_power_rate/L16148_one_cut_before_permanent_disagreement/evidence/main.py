"""Check finite windows, stopped records, and a reflected transition.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16148_one_cut_before_permanent_disagreement/evidence/main.py
Full mode uses L through 4, starts through 2048 and walks of length 12.
Add --quick for L through 3, starts through 128 and length 6. Both
use integers, the repository evidence helpers and a few seconds or less.
The tests do not estimate asymptotic probabilities or prove convergence.
"""

from __future__ import annotations

from collections import Counter
from itertools import pairwise, product
from math import comb

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Use one shortcut step on a positive integer."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def state(x: int, n: int) -> tuple[int, int]:
    """Return the odd count first and then the terminal site."""
    count = 0
    for _ in range(n):
        count += x % 2
        x = step(x)
    return count, x


def windows(length: int, t: int, k: int) -> tuple[int, int, int, int] | None:
    """Compare the octave with restarted neighboring pairs and both extremes."""
    b = t + k
    width = 1 << length
    changes = events = extremes = single = 0
    for x in range(1 << b, (1 << b) + (1 << t)):
        groups = {}
        for i in range(width):
            groups.setdefault(state(x + i, t), []).append(i)
        ordered = sorted(groups, key=lambda z: (z[0], groups[z][0]))
        reps = [groups[z][0] for z in ordered]
        pairs = list(pairwise(reps))
        if len(reps) >= 3:
            pairs.append((reps[0], reps[-1]))
        direct = {pair: Counter() for pair in pairs}
        for suffix in range(1 << k):
            y = x + (suffix << t)
            final = [state(y + i, b) for i in range(width)]
            for group in groups.values():
                if len({final[i] for i in group}) != 1:
                    return None
            for i, j in pairs:
                direct[i, j][final[i][0], final[j][0], final[i] == final[j]] += 1

            cuts = [
                a for a, (i, j) in enumerate(pairwise(reps)) if final[i] != final[j]
            ]
            masses = Counter(final)
            outside = width - masses.pop(final[0])
            endpoint = final[reps[0]] != final[reps[-1]]
            if bool(cuts) != bool(outside) or (endpoint and not outside):
                return None
            if len(cuts) == 1:
                a = cuts[0]
                left = sum(len(groups[z]) for z in ordered[: a + 1])
                if not endpoint or outside != max(masses.values()):
                    return None
                if outside != (width - left if final[0] == final[reps[0]] else left):
                    return None
                single += 1
            changes += len(cuts)
            events += bool(outside)
            extremes += endpoint

        for (i, j), observed in direct.items():
            lower, first = state(x + i, t)
            upper, second = state(x + j, t)
            power = 3 ** (upper - lower)
            intercept = second - power * first
            restarted = Counter()
            for v in range(first, first + (1 << k)):
                a, u = state(v, k)
                c, w = state(power * v + intercept, k)
                restarted[lower + a, upper + c, lower + a == upper + c and u == w] += 1
            if observed != restarted:
                return None
    return changes, events, extremes, single


def records(limit: int) -> bool:
    """Compare exact tilted minima and finite hits with a stopped path."""
    branches = set()
    for y in range(1, limit + 1):
        path = [y]
        while path[-1] != 1 and len(path) <= 256:
            path.append(step(path[-1]))
        if path[-1] != 1:
            return False
        costs = [z**16 << j for j, z in enumerate(path)]
        h = costs.index(min(costs))
        first = next((j for j, z in enumerate(path) if z in (5, 7)), None)
        # A visit to 13 is the mark. Its only possible defect is 13.
        q = next(
            j
            for j, z in enumerate(path)
            if z in (5, 7, 13) or costs[j] == min(costs[j:])
        )
        tail = path[q:]
        later = [z**16 << j for j, z in enumerate(tail)]
        if q + later.index(min(later)) != h or (13 in path) != (13 in tail):
            return False
        if first != next((q + j for j, z in enumerate(tail) if z in (5, 7)), None):
            return False
        branches.add('miss' if first is None else 'entry' if first == q else 'later')
    return branches == {'miss', 'entry', 'later'}


def reflected(length: int, gap: int) -> bool:
    """Compare killed paths with the determinant of free transition counts."""
    counts = Counter({(0, gap): 1})
    for n in range(1, length + 1):
        following = Counter()
        for (a, b), weight in counts.items():
            for i, j in product((-1, 1), repeat=2):
                if a + i < b + j:
                    following[a + i, b + j] += weight
        counts = following
        free = Counter({2 * k - n: comb(n, k) for k in range(n + 1)})
        for u, v in product(free, [x + gap for x in free]):
            if (
                u < v
                and counts[u, v] != free[u] * free[v - gap] - free[v] * free[u - gap]
            ):
                return False
        if sum((v - u) * mass for (u, v), mass in counts.items()) != gap * 4**n:
            return False
    return True


def main() -> int:
    """Run the finite octave and first-entry experiments and reflection test."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    cases = [
        (1, 1, 8, (342, 342, 342, 342)),
        (2, 3, 8, (4109, 2002, 1643, 429)),
        (3, 6, 6, (15796, 4096, 4057, 14)),
        (4, 8, 4, (31194, 4096, 4096, 0)),
    ]
    for length, t, k, totals in cases[:3] if args.quick else cases:
        check.check(f'prefix cut counts at L={length}', windows(length, t, k) == totals)
    check.check('first-entry records', records(128 if args.quick else 2048))
    for gap in (2, 4, 6):
        check.check(
            f'reflected walks from gap {gap}', reflected(6 if args.quick else 12, gap)
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
