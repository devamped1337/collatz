"""Check the short integer identity and exact finite cancellation examples.

Run at the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15538_forced_cancellation_in_short_extensions/evidence/main.py
Both modes require the repository tools and take a few seconds or less.
All calculations are integral. The quick run shortens the mixed-pair
control. The finite repetitions do not test the factorial limit.
"""

from itertools import product
from math import gcd

from tools import Checker, evidence_parser


def require(condition, detail):
    if not condition:
        raise ArithmeticError(str(detail))


def carry(bits):
    value = 0
    for i, bit in enumerate(bits):
        if bit:
            value = 3 * value + (1 << i)
    return value


def sample(m, a, s, t, length, exponent, x, suffixes, primes=()):
    """Start with m ones and use U=10, V=11100, u=1 and v=19/5."""
    repetitions = exponent - (m + a + s + t) // 3
    prefix = (1,) * m + (1, 0) * a + (1, 1, 1, 0, 0) * repetitions + (1,) * s
    k = len(prefix)
    n = k + length
    require((n, sum(prefix) + t) == (5 * exponent, 3 * exponent), 'lengths')
    delta = (1 << n) - 3 ** (3 * exponent)
    top, bottom = x
    # Iterate the formal real input without a parity condition.
    value = top
    for i, bit in enumerate(prefix):
        if bit:
            value = 3 * value + (bottom << i)
        require(value >= top << (i + 1), (x, i))
    if primes:
        # 0 < 1-2^(-omega) < 1/(6(3x+1)) for epsilon=x/2.
        gap = (top << n) - 3**t * (value + (bottom << k))
        require(0 < 6 * (3 * top + bottom) * gap < (bottom * top) << n, 'phase')

    q = 5 * 3 ** (m + a)
    z = (14 << (m + 2 * a)) + 5 * 3**a * ((2 << m) - 3**m)
    total = strict = hits = cancellations = 0
    factors = []
    for j, tail in enumerate(suffixes):
        require(len(tail) == length and sum(tail) == t, ('weight', j))
        total += 1
        short = (1,) * s + tail
        e = q // 5 * 19 * 3 ** (s + t) + q * carry(short) - (z << len(short))
        bits = prefix + tail
        c = carry(bits)
        require(q * c == (e << (n - len(short))) + delta * z, ('identity', j))
        require(e % 3 and abs(e) // (abs(e) & -abs(e)) > 5, ('odd part', j))
        factor = gcd(c, delta)
        if primes:
            p = primes[j]
            require(gcd(q, p) == 1 and e % p == delta % p == 0, ('prime', j))
            require(factor % p == 0, ('cancellation', j))
            factors.append(factor)

        value = c
        least = True
        for i, bit in enumerate(bits):
            require(value % 2 == bit, ('parity', i, j))
            if i and value <= c:
                least = False
            value = (3 * value + delta) // 2 if bit else value // 2
        require(value == c, ('return', j))
        strict += least
        if least and top * delta < 2 * bottom * c < 2 * top * delta:
            hits += 1
            cancellations += factor > 1
    return (total, strict, hits, cancellations), factors


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    tails = [(0,) * j + (1,) + (0,) * (6 - j) for j in range(7)]
    results, factors = sample(
        13, 18, 4, 1, 7, 1260, (7, 12), tails, (7, 29, 31, 7, 19, 11, 7)
    )
    check.check(
        'all seven suffixes, strict minima and interval', results == (7, 5, 3, 3)
    )
    check.check(
        'cancellation for every suffix',
        factors == [7, 1073, 31, 7, 19, 11, 49],
        str(factors),
    )
    choices = 3 if args.quick else 6
    tails = []
    for order in product((0, 1), repeat=choices):
        pairs = tuple(bit for first in order for bit in (first, 1 - first))
        tails.append((1,) * (45 - choices) + pairs + (0,) * (56 - choices))
    results, _ = sample(0, 12, 45, 45, 101, 120, (1, 2), tails)
    expected = (8, 8, 8, 2) if args.quick else (64, 64, 64, 29)
    check.check(
        'mixed pairs with and without cancellation', results == expected, str(results)
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
