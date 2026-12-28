"""Check stabilization at finite heights and the fixed-order majorant.

Run from the repository root with uv run --no-sync python and this file.
Both modes use integer and rational arithmetic and take a few seconds or
less. No nonzero limiting law or tail probability is tested.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import comb

from tools import Checker, evidence_parser


def path(x):
    sites = []
    h = 0
    while x != 1:
        sites.append((x, h))
        z = 3 * x + 1
        g = (z & -z).bit_length() - 1
        h += g
        x = z >> g
    return sites


def matches(limit, check):
    """Follow both adjusted dates until either input reaches one."""
    rows = []
    for x in range(1, limit + 1, 2):
        sites = path(x)
        rows.extend([sites[1:], sites[2:]])
    total = multiple = 0
    for i, left in enumerate(rows):
        for j, right in enumerate(rows):
            pairs = list(zip(left, right))
            active = [
                (n, h - k)
                for n, ((y, h), (z, k)) in enumerate(pairs, start=1)
                if y == z
            ]
            if not active:
                continue
            total += 1
            multiple += len(active) > 1 and i != j
            first, difference = active[0]
            check.check(
                f'adjusted rows {i} and {j}',
                active == [(n, difference) for n in range(first, len(pairs) + 1)],
            )
    return total, multiple


def strip_three(x):
    while x % 3 == 0:
        x //= 3
    return x


def factorizations(m, p):
    count = 1
    q = 2
    while q * q <= m:
        exponent = 0
        while m % q == 0:
            exponent += 1
            m //= q
        count *= comb(p + exponent - 1, exponent)
        q += 1
    return count * (p if m > 1 else 1)


def majorant(limit, p, check):
    """Group all dates by their common product after removing threes."""
    weights = defaultdict(Fraction)
    for inputs in product(range(1, limit + 1, 2), repeat=p):
        m = 1
        for x in inputs:
            m *= x
        weights[strip_three(m)] += Fraction(2**p, m)
    for m, weight in weights.items():
        bound = Fraction(3**p * factorizations(m, p), m)
        check.check(f'product {m} at order {p}', weight**2 <= bound**2)
    return len(weights)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    pairs = matches(31 if args.quick else 127, check)
    counts = [
        majorant(15 if args.quick else 31, p, check)
        for p in (1, 2, 3)
    ]
    check.check('adjusted pairs', pairs == ((82, 28) if args.quick else (694, 422)))
    check.check('product counts', counts == ([5, 15, 35] if args.quick else [11, 65, 275]))
    print('Surviving pairs at some date, repeated matches of different rows', pairs)
    print('Distinct stripped products at orders one through three', counts)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
