"""Check prefix selection and simultaneous matching at every strip width.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15403_modular_improvements_at_primes/evidence/main.py
Use repository tools and standard library integer and fraction arithmetic.
The full run takes a few seconds. The quick run uses one modulus and one
interval. Neither run checks limits.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from math import comb, isqrt

from tools import Checker, evidence_parser


def is_prime(x):
    return x >= 2 and all(x % d != 0 for d in range(2, isqrt(x) + 1))


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def scores(x, steps):
    values = [0]
    for _ in range(steps):
        values.append(values[-1] + 2 * (x % 2) - 1)
        x = step(x)
    return values


def improving(x, bits):
    """Test the uncapped formula through the strict deadline for B=2^bits."""
    base = 1 << bits
    coefficient = Fraction(1)
    total = Fraction(0)
    site = x
    for _ in range(8 * bits):
        if site == 1:
            return x * (total + coefficient / base) < 1
        if site % 2:
            total += coefficient / (base + site - 1)
            coefficient *= 2
        else:
            total += 4 * coefficient / (base + 3 * site)
            coefficient /= 2
        if x * total >= 1:
            return False
        site = step(site)
    return False


def retained(x, bits, u):
    """Test the dyadic interval and the ceiling at every shorter prefix."""
    values = scores(x, u)
    prefix = Fraction(0)
    for k in range(1, u):
        prefix += Fraction(2) ** values[k - 1]
        scale = (1 << bits) / prefix
        j = (scale // x).bit_length() - 1
        if j < 0 or not (scale / (2 << j) < x <= scale / (1 << j)):
            return False
        if Fraction(2) ** max(values[k:]) > prefix * (4 << j):
            return False
    return True


def reflection(u):
    for k in range(1, u):
        length = u - k
        for a in range(1, 1 << k, 2):
            maxima = []
            for x in range(a, 1 << u, 1 << k):
                values = scores(x, u)
                maxima.append(max(values[k:]) - values[k])
            for h in range(length + 1):
                central = sum(
                    comb(length, j)
                    for j in range(length + 1)
                    if -h <= 2 * j - length <= h + 1
                )
                if sum(m <= h for m in maxima) != central:
                    return False
    return True


def records(x, size, n):
    """Index the starting interval, terminal data and both strips."""
    interval = (x - size - 1) // (2 * isqrt(size))
    path = []
    count = 0
    for i in range(n + 1):
        path.append((i, 2 * count - i, x % 2))
        if i < n:
            count += x % 2
            x = step(x)
    low = min(d for _, d, _ in path)
    high = max(d for _, d, _ in path)
    return [
        (
            interval,
            x,
            count,
            tuple(t for t in path if min(t[1] - low, high - t[1]) <= w),
        )
        for w in range(2 * n + 1)
    ]


def match(size, n, check):
    inputs = range(size + 1, 2 * size + 1)
    primes = [x for x in inputs if is_prime(x)]
    keys = {x: records(x, size, n) for x in inputs}
    # Integer units of mass with common denominator size times the prime count.
    supply = Counter({x: size for x in primes})
    demand = Counter({x: len(primes) for x in inputs})
    left = supply.copy()
    right = demand.copy()
    pairs = []
    for w in range(2 * n, -2, -1):
        destinations = defaultdict(list)
        for y in inputs:
            if right[y]:
                destinations[keys[y][w] if w >= 0 else None].append(y)
        for p in primes:
            pool = destinations[keys[p][w] if w >= 0 else None]
            while left[p] and pool:
                y = pool[-1]
                amount = min(left[p], right[y])
                pairs.append((p, y, amount))
                left[p] -= amount
                right[y] -= amount
                if not right[y]:
                    pool.pop()
    sent = Counter()
    received = Counter()
    for p, y, amount in pairs:
        sent[p] += amount
        received[y] += amount
    check.check(f'both marginals at X={size}', sent == supply and received == demand)
    actual = []
    maximal = []
    for w in range(2 * n + 1):
        actual.append(sum(m for p, y, m in pairs if keys[p][w] == keys[y][w]))
        prime_classes = Counter(keys[x][w] for x in primes)
        all_classes = Counter(keys[x][w] for x in inputs)
        maximal.append(
            sum(
                min(size * count, len(primes) * all_classes[key])
                for key, count in prime_classes.items()
            )
        )
    check.check(f'all widths attain the overlap at X={size}', actual == maximal)
    check.check(f'coarsening increases agreement at X={size}', actual[0] > actual[-1])
    print(
        'X, matched at zero and full width, total',
        size,
        actual[0],
        actual[-1],
        size * len(primes),
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    depth = 7 if args.quick else 12
    check.check(
        f'reflection at all shorter prefixes through {depth}', reflection(depth)
    )
    expected = {10: (8, 7, 1), 12: (34, 16, 21), 14: (100, 43, 87)}
    for bits in (10,) if args.quick else (10, 12, 14):
        starts = [x for x in range(3, 1 << bits, 2) if improving(x, bits)]
        primes = [x for x in starts if is_prime(x)]
        u = 5
        tested = [x for x in starts if x > 1 << u]
        check.check(
            f'ceiling retains every candidate at B=2^{bits}',
            bool(tested) and all(retained(x, bits, u) for x in tested),
        )
        counts = len(starts), len(primes), len(tested)
        check.check(
            f'odd, prime and tested counts at B=2^{bits}',
            counts == expected[bits],
            str(counts),
        )
    for bits in (11,) if args.quick else (11, 12, 13):
        match(1 << bits, bits - 1, check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
