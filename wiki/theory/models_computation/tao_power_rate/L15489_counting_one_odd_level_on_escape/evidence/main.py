"""Check inverse excursions and equal-depth odd meetings by exact arithmetic.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15489_counting_one_odd_level_on_escape/evidence/main.py
The full run takes a few seconds or less. Use --quick for shorter words and
fewer odd starts. Neither mode checks an infinite orbit or a limiting rate.
"""

from fractions import Fraction
from itertools import pairwise

from tools import Checker, evidence_parser


def excursions(x, length):
    sites = [x]
    for _ in range(length):
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        sites.append(x)
    sites.reverse()

    # Compare the exponentials of the inverse gains.
    gains = [Fraction(1)]
    for y in sites[1:]:
        gains.append(2 * gains[-1] / (3 if y % 2 else 1))
    if min(gains) < 1:
        return None

    dates = [a for a, g in enumerate(gains) if g == min(gains[a:])]
    for a, b in pairwise(dates):
        ratio = gains[b] / gains[a]
        loss = 3 * (ratio * sites[a] - sites[b])
        if not 1 < ratio <= 2 or not 0 <= loss <= b - a:
            return False
        for i in range(a, b):
            # From i the total drop on any block is bounded by its
            # intersection length with the first excursion.
            for j in range(i + 1, length + 1):
                if gains[i] > gains[j] * 2 ** (min(j, b) - i):
                    return False
    return True


def orbit(x, depth):
    sites = [x]
    times = [0]
    for _ in range(depth):
        q = 3 * x + 1
        gap = (q & -q).bit_length() - 1
        x = q >> gap
        sites.append(x)
        times.append(times[-1] + gap)
    return sites, times


def first_entries(bits, depth, check):
    ray, _ = orbit(27, 2 * depth)
    index = {x: i for i, x in enumerate(ray[: depth + 1])}
    check.check('no return to the last tested site', ray.count(ray[depth]) == 1)
    matched = set()
    by_entry = set()
    before = after = 0
    heights = set()
    bad = []
    for x in range(1, 2**bits, 2):
        sites, times = orbit(x, depth)
        k = next((i for i, z in enumerate(sites) if z in index), None)
        if k is not None and index[sites[k]] == k:
            by_entry.add(x)
        if sites[-1] != ray[depth]:
            continue
        matched.add(x)
        m = sites.index(min(sites))
        before += m < k
        after += m > k
        if any(3 ** (m - i) >= 1 << (times[m] - times[i]) for i in range(m)):
            bad.append(x)
        completed = Fraction(x)
        for z in sites[:-1]:
            completed *= Fraction(3 * z + 1, 3 * z)
        heights.add(completed / 2 ** times[-1])

    check.check('first entries recover the class', matched == by_entry)
    check.check('suffix multipliers at minima', not bad, str(bad))
    check.check(
        'normalized completed heights', heights == {Fraction(ray[depth], 3**depth)}
    )
    return len(matched), sum(x % 3 != 0 for x in matched), before, after


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    length = 8 if args.quick else 12
    results = [excursions(x, length) for x in range(1, 2**length + 1)]
    check.check('widths and drops on all capped words', False not in results)
    check.check('capped count', results.count(True) == (88 if args.quick else 1292))

    bits, depth = (11, 12) if args.quick else (14, 30)
    counts = first_entries(bits, depth, check)
    expected = (16, 11, 0, 3) if args.quick else (80, 56, 9, 19)
    check.check(
        'class size, unit count, and two orderings', counts == expected, str(counts)
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
