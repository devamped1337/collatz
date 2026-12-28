"""Check fixed-count endpoint groups and the balanced-prefix construction.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15859_tilted_records_and_logarithmic_stopping/evidence/main.py
Use exact Python integers and the shared checker. Allow a few seconds.
Tests cover finite rows. They do not verify decay or sample infinite orbits.
"""

from collections import Counter

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1 if x % 2 else x) // 2


def check_groups(h, check):
    """Compare direct endpoints with a decomposition by first visit."""
    k = 11 * h // 20
    cells = repeats = after = no_return = 0
    direct, split, distinct, first = Counter(), Counter(), Counter(), Counter()
    start = 1
    for b in range((h + 19) // 20, h // 5 + 1):
        bound = 1 << b
        for x in range(start, bound + 1):
            y, count = x, 0
            seen = set()
            arrival = None
            for i in range(h + 1):
                if y == 1 and arrival is None:
                    arrival = i, count
                if i == h:
                    break
                seen.add(y)
                count += y % 2
                y = step(y)
            if count == k:
                direct[y] += 1
                if len(seen) == h and y not in seen:
                    distinct[y] += 1
                    no_return += 1
                if y not in seen:
                    first[y] += 1
                if y > 2 and y not in seen:
                    split[y] += 1
                elif y in seen:
                    repeats += 1
            if arrival is None and y == 2:
                arrival = h + 1, count
            if arrival is not None:
                t, j = arrival
                if j + (h - t + 1) // 2 == k:
                    split[1 + (h - t) % 2] += 1
                    after += t == h + 1
        check.check(f'cycle groups {h}, {b}', direct == split)
        check.check(f'distinct sites {h}, {b}', distinct == first)
        cells += 1
        start = bound + 1
    return cells, repeats, after, no_return


def check_prepending(z, h, check):
    """Enumerate balanced prefixes by both forward and inverse iteration."""
    k = 11 * h // 20
    y, excess, length = z, 0, 0
    while length < h and excess < 2 * k - h and y > 1:
        excess += 2 * (y % 2) - 1
        y = step(y)
        length += 1
    if excess != 2 * k - h or excess <= 0:
        return 0
    r = h - length
    check.check(f'even length {z}, {h}', r % 2 == 0)
    level = {(z, 0)}
    for i in range(r):
        new = set()
        for site, odds in level:
            if i - odds < r // 2:
                new.add((2 * site, odds))
            if odds < r // 2 and site % 3 == 2:
                new.add(((2 * site - 1) // 3, odds + 1))
        level = new
    cap = (z << r) // (3 ** (r // 2))
    direct = set()
    for x in range(1, cap + 1):
        value, odds = x, 0
        for _ in range(r):
            odds += value % 2
            value = step(value)
        if value == z and 2 * odds == r:
            direct.add((x, odds))
    check.check(f'balanced prefixes {z}, {h}', direct == level)
    for x, _ in level:
        site, count = x, 0
        for _ in range(h):
            count += site % 2
            site = step(site)
        check.check(f'fixed count {z}, {h}, {x}', (site, count) == (y, k))
    return len(level)


def check_strict(h, check):
    """At slope 1/16 compare the strict and tilted inequalities exactly."""
    strict = weaker = 0
    for x in range(1, 1 << h, 2):
        if not x % 3:
            continue
        sites, counts = [x], [0]
        for _ in range(h):
            counts.append(counts[-1] + sites[-1] % 2)
            sites.append(step(sites[-1]))
        y, j = sites[-1], counts[-1]
        if not y % 2 or 2 * j < h:
            continue
        guarded = all(
            3 ** (16 * (j - counts[i])) <= 1 << (15 * (h - i)) for i in range(h)
        )
        if all(sites[i] ** 16 > y**16 << (h - i) for i in range(h)):
            check.check(f'strict arrival {h}, {x}', guarded)
            strict += 1
        elif guarded:
            weaker += 1
    return strict, weaker


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    depth, prefix, guard = (50, 23, 10) if args.quick else (65, 35, 15)
    groups = [check_groups(h, check) for h in range(5, depth + 1)]
    arrivals = sum(
        check_prepending(z, h, check)
        for z in (7, 11, 25, 31, 41, 82)
        for h in range(20, prefix + 1)
    )
    guards = [check_strict(h, check) for h in range(2, guard + 1)]
    counts = tuple(sum(c) for c in zip(*groups, strict=True)) + (arrivals,)
    counts += tuple(sum(c) for c in zip(*guards, strict=True))
    print('Cells, repeats, next hits, distinct, balanced, strict, tilted only', counts)
    expected = (
        (195, 47, 7, 29, 27, 28, 5) if args.quick else (328, 209, 67, 847, 215, 761, 7)
    )
    check.check('complete grid and controls', counts == expected)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
