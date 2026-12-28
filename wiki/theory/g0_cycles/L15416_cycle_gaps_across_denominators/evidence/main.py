"""Test finite counting steps for L15416 by signed rational cycles.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15416_cycle_gaps_across_denominators/evidence/main.py
Both modes take a few seconds or less. Use exact integers and fractions,
plus the repository evidence harness. The small run thresholds test the
partition only. They do not reproduce the asymptotic cutoff in the proof.
"""

from fractions import Fraction
from itertools import product
from math import gcd

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1) / 2 if x.numerator % 2 else x / 2


def cycles(limit):
    """Select one representative per primitive word up to rotation."""
    for n in range(1, limit + 1):
        for bits in product((0, 1), repeat=n):
            if not any(bits) or any(bits[i:] + bits[:i] <= bits for i in range(1, n)):
                continue
            carry = 0
            for i, bit in enumerate(bits):
                carry = 3**bit * carry + bit * 2**i
            yield Fraction(carry, 2**n - 3 ** sum(bits)), n
    yield Fraction(187, 5), 27
    yield Fraction(347, 5), 27


def counting(check, limit):
    closed = signed = product_ok = separated = True
    both = set()
    points = set()
    laps = []
    for start, n in cycles(limit):
        x = start
        sites = []
        correction = Fraction(1)
        k = 0
        for _ in range(n):
            sites.append(x)
            signed &= x * start > 0 and x.denominator == start.denominator
            if x.numerator % 2:
                k += 1
                correction *= 1 + 1 / (3 * x)
            x = step(x)
        closed &= x == start and len(set(sites)) == n
        separated &= points.isdisjoint(sites)
        points.update(sites)
        both.add(start > 0)
        minimum = min(sites, key=abs)
        signed &= gcd(start.denominator, 6) == 1 and minimum.numerator % 2 == 1
        signed &= start > 0 or minimum <= -1
        product_ok &= k > 0 and correction == Fraction(2**n, 3**k)
        product_ok &= (correction > 1) == (start > 0)
        laps.append(sites)
    check('one least lap for each chosen start', closed)
    check('disjoint cycles', separated)
    check(
        'one-step permutation of all periodic sites',
        {step(x) for x in points} == points,
    )
    check('sign, odd minimum, and reduced denominator', signed and len(both) == 2)
    check('signed gap after exponentiation', product_ok)
    check('controls of both signs', {1, 2, -1, -5, -7, -10} <= points)
    return laps


def runs(check, laps, horizon):
    """Test both cases of the cyclic run count with low cutoff two."""
    long_run = many_low = 0
    valid = True
    for sites in laps:
        if sites[0] < 0 or min(sites) > 2:
            continue
        n = len(sites)
        starts = [
            i
            for i in range(n)
            if sites[i - 1] <= 2
            and all(sites[(i + j) % n] > 2 for j in range(horizon + 1))
        ]
        if not starts:
            many_low += 1
            valid &= (horizon + 1) * sum(x <= 2 for x in sites) >= n
            continue
        long_run += 1
        for i in starts:
            valid &= sites[i] <= 4 and all(
                2 * sites[(i + j) % n] > sites[i] for j in range(horizon + 1)
            )
    check(f'both visit cases occur at horizon {horizon}', min(long_run, many_low) > 0)
    check(f'run starts and low-site count at horizon {horizon}', valid)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    laps = counting(checker.check, 8 if args.quick else 12)
    for horizon in (1, 3):
        runs(checker.check, laps, horizon)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
