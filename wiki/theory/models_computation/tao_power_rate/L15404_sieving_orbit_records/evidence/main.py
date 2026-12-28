"""Check word lifts, translation and resampling by exact finite counts.

Run from the repository root with uv run --no-sync python and this file.
Both modes take a few seconds or less. Quick mode shortens the low words.
The checks concern finite identities. They do not verify a limiting law.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from functools import reduce
from itertools import product
from operator import and_

from tools import Checker, evidence_parser


def pair(z, base, steps):
    """Use canonical offsets for multiplier three, including on negative inputs."""
    count = 0
    for _ in range(steps):
        if z % base:
            z = (3 * z + (-3 * z) % base) // base
            count += 1
        else:
            z //= base
    return z, count


def lifts(base, depth, classes, quotients):
    """Compare direct iteration of two rows with the lifted low pairs."""
    # The row base*x - base + 1 has one fixed nonzero departure.
    offset = (-3 * (base - 1) + (-3) % base) // base
    for w, (site, count) in enumerate(classes):
        other, j = pair(3 * w + offset, base, depth)
        for y in quotients:
            x = len(classes) * y + w
            if pair(x, base, depth) != (site + 3**count * y, count):
                return False
            lifted = other + 3 ** (j + 1) * y, j + 1
            if pair(base * x - base + 1, base, depth + 1) != lifted:
                return False
    return True


def translation(classes, d):
    """Check both marginals and the cost of the coupling including wraps."""
    size = len(classes)
    left = Counter()
    right = Counter()
    target = Counter()
    independent = Counter()
    changes = 0
    for w, cell in enumerate(classes):
        target[cell, w % d] += d
        for h in range(d):
            independent[cell, h] += 1
            v = (w + h) % size
            first = cell, (w + h) % d
            second = classes[v], v % d
            left[first] += 1
            right[second] += 1
            changes += first != second
    distance = (target - independent).total()
    return left == independent and right == target and 0 < distance <= changes


def moment(check, classes, quotients, k, d):
    """Compare conditioning on a quotient and cell with tuple resampling."""
    direct = defaultdict(list)
    refined = defaultdict(list)
    lengths = set()
    for w, cell in enumerate(classes):
        mask = 0
        length = 0
        for i, y in enumerate(quotients):
            x = len(classes) * y + w
            if (x - 1) % d:
                continue
            length += 1
            passes = x % 5 not in (0, 3) and x % 7 != 0
            if d == 1:
                passes &= x % 11 != 0 or x % 121 == 0
            direct[y, cell].append(passes)
            if passes:
                mask |= 1 << i
        if length:
            refined[cell, w % d].append(mask)
            lengths.add(length)

    # Sum conditional moments weighted by the number of eligible starts.
    observed = sum(
        Fraction(sum(hits) ** k, len(hits) ** (k - 1)) for hits in direct.values()
    )
    # Each set bit of the intersection gives one common passing quotient.
    resampled = 0
    for masks in refined.values():
        total = sum(
            reduce(and_, draws).bit_count() for draws in product(masks, repeat=k)
        )
        resampled += Fraction(total, len(masks) ** (k - 1))
    label = f'order {k} modulo {d}'
    check.check(
        f'{label} has mixed outcomes', any(0 < sum(h) < len(h) for h in direct.values())
    )
    check.check(f'{label} resamples exactly', observed == resampled)
    if d == 6:
        check.check('two progression lengths occur', len(lengths) == 2)


def main():
    """Run all checks on two bases."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    quotients = range(17, 34)
    samples = ((2, 8), (4, 4)) if args.quick else ((2, 10), (4, 5))
    for base, depth in samples:
        classes = [pair(w, base, depth) for w in range(base**depth)]
        print('Base, depth, classes', base, depth, len(set(classes)))
        check.check('two affine lifts', lifts(base, depth, classes, quotients))
        for d in (5, 6):
            check.check(f'translation modulo {d}', translation(classes, d))
        moment(check, classes, quotients, 3, 1)
        moment(check, classes, quotients, 2, 6)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
