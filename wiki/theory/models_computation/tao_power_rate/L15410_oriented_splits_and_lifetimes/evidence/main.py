"""Enumerate fair prefixes and test the finite cut identities.

Run uv run --no-sync python with this file from the repository root.
Use exact integers and the repository harness. The full check exhausts
all prefixes through depth ten in four families. Quick mode stops at
seven. Both take a few seconds or less. The checks do not test any limit.
"""

from itertools import combinations

from tools import Checker, evidence_parser


def count(y, n):
    """Count the odd steps at the specified start by forward iteration."""
    result = 0
    for _ in range(n):
        result += y % 2
        y = (3 * y + 1) // 2 if y % 2 else y // 2
    return result


def widths(counts, subsets):
    """Measure the positive width of each nontrivial directed split."""
    values = [0] * len(subsets)
    for mask in range(1, len(values) - 1):
        high = min(counts[i] for i in subsets[mask])
        low = max(counts[i] for i in subsets[-1 - mask])
        values[mask] = max(0, high - low)
    return values


def cumulative(values, size):
    """Sum over all submasks by adding one available bit at a time."""
    sums = values.copy()
    for i in range(size):
        bit = 1 << i
        for mask in range(len(values)):
            if mask & bit:
                sums[mask] += sums[mask ^ bit]
    return sums


def adjacent_product(counts, low, middle, high):
    return (counts[middle] - counts[low]) * (counts[high] - counts[middle])


def sample(shifts, depth, check):
    size = len(shifts)
    subsets = [[i for i in range(size) if mask & (1 << i)] for mask in range(1 << size)]
    pairs = list(combinations(range(size), 2))
    triples = list(combinations(range(size), 3))
    counts = [[0] * size]
    cuts = [widths(counts[0], subsets)]
    inversion = variation = drift = product = True
    mixed_nodes = strict = losses = 0
    for n in range(depth + 1):
        step = 1 << n
        children = [
            [count(y + shift, n + 1) for shift in shifts] for y in range(2 * step)
        ]
        child_cuts = [widths(child, subsets) for child in children]
        for y, row in enumerate(counts):
            summed = cumulative(cuts[y], size)
            inversion &= summed[-1] == max(row) - min(row)
            for mask, indices in enumerate(subsets[1:], 1):
                inversion &= summed[-1 - mask] == max(row) - max(
                    row[i] for i in indices
                )

            left, right = children[y], children[y + step]
            mixed = set()
            for i, j in pairs:
                move = (left[i] - row[i]) != (left[j] - row[j])
                departure = move and row[i] == row[j]
                if departure:
                    mixed.add(row[i])
                after = abs(left[i] - left[j]) + abs(right[i] - right[j])
                drift &= after == 2 * (abs(row[i] - row[j]) + departure)
            mixed_nodes += bool(mixed)
            change = sum(
                abs(a + b - 2 * before)
                for before, a, b in zip(cuts[y], child_cuts[y], child_cuts[y + step])
            )
            variation &= change <= 4 * len(mixed)

            for triple in triples:
                i, j, k = sorted(triple, key=row.__getitem__)
                if row[i] < row[j] < row[k]:
                    strict += 1
                    before = adjacent_product(row, i, j, k)
                    a = adjacent_product(left, i, j, k)
                    b = adjacent_product(right, i, j, k)
                    product &= min(a, b) >= 0 and a + b <= 2 * before
                    losses += a + b < 2 * before
        counts, cuts = children, child_cuts
    print('Shifts', shifts, 'mixed nodes', mixed_nodes, 'strict triples', strict)
    check.check('all subfamily maximum differences and the whole range', inversion)
    check.check('pair drift equals departures from zero', drift and mixed_nodes > 0)
    check.check(
        'conditional cut variation is bounded by twice the mixed levels', variation
    )
    if triples:
        check.check(
            'strict sectors include genuine losses of gap product',
            product and losses > 0,
        )
    return [sum(column) for column in zip(*cuts)]


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    depth = 7 if args.quick else 10
    print('Maximum parent depth', depth)
    for shifts in ((0, 1), (0, 1, 2, 5), (0, 3, 6, 9), (0, 1, 9, 32, 257)):
        totals = sample(shifts, depth, check)
        if len(shifts) == 2:
            check.check(
                'both orientations of a pair have the same weight',
                totals[1] == totals[2] > 0,
            )
        if shifts == (0, 1, 2, 5):
            print('Terminal sums by high-side mask', totals)
            check.check(
                'a cut and its reverse have different weights', totals[1] != totals[-2]
            )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
