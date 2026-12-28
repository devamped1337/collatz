"""Finite allocations and the gaps between attainable weights.

uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15802_first_entries_with_prescribed_weights/evidence/main.py
Run at the repository root. All comparisons use integers or fractions.
No external input. Quick mode reduces the supplies, weights and grids.
The full run takes seconds.
"""

from bisect import bisect_left
from fractions import Fraction as F
from itertools import product
from math import gcd

from tools import Checker, evidence_parser


def triples(total):
    """Every distribution of total identical objects on three outcomes."""
    for i in range(total + 1):
        for j in range(0, total - i + 1):
            yield i, j, total - i - j


def allocations(checker, quick):
    """Compare aggregate allocations to labelled ones and two relaxations."""
    pairs = [(1, 1), (1, 2), (2, 3), (2, 5)]
    exact = lower = distance = True
    strict = equal = cases = 0
    for w, z in pairs:
        for c, d in product(range(1, 3 if quick else 4), repeat=2):
            weights = [w] * c + [z] * d
            total = sum(weights)
            assignments = set()
            for choices in product(range(3), repeat=c + d):
                n = [0] * 3
                for ix, wt in zip(choices, weights, strict=True):
                    n[ix] += wt
                assignments.add(tuple(n))
            typed = {
                tuple(w * a + z * b for a, b in zip(u, v, strict=True))
                for u in triples(c)
                for v in triples(d)
            }
            exact &= assignments == typed
            # Work in units 1/(total*h) for a target denominator h.
            for h in range(2, 6 if quick else 9):
                attainable = sorted(
                    {
                        h * (w * i + z * j)
                        for i in range(total // w + 2)
                        for j in range(total // z + 2)
                    }
                )
                for row in triples(h):
                    cases += 1
                    target = [total * x for x in row]
                    opt = min(
                        sum(
                            max(0, x - h * y)
                            for x, y in zip(target, alloc, strict=True)
                        )
                        for alloc in typed
                    )
                    gaps = []
                    for x in target:
                        i = bisect_left(attainable, x)
                        if x == attainable[i]:
                            gaps.append((0, 0))
                        else:
                            gaps.append((x - attainable[i - 1], attainable[i] - x))
                    distance &= sum(min(a, b) for a, b in gaps) <= 2 * opt
                    best = F(0)
                    # A piecewise linear maximum is attained at a breakpoint.
                    for a, b in gaps:
                        if a + b:
                            best = max(
                                best,
                                F(
                                    sum(min(b * lft, a * rgt) for lft, rgt in gaps),
                                    a + b,
                                ),
                            )
                    lower &= best <= opt
                    strict += int(best < opt)
                    if w == z:
                        equal += int(opt == best)
                        lower &= opt == best
    checker.check('Labelled and type allocations coincide', exact)
    checker.check(f'Nearest-distance bound for {cases} finite problems', distance)
    checker.check(
        'Best scalar lower bound, with equality at equal weights', lower and equal > 0
    )
    checker.check('Some supplies force strict loss beyond the scalar bound', strict > 0)


def realizations(checker, quick):
    """Split a scalar weight at prescribed means using two lattice points."""
    valid = bracket = True
    n = 0
    for w, z in product(range(1, 5 if quick else 8), repeat=2):
        if gcd(w, z) != 1:
            continue
        for c, d in [(1, 1), (2, 3), (5, 1)]:
            total = w * c + z * d
            start = max((z * total + c - 1) // c, (w * total + d - 1) // d)
            for q in range(start, start + (13 if quick else 77)):
                n += 1
                a = F(q * c, total)
                b = F(q * d, total)
                # Locate consecutive points on the affine lattice w*x+z*y=q.
                x0 = (q * pow(w, -1, z)) % z
                x = x0 + ((a - x0) // z) * z
                y = (q - w * x) // z
                t = (a - x) / z
                bracket &= x >= 0 and y >= w and 0 <= t <= 1
                valid &= (
                    w * x + z * y == q == w * (x + z) + z * (y - w)
                    and x + t * z == a
                    and y - t * w == b
                )
    checker.check(f'Nonnegative mixtures for {n} scalar targets', bracket)
    checker.check('Exact prescribed means and constant allocated weight', valid)


def area(n, lo, hi):
    """Integral of the distance to n on [lo,hi], assuming n is exterior."""
    return (abs(lo - n) + abs(hi - n)) * (hi - lo) / 2


def grids(checker, quick):
    """Test spacing on positive semigroups with two rational weights."""
    cover = far = spacing = True
    count = 0
    pairs = [(3, 2), (7, 5), (17, 12), (41, 29)][: 3 if quick else 4]
    for p, q in pairs:
        for scale in [144, 325] if quick else [140, 144, 319, 325, 817]:
            # The weight differs from p/q by 1/(scale*q*q).
            theta = F(p, q) + F(1, scale * q * q)
            cover &= sorted((i * p) % q for i in range(q)) == list(range(q))
            cover &= max(abs(i * theta - F(i * p, q)) for i in range(q)) <= F(
                1, scale * q
            )
            for r in (1, 2, q, 2 * q):
                count += 1
                points = sorted(
                    {
                        i * theta + j
                        for i in range(2 * r + 2)
                        for j in range(2 * r + 2)
                        if r <= i * theta + j <= 2 * r
                    }
                )
                # Both endpoints are representable, so distant values do not matter.
                spacing &= points[0] == r and points[-1] == 2 * r
                far &= all(abs(x * q - round(x * q)) <= F(1, 16) for x in points)
                gaps = F()
                integral = F()
                for x, y in zip(points[:-1], points[1:], strict=True):
                    mid = (x + y) / 2
                    gaps += (y - x) ** 2 / 4
                    integral += area(x, x, mid) + area(y, mid, y)
                spacing &= gaps == integral and integral / r >= F(1, 16 * q)
    checker.check('Permuted rational grid and small perturbations', cover)
    checker.check('All nearby sums stay inside narrow lattice neighborhoods', far)
    checker.check(f'Exact integrals and lower bounds on {count} scales', spacing)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    allocations(checker, args.quick)
    realizations(checker, args.quick)
    grids(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
