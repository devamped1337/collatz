"""Check integrated first-visit counts and the reflected walk kernel.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15636_reciprocal_visits_at_a_moving_height/evidence/main.py
Full checks targets 1..16, heights 0..5, cutoffs through 256. Quick uses
1..8, 0..2, through 32. Both use exact fractions and take a few seconds.
Also compare odd parent sums and the height drop after meeting the path of 27.
No infinite limit is tested.
"""

from bisect import bisect_right
from collections import Counter, defaultdict
from fractions import Fraction as Q
from math import comb

from tools import Checker, evidence_parser


def visitors(limit, targets, check):
    """List first visits in order of increasing start."""
    rows = defaultdict(list)
    for x in range(1, limit + 1):
        seen = set()
        v = x
        excess = peak = 0
        for _ in range(512):
            if v in seen:
                break
            seen.add(v)
            if v <= targets:
                rows[v].append((x, excess, peak))
            if v % 2:
                v = (3 * v + 1) // 2
                excess += 1
                peak = max(peak, excess)
            else:
                v //= 2
                excess -= 1
        check.check(f'full visitor list from {x}', v in seen and v in (1, 2))
    return rows


def potentials(row, a):
    """Prefix tables for integrating every initial allowance."""
    sites = defaultdict(list)
    sums = defaultdict(lambda: [Q(0)])
    for x, excess, peak in row:
        r = a + excess
        if r >= peak:
            sites[r].append(x)
            sums[r].append(sums[r][-1] + Q(1, x))

    def integral(r, bound):
        if r not in sites or sites[r][0] > bound:
            return Q(0)
        k = bisect_right(sites[r], bound)
        return sums[r][k] - k / bound

    return integral


def passage_steps(depth, check):
    """Enumerate walks absorbed on a first hit of each positive level."""
    kernel = []
    for r in range(depth + 1):
        paths = Counter({0: 1})
        for t in range(depth + 1):
            ways = paths[r]
            if ways:
                j = (t - r) // 2
                reflected = comb(t, j) - (comb(t, j - 1) if j else 0)
                check.check(f'first passage at {r}, {t}', ways == reflected)
                kernel.append((r, Q(ways, 2**t), Q(3**j, 2**t)))
            following = Counter()
            for site, count in paths.items():
                following[site - 1] += count
                if site < r:
                    following[site + 1] += count
            paths = following
    return kernel


def terminal(x):
    while x % 2 == 0 and x & (x - 1):
        x = (3 * x + (x & -x)) // 4
    return x


def profile(x):
    """Record the excess and its maximum up to the known cycle."""
    v = x
    result = {}
    d = peak = 0
    while v not in (1, 2) and v not in result:
        result[v] = d, peak
        d += 1 if v % 2 else -1
        peak = max(d, peak)
        v = (3 * v + 1 if v % 2 else v) // 2
    return result


def shared_tails(limit, check):
    reference = profile(27)
    pairs = 0
    for x in range(1, limit + 1):
        path = profile(x)
        first = next((v for v in path if v in reference), None)
        if first is None:
            continue
        offset = path[first][0] - reference[first][0]
        needed = max(reference[first][1], path[first][1] - offset)
        reached = False
        for v, (d, peak) in path.items():
            if v in reference:
                other, bound = reference[v]
                reached |= other >= needed
                if reached:
                    check.check(f'drawdown from {x} at {v}', peak - d == bound - other)
                    pairs += 1
    return pairs


def parent_rows(cutoffs, targets, rows, check):
    for cutoff in cutoffs:
        masses = Counter()
        for x in range(1, cutoff // 2 + 1):
            z = terminal(x)
            if z % 2:
                masses[terminal(2 * z)] += Q(1, 2 * x)
        for y in range(3, targets + 1, 2):
            direct = sum(Q(1, x) for x, d, m in rows[y] if x <= cutoff and d == m == 0)
            check.check(
                f'parents at {y}, {cutoff}', direct == masses[y] + Q(y <= cutoff, y)
            )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    targets, heights, bits = (8, 2, 5) if args.quick else (16, 5, 8)
    cutoffs = [2**b for b in range(bits + 1)] + [3, 13, 27]
    rows = visitors(3 * max(cutoffs) // 2, targets, check)
    parent_rows(cutoffs, targets, rows, check)
    pairs = shared_tails(3 * max(cutoffs) // 2, check)
    check.check('comparable heights', pairs > 0)
    print('Shared height comparisons', pairs)
    depth = 6 * (bits + 1)
    check.check(
        'all later sources vanish', 3**depth * (3 * max(cutoffs)) ** 2 < 4**depth
    )
    kernel = passage_steps(depth, check)
    comparisons = positive = 0
    for y in range(1, targets + 1):
        for a in range(heights + 1):
            integral = potentials(rows[y], a)
            for cutoff in cutoffs:
                direct = sum(
                    Q(1, x) - Q(1, cutoff)
                    for x, excess, peak in rows[y]
                    if x <= cutoff and peak == 0 and excess == -a
                )
                total = Q(0)
                for r, probability, factor in kernel:
                    size = cutoff * factor
                    if size * 3 < 2:
                        continue
                    source = (
                        integral(r, size)
                        - (integral(r + 1, size / 2) + integral(r - 1, 3 * size / 2))
                        / 2
                    )
                    total += probability * source
                check.check(f'integrated identity {y}, {a}, {cutoff}', direct == total)
                comparisons += 1
                positive += direct > 0
    check.check('zero and positive cases', 0 < positive < comparisons)
    print(
        'Targets, kernel entries, comparisons, positive',
        (targets, len(kernel), comparisons, positive),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
