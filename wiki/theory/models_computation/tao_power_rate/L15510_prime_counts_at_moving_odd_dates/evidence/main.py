"""Compare the two-sided readings of selected sites with actual odd returns.

Run at the repository root with uv run --no-sync python and this file.
Quick mode takes lengths six and nine. Full adds twelve. Integer and
modular checks use the repository tools and take a few seconds or less.
These tests do not verify an asymptotic distribution.
"""

from collections import Counter
from itertools import combinations, product
from math import gcd

from tools import Checker, evidence_parser


def rows(m):
    for x in range(1, 1 << (m + 1), 2):
        y = x
        word = []
        times = []
        sites = []
        for j in range(m):
            word.append(y % 2)
            if y % 2:
                times.append(j)
                sites.append(y)
                y = 3 * y + 1
            y //= 2
            if 3 ** len(times) <= 1 << (j + 1):
                break
        else:
            if y % 2:
                yield word, times, [*sites, y]


def read_sites(word, times, sites, q):
    """Use only complete pair sums to select the first of three pieces."""
    m = len(word)
    r = len(times)
    x, y = sites[0], sites[-1]
    power = 3**r
    d = power - (1 << m)
    c = sum((1 << j) * 3 ** (r - 1 - i) for i, j in enumerate(times))
    g = gcd(c, d)
    if g != gcd(y - x, d):
        return False
    if ((d // g) * x + c // g) * pow(2, -m, q) % q != ((y - x) // g) % q:
        return False

    # Cuts on pair boundaries, with an unpaired final bit at length nine.
    cuts = (0, 2 * ((m + 3) // 6), 2 * ((m + 1) // 3), m)
    counts = [sum(word[:cut]) for cut in cuts]
    for dates in combinations(range(1, r), 2):
        gap = next(
            i
            for i in range(3)
            if all(not counts[i] <= j < counts[i + 1] for j in dates)
        )
        a, b = cuts[gap : gap + 2]
        visible = {}
        u = x % q
        for j in range(a):
            visible[j] = u
            u = ((3 * u + 1) if word[j] else u) * pow(2, -1, q) % q
        u = y % q
        for j in reversed(range(b, m)):
            u = ((2 * u - 1) * pow(3, -1, q) if word[j] else 2 * u) % q
            visible[j] = u
        if any(visible.get(times[j]) != sites[j] % q for j in dates):
            return False
    return True


def joint_hits(p, translation):
    # Two odd departures on the left, arrival on the right and displacement.
    counts = Counter()
    for x, y in product(range(p), repeat=2):
        values = (x, 3 * x + translation, y, y - x)
        zeros = [i for i, v in enumerate(values) if v % p == 0]
        counts.update(combinations(zeros, 2))
    expected = dict.fromkeys(combinations(range(4), 2), 1)
    expected[0, 1] = 0 if translation % p else p
    return all(counts[pair] == size for pair, size in expected.items())


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    for m in (6, 9) if args.quick else (6, 9, 12):
        population = list(rows(m))
        check.check(
            f'row size at length {m}', len(population) == {6: 8, 9: 38, 12: 226}[m]
        )
        check.check(
            f'two selected dates and divided displacement at length {m}',
            all(
                read_sites(word, times, sites, 25 * 7)
                for word, times, sites in population
            ),
        )
    for p in (5, 7, 11):
        check.check(f'separate roots at {p}', joint_hits(p, 1))
        check.check(f'exceptional translation at {p}', joint_hits(p, p))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
