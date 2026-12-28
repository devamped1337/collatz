"""Exact lift, count, and offset checks for two ages.

Run at the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15458_counted_agreement_at_two_ages/evidence/main.py
Uses repository tools and integers. Both modes take a few seconds or less.
--quick reduces the digit ranges. No asymptotic estimate is certified.
"""

from collections import Counter
from itertools import product
from math import comb

from tools import Checker, evidence_parser


def advance(x, steps):
    odd = 0
    for _ in range(steps):
        odd += x % 2
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return x, odd


def lift_check(ell, r, k):
    """Use all constant-floor cells, including the endpoint on the left."""
    b = 3 ** max(k, 0)
    c = 3 ** max(-k, 0)
    width = 2**ell
    height = 2 ** (ell + r) * c
    counts = Counter()
    correct = True
    for a, u, t in product(range(b), range(width), range(height)):
        # Fractions in the two cells are u/width and t/height.
        v = a * width + u
        w = (height * a + t) // b
        i, first = advance(v, ell)
        j, second = advance(w, ell + r)
        counts[first, second] += 1
        for m in (1, 4):
            index = b * m + a
            x = width * index + u
            y = (height * index + t) // b
            first_lift = (b * 3**first * m + i, first)
            second_lift = (c * 3**second * m + j, second)
            correct &= advance(x, ell) == first_lift
            correct &= advance(y, ell + r) == second_lift

    expected = {
        (i, j): b * c * comb(ell, i) * comb(ell + r, j)
        for i, j in product(range(ell + 1), range(ell + r + 1))
    }
    return correct, counts == expected


def clocks(x, n):
    """A sparse change giving cycles with odd counts zero, one, and two."""
    changes = {3: 5, 5: 3, 6: 6}
    points = [(x, 0)]
    for _ in range(n):
        y, count = points[-1]
        points.append((changes.get(y, advance(y, 1)[0]), count + y % 2))
    return points


def offsets(first, second, radius):
    return {
        (j - i, b - a)
        for i, (x, a) in enumerate(first)
        for j, (y, b) in enumerate(second)
        if x == y and abs(j - i) <= radius
    }


def offset_check(check):
    # All these paths reach one of the three specified cycles by date 20.
    paths = [clocks(x, 48) for x in range(1, 17)]
    cycles = {1: (2, 1), 2: (2, 1), 3: (2, 2), 5: (2, 2), 6: (1, 0)}
    check.check('cycle coverage', {path[20][0] for path in paths} == set(cycles))
    shifts = set()
    cosets = True
    for first, second in product(paths, repeat=2):
        original = offsets(first, second, 16)
        if original:
            a, c = min(original)
            p, q = cycles[first[20][0]]
            cosets &= a - p < -16 and original == {
                (a + p * i, c + q * i) for i in range(33) if a + p * i <= 16
            }
        for s, t in ((1, 5), (4, 0), (2, 2)):
            delta = first[s][1] - second[t][1]
            translated = {
                (a + s - t, c + delta) for a, c in original if abs(a + s - t) <= 10
            }
            x, y = first[s][0], second[t][0]
            actual = offsets(clocks(x, 40), clocks(y, 40), 10)
            if translated != actual:
                shifts.add((first[0][0], second[0][0], s, t))
    check.check('cycle cosets at all tested offsets', cosets)
    check.check('translation in dates and counts', not shifts, str(sorted(shifts)[:3]))


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    limit = 1 if args.quick else 3
    triples = list(product(range(limit + 1), range(limit + 2), range(-2, 3)))
    checks = [lift_check(*triple) for triple in triples]
    for i, name in enumerate(('affine lifts', 'joint binomial counts')):
        failures = [
            triple
            for triple, result in zip(triples, checks, strict=True)
            if not result[i]
        ]
        check.check(
            f'{name} at {len(triples)} triples', not failures, str(failures[:3])
        )
    real = Counter(advance(v, 2)[1] for v in range(4))
    integer = Counter(advance(4 * a // 3, 2)[1] for a in range(3))
    check.check('real rounding at one lap', real == {0: 1, 1: 2, 2: 1})
    check.check('integer rounding at one lap', integer == {0: 1, 1: 2})
    offset_check(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
