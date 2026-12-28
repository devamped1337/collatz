"""Test the exact jump, selected sites, and ordinary first-visit source.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15857_jumps_of_the_lifted_count/evidence/main.py
from the root, optionally with --quick. Use Python integers and fractions
with tools. Test odd targets through 25 and k through eight, three finite
sets, and the first selected atom at H=50. Quick mode reduces the ranges
and omits enumeration of that atom. Allow a few seconds. No asymptotic
or infinite-orbit conclusion is tested.
"""

from collections import Counter
from fractions import Fraction as Q
from math import comb, isqrt

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1 if x % 2 else x) // 2


def lift(x, k):
    for _ in range(k):
        x = (3 * x + (x & -x)) // 2
    return x


def inverse(y, h, j, forbidden):
    """Count paths ending at y with no forbidden site before the end."""
    if j < 0 or j > h or y << h < 3**j:
        return 0
    if h == 0:
        return 1
    parents = [(2 * y, j)]
    if y % 3 == 2:
        parents.append(((2 * y - 1) // 3, j - 1))
    return sum(
        inverse(x, h - 1, i, forbidden) for x, i in parents if x not in forbidden
    )


def check_jumps(check, depth, maximum):
    cells = 0
    for k in range(1, depth + 1):
        jumps = Counter()
        for x in range(1, maximum * 4**k // 3**k + 1):
            jumps[lift(x, k)] += 1 if x % 2 == 0 else -1
        for y in range(1, maximum + 1, 2):
            even = inverse(y, 2 * k - 1, k, ())
            total = inverse(y, 2 * k, k, ())
            check.check(f'jump {k} {y}', jumps[y << k] == 2 * even - total)
            cells += 1
        if k == 1:
            endpoint = 2 * inverse(4, 1, 1, ()) - inverse(4, 2, 1, ())
            check.check('even target control', jumps[8] == 0 and endpoint == -1)
    return cells


def check_rows(check, targets, depth):
    hits = Counter()
    for x in range(1, (max(targets) << depth) + 1):
        y = x
        j = 0
        for h in range(depth + 1):
            if y in targets:
                hits[y, h, j] += 1
                break
            j += y % 2
            y = step(y)
    cells = 0
    for y in targets:
        source = {}
        for h in range(depth + 1):
            for j in range(h + 1):
                count = hits[y, h, j] - hits[y, h - 1, j]
                count -= Q(hits[y, h - 1, j - 1], 3)
                source[h, j] = count * Q(3**j, y << h)
                total = difference = Q(0)
                for (a, i), mass in source.items():
                    n, r = h - a, j - i
                    if 0 <= r <= n:
                        term = mass * Q(comb(n, r), 1 << n)
                        total += term
                        difference += term * (Q(n - 2 * r, n) if n else -1)
                direct = inverse(y, h, j, targets) * Q(3**j, y << h)
                previous = Q(0)
                if h:
                    previous = inverse(y, h - 1, j, targets) * Q(3**j, y << (h - 1))
                check.check(
                    f'row {targets} {y} {h} {j}',
                    total == direct and difference == previous - direct,
                )
                cells += 1
    return cells


def future(y, length):
    sites = set()
    for _ in range(length):
        y = step(y)
        sites.add(y)
    return sites


def separated(y, selected, length):
    sites = future(y, length)
    return y not in sites and all(
        w not in sites and y not in future(w, length) for w in selected
    )


def select(height):
    targets = set()
    sizes = Counter()
    earlier = set()
    for x in range(1, height + 1):
        current = x
        path = {x}
        excess = 0
        y = None
        for _ in range(height):
            excess += 2 * (current % 2) - 1
            if y is None and excess == isqrt(height) + 1:
                y = current
            current = step(current)
            path.add(current)
        if (
            y is not None
            and 3 <= y <= 1 << (isqrt(height - 1) + 1)
            and y % 2
            and y not in earlier
            and sizes[y.bit_length()] < y.bit_length()
            and separated(y, targets, height)
        ):
            sizes[y.bit_length()] += 1
            targets.add(y)
        earlier.update(path)
    return targets


def check_selection(check, quick):
    check.check(
        'both directions', not separated(7, {11}, 1) and not separated(11, {7}, 1)
    )
    check.check('distance cutoff', separated(11, {5}, 5) and not separated(11, {5}, 6))
    check.check('return', not separated(1, set(), 2))
    selected = [(h, select(h)) for h in range(2, 51, 2)]
    check.check(
        'first selected site', [(h, s) for h, s in selected if s] == [(50, {155})]
    )
    if quick:
        return
    height, targets = selected[-1]
    k = height // 2
    for y in targets:
        atom = Counter()
        for x in range(1, y * 4**k // 3**k + 1):
            if lift(x, k) == y << k:
                atom[x % 2] += 1
        even = inverse(y, height - 1, k, tuple(targets))
        total = inverse(y, height, k, tuple(targets))
        check.check(
            'first visits in selected atom',
            (atom[0], atom[1]) == (even, total - even) == (743, 680),
        )
        print('Selected atom, even and odd', atom[0], atom[1])


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    depth, maximum, limit = (4, 13, 6) if args.quick else (8, 25, 10)
    jumps = check_jumps(check, depth, maximum)
    rows = sum(
        check_rows(check, targets, limit)
        for targets in ((1, 2), (5, 8, 11), (3, 9, 17))
    )
    check_selection(check, args.quick)
    print('Jumps, first-visit cells', jumps, rows)
    expected = (28, 224) if args.quick else (104, 528)
    check.check('complete grids', (jumps, rows) == expected)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
