"""Check the joint shift test and the preservation of small prime powers.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15421_exceptional_horizons_and_all_critical_mixtures/evidence/main.py
The full run uses integer arithmetic and the repository tools and takes a few
seconds. The quick run keeps one tuple. Neither tests a limiting density.
"""

from collections import Counter
from itertools import product
from math import gcd, lcm

from tools import Checker, evidence_parser


def joint(primes, scale, multiplier, check):
    """Enumerate the image of every residue pair and the hit fibers."""
    orders = []
    for p in primes:
        d = len(
            {
                pow(3, x, p) * pow(2, y, p) % p
                for x, y in product(range(p - 1), repeat=2)
            }
        )
        orders.append(d // gcd(d, scale * multiplier))
    period = lcm(*orders)
    counts = Counter()
    for a, b in product(range(period), repeat=2):
        v, u = scale * a, scale * b
        image = tuple(
            pow(3, multiplier * v, p) * pow(2, -multiplier * u, p) % p for p in primes
        )
        counts[image] += 1
    label = f'primes {primes}, scale {scale}, multiplier {multiplier}'
    check.check(
        f'{label} has the predicted projection orders',
        [len({image[i] for image in counts}) for i in range(len(primes))] == orders,
    )
    check.check(
        f'{label} gives the simultaneous bound for every target',
        len(counts) % period == 0 and max(counts.values()) <= period,
    )
    shift_period = lcm(*(p - 1 for p in primes))
    for j in range(-shift_period, shift_period + 1):
        if not j:
            continue
        target = tuple(pow(2, -j, p) for p in primes)
        if counts[target] and any(
            pow(2, abs(j) * n, p) != 1 for p, n in zip(primes, orders, strict=True)
        ):
            check.check(f'{label} shift condition at {j}', False)
            return
    check.check(f'{label} meets the nonzero shift condition', True)


def valuations(primes, multiplier, check):
    """Compare the central congruences before and after raising to a power."""
    for p in primes:
        for power in range(1, 5):
            modulus = p**power
            for v, u in product(range(1, 33), repeat=2):
                before = pow(3, v, modulus) == pow(2, u, modulus)
                after = pow(3, multiplier * v, modulus) == pow(
                    2, multiplier * u, modulus
                )
                if before != after:
                    check.check(
                        f'valuation preservation at {p}, power {power}, pair {v}, {u}',
                        False,
                    )
                    return
    check.check(f'multiplier {multiplier} preserves all tested prime powers', True)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    primes = (5, 7, 13, 17, 19)
    joint(primes, 6, 23 * 29, check)
    valuations(primes, 23 * 29, check)
    if not args.quick:
        joint(primes, 5, 23, check)
        joint((5, 7, 7, 13), 4, 29, check)
        valuations(primes, 23, check)
    check.check(
        'a factor of p-1 can create a hit', (3 - 2) % 5 != 0 and (3**2 - 2**2) % 5 == 0
    )
    check.check(
        'a factor of p can increase a valuation',
        (3**2 - 2**2) % 25 == 5 and (3**10 - 2**10) % 25 == 0,
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
