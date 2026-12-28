"""Compare exact joint counts by forward iteration and by whole laps.

Run from the repository root with uv run --no-sync python and this file.
Allow a few seconds. Add --quick for smaller samples. The odd offset five
is only a control for the finite identities. No limits are tested.
"""

from collections import Counter
from fractions import Fraction
from math import comb, perm

from tools import Checker, evidence_parser


def step(x, offset):
    if x % 2:
        return (3 * x + offset) // 2
    return x // 2


def direct(cutoff, dates, offset):
    """Keep the full history and test every site for distinctness."""
    rows = {t: Counter() for t in dates}
    for y in range(1, cutoff + 1):
        x = y
        k = 0
        seen = set()
        for t in range(max(dates) + 1):
            seen.add(x)
            if t in rows:
                rows[t][x, k, len(seen) == t + 1] += 1
            k += x % 2
            x = step(x, offset)
    return rows


def by_laps(cutoff, dates, offset):
    """Stop at the first repeat or the last date, whichever comes first."""
    rows = {t: Counter() for t in dates}
    valid = True
    cycles = set()
    for y in range(1, cutoff + 1):
        path = {}
        x = y
        k = 0
        while x not in path and len(path) <= max(dates):
            t = len(path)
            path[x] = t, k
            if t in rows:
                rows[t][x, k, True] += 1
            k += x % 2
            x = step(x, offset)
        if x not in path:
            continue
        t0, j0 = path[x]
        cycle = list(path)[t0:]
        p = len(cycle)
        q = k - j0
        cycles.add((min(cycle), p, q))
        for v in cycle:
            t, j = path[v]
            w = step(v, offset)
            h, i = path[w]
            # Compare the first-visit marks on this edge after phase shift.
            lap = int(h < t)
            factor = Fraction(v * 3 ** (v % 2), 2 * w)
            mark = Fraction(y * 3**j, v << t)
            shifted = Fraction(y * 3**i, w << h)
            valid &= shifted == mark * factor * Fraction(2**p, 3**q) ** lap
            for date in dates:
                r, remainder = divmod(date - t, p)
                if not remainder and r > 0:
                    rows[date][v, j + r * q, False] += 1
    return rows, valid, sorted(cycles)


def excess(x):
    s = 0
    while s < 5 and (x - 1) % 3 == 0:
        x = (x - 1) // 3 + 1
        s += 1
    return s


def potential():
    """Check all transitions at g <= 4 and the affine bound for g >= 5."""
    a = [3, 0, Fraction(55, 3), 13, 9, 0]
    b = [0, Fraction(3, 4), 0, 0, 0, Fraction(21, 64)]
    # x mod 2^5 3^5 determines g up to 4 and both capped valuations.
    for x in range(1, 32 * 3**5, 2):
        if x % 3 == 0:
            continue
        w = 3 * x + 1
        g = (w & -w).bit_length() - 1
        if g > 4:
            continue
        s = excess(x)
        target = excess(w >> g)
        e = 12 if g >= 3 and s == 0 else 0
        if 34 * (b[s] + e) < 1 - a[s] + Fraction(2**g, 3) * a[target]:
            return False
    slope = Fraction(34 * 3, 16) - max(a) / 3
    return min(a) >= 0 and 32 * slope >= 1


def likelihood(lengths):
    for r in lengths:
        for h in range(1, min(8, r) + 1):
            for j in range(h + 1):
                for i in range(r + 1):
                    lhs = 2**h * (comb(r - h, i - j) if i >= j else 0)
                    rhs = 2**h * perm(i, j) * perm(r - i, h - j) * comb(r, i)
                    if lhs * perm(r, h) != rhs:
                        return False
    return True


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    cutoff = 512 if args.quick else 4096
    dates = [0, 9, 30, 60] if args.quick else [0, 9, 30, 60, 97, 120, 251]
    for offset in (1, 5):
        rows = direct(cutoff, dates, offset)
        by_date, valid, cycles = by_laps(cutoff, dates, offset)
        check.check(f'first-visit decomposition for offset {offset}', rows == by_date)
        check.check(f'edge phases for offset {offset}', valid)
        print('Cycles by minimum, length and odd count', cycles)
        counts = rows[60]
        peaks = [
            max((n for (x, _, f), n in counts.items() if x >= 3 and f == part), default=0)
            for part in (True, False)
        ]
        mixed = sorted(
            (n + counts[x, k, False], x, k, n)
            for (x, k, first), n in counts.items()
            if x >= 3 and first and counts[x, k, False]
        )
        if offset == 1:
            expected = ([8, 0], []) if args.quick else ([50, 0], [])
        else:
            expected = (
                ([2, 37], [(26, 49, 35, 1)])
                if args.quick
                else ([16, 230], [(214, 38, 33, 13)])
            )
        check.check(f'peaks and mixed group at offset {offset}', (peaks, mixed[-1:]) == expected)
        print('Offset, peaks, largest mixed group', offset, peaks, mixed[-1:])
    check.check('prefix likelihoods', likelihood([12] if args.quick else [12, 30, 75]))
    check.check('cycle potential', potential())
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
