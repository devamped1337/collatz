"""Check strict arrival groups, their translates and prime weights.

Run at the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15466_clusters_of_strict_first_arrivals/evidence/main.py
Uses integer and rational arithmetic. Quick mode takes fewer translates
and two sieve primes. The asymptotic results and (P) are not tested.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod

from tools import Checker, evidence_parser


def path(x, steps):
    sites = [x]
    for _ in range(steps):
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        sites.append(x)
    return sites


def odds(sites):
    return sum(x % 2 for x in sites[:-1])


def groups(check, quick):
    """Translate two triples with the same counts but opposite imbalances."""
    r = 19
    triples = [(7, (1609, 1615, 1627)), (31, (7291, 7297, 7303))]
    signs = set()
    for b, bases in triples:
        check.check(
            f'pairwise coprime at {b}',
            all(gcd(x, y) == 1 for x, y in combinations(bases, 2)),
        )
        for v in bases:
            sites = path(v, 2 * r)
            check.check(
                f'strict arrival from {v}',
                v % 6 == 1
                and sites[-1] == b
                and odds(sites) == r
                and 0 < b * 4**r - v * 3**r < 4 ** (r - 1)
                and all(x**16 > b**16 << (2 * r - i) for i, x in enumerate(sites[:-1])),
            )
        for h in range(r + 1, r + (3 if quick else 14)):
            copied = path(b, h)
            j = odds(copied)
            signs.add((2 * j > h) - (2 * j < h))
            s = abs(2 * j - h)
            target = -1 if 2 * j < h else 0
            # Starting at -1 modulo 2^s gives s ones, at 0 gives s zeros.
            rho = (target - copied[-1]) * pow(3, -h - 2 - j, 2**s) % 2**s
            g = 3 ** (h + 2 + (h + s) // 2)
            offset = path(b + 2**h * 3 ** (h + 2) * rho, h + s)[-1]
            valid = True
            for u in range(1, 5 if quick else 33):
                n = rho + 2**s * u
                x = b + 2**h * 3 ** (h + 2) * n
                for v in bases:
                    p = v + 2 ** (2 * r + h) * 3 ** (h + 2 - r) * n
                    sites = path(p, 2 * r + h + s)
                    tail = sites[2 * r :]
                    valid &= (
                        gcd(p, 6) == 1
                        and tail[0] == x
                        and odds(sites[: 2 * r + 1]) == r
                        and all(
                            value**16 > x**16 << (2 * r - i)
                            for i, value in enumerate(sites[: 2 * r])
                        )
                        and all((a - c) % 2 == 0 for a, c in zip(copied[:-1], tail[:h]))
                        and all(a % 2 == target % 2 for a in tail[h:-1])
                        and 2 * odds(sites) == len(sites) - 1
                        and sites[-1] == g * u + offset
                    )
            check.check(f'common balanced continuation at {b} for {h} bits', valid)
    check.check('all three imbalance cases', signs == {-1, 0, 1})


def character_coefficients(check, primes):
    """Compare expansion in reduced classes with a full period average."""
    # Use three forms 2u + b, with the middle form tested for primality.
    forms = (1, 3, 5)
    tested = 3
    roots = {(p, b): (-b * pow(2, -1, p)) % p for p in primes for b in forms}
    terms = []
    for labels in product((0, *forms), repeat=len(primes)):
        choices = [(p, b) for p, b in zip(primes, labels) if b]
        d = prod(p for p, _ in choices)
        if d <= 35:
            # A rational coefficient suffices for the character identity.
            terms.append((Fraction(1, d), choices))

    # Expand one modified sum in root indicators, then square it.
    linear = defaultdict(Fraction)
    for weight, choices in terms:
        factors = [(p, b) for p, b in choices if b != tested]
        scale = weight / prod(p - 1 for p, _ in choices)
        for size in range(len(factors) + 1):
            for subset in combinations(factors, size):
                linear[subset] += scale * prod(-p for p, _ in subset)
    square = defaultdict(Fraction)
    for left, a in linear.items():
        for right, b in linear.items():
            combined = frozenset(left + right)
            if len(dict(combined)) == len(combined):
                square[combined] += a * b

    # Direct squared sums on every residue avoiding the tested roots.
    values = {}
    for u in range(prod(primes)):
        if any((2 * u + tested) % p == 0 for p in primes):
            continue
        total = 0
        for weight, choices in terms:
            total += weight * prod(
                Fraction(1 - p * ((2 * u + b) % p == 0), p - 1) for p, b in choices
            )
        values[u] = total**2

    def legendre(p, u):
        return 1 if pow(2 * u + tested, (p - 1) // 2, p) == 1 else -1

    mean = sum(values.values()) / len(values)
    for size in range(len(primes) + 1):
        for support in combinations(primes, size):
            direct = sum(
                value * prod(legendre(p, u) for p in support)
                for u, value in values.items()
            ) / len(values)
            grouped = 0
            for classes, coefficient in square.items():
                fixed = dict(classes)
                if all(p in fixed for p in support):
                    character = prod(legendre(p, roots[p, fixed[p]]) for p in support)
                    grouped += coefficient * character / prod(p - 1 for p in fixed)
            check.check(
                f'primitive quadratic character of conductor {prod(support)}',
                grouped == direct and abs(grouped) <= mean,
            )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    groups(check, args.quick)
    character_coefficients(check, (5, 7) if args.quick else (5, 7, 11))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
