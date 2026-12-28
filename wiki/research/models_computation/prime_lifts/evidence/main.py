"""Check nested translations and the upper sieve in the lift reports.

Run at the repository root with
uv run --no-sync python wiki/research/models_computation/prime_lifts/evidence/main.py
Both modes use exact arithmetic. Quick mode uses two height pairs.
These checks use ordinary offsets without assuming a least miss.
"""

from fractions import Fraction
from itertools import combinations
from math import gcd, lcm, prod

from tools import Checker, evidence_parser


def factors(n):
    """Prime factors with multiplicity."""
    p = 3
    while p * p <= n:
        while n % p == 0:
            yield p
            n //= p
        p += 2
    if n > 1:
        yield n


def sieve(check, m, k, l):
    limit = 41
    primes = [p for p in range(3, limit + 1, 2) if list(factors(p)) == [p]]
    determinant = m * (2 ** (l - k) - 1)
    local = {}
    for p in primes:
        roots = {
            n
            for n in range(p)
            if any((2**t * (2**7 * n + m) + m) % p == 0 for t in (k, l))
        }
        local[p] = Fraction(len(roots), p)
    label = f'{m}, heights {k} and {l}'
    check.check(
        f'root counts at {label}',
        all(local[p] * p == 1 + (determinant % p != 0) for p in primes),
    )

    def h(n):
        return prod((local[p] for p in factors(n)), start=Fraction(1))

    mu = {}
    g = {}
    for a in range(1, limit + 1, 2):
        ps = list(factors(a))
        if len(ps) == len(set(ps)):
            mu[a] = (-1) ** len(ps)
            g[a] = prod((local[p] / (1 - local[p]) for p in ps), start=Fraction(1))
    total = sum(g.values())
    y = {a: mu[a] * g[a] / total for a in g}
    weights = {b: sum(mu[a // b] * y[a] for a in g if a % b == 0) / h(b) for b in g}
    quadratic = sum(
        x * y * h(lcm(b, c)) for b, x in weights.items() for c, y in weights.items()
    )
    check.check(
        f'normalized square at {label}', weights[1] == 1 and total * quadratic == 1
    )


def nesting(check, m):
    heights = (7, 12, 21)
    n = 123
    starts = [(n, 0, 0)]
    parent, length = n, 0
    for k in heights:
        length += k
        starts.extend(
            (2**k * parent + a, length, (2**k * parent + a) % 2**length)
            for a in range(1, m + 2)
        )
        parent = 2**k * parent + m
    b = parent % 2**length
    check.check(
        f'nested class shift for {m}',
        gcd(b, 2**length) == 1
        and all(
            value * 2 ** (length - t) == parent + 2 ** (length - t) * a - b
            for value, t, a in starts
        ),
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    pairs = list(combinations((1, 2, 3, 5, 8), 2))
    for m in (3, 5, 11, 27):
        nesting(check, m)
        for k, l in pairs[:2] if args.quick else pairs:
            sieve(check, m, k, l)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
