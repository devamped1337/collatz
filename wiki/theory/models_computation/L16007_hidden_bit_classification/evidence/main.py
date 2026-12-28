"""Check the finite hidden-bit certificates with integer and rational arithmetic.

uv run --no-sync python wiki/theory/models_computation/L16007_hidden_bit_classification/evidence/main.py
Run from the repository root with tools and the standard library. No input files.
Allow tens of seconds for full orbit coverage. Quick mode omits the coverage
search at digits 7, 8, 10, 11 and 12. Neither mode tests infinite trajectories.
"""

from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import gcd, isqrt, lcm, prod

from tools import Checker, evidence_parser


def need(condition, reason):
    if not condition:
        raise ValueError(reason)


def shortcut_step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def syracuse_step(x, a=3, c=1):
    """Take the full odd-to-odd step, also on odd-denominator fractions."""
    n = a * x.numerator + c * x.denominator
    g = (n & -n).bit_length() - 1
    need(n > 0 and g > 0 and x.numerator % 2 and x.denominator % 2, 'odd step')
    y = F(n >> g, x.denominator)
    need(y.denominator == x.denominator, 'fixed denominator')
    return (y.numerator if y.denominator == 1 else y), g


# Distinct prime divisors of n-1. The verifier checks every division and order.
BIG = {
    4555386192335572300559213161: (2, 3, 5, 29, 73, 722849, 2482199, 3331330043),
    3331330043: (2, 1665665021),
    1665665021: (2, 5, 19, 479, 9151),
    2603061983: (2, 29, 44880379),
    10749976990892077: (2, 3, 7, 30119, 4249009481),
    4249009481: (2, 5, 106225237),
    119419368919: (2, 3, 43, 73, 89, 191, 373),
    525177884770506529: (2, 3, 11, 229, 9047279, 240043),
    300688231603755932434274811358471331371166108225793851196607: (
        2,
        3,
        617,
        56911,
        158577399015236804804966383370567746769723474263147,
    ),
    158577399015236804804966383370567746769723474263147: (
        2,
        3,
        11,
        353,
        47977,
        141869670899743822906334981002909834907501,
    ),
    141869670899743822906334981002909834907501: (
        2,
        5,
        439,
        601883,
        214769672748389592388196623799,
    ),
    214769672748389592388196623799: (2, 29, 71, 52604124673, 991440863007857),
    52604124673: (2, 3, 11, 383, 739),
    991440863007857: (2, 17, 1217477, 2993899),
    3817447343: (2, 17, 67, 1675789),
}


def trial(n):
    for i in range(2, isqrt(n) + 1):
        if not n % i:
            yield i
            while not n % i:
                n //= i
        if i * i > n:
            break
    if n > 1:
        yield n


@cache
def orders(n):
    need(n > 2 and n % 2, 'odd prime')
    if n in BIG:
        factors = BIG[n]
        z = n - 1
        for f in factors:
            if f != 2:
                orders(f)
            need(z % f == 0, 'factor list')
            while z % f == 0:
                z //= f
        need(z == 1, 'factorization')
    else:
        need(n < 10**9 and tuple(trial(n)) == (n,), 'trial primality')
        factors = tuple(trial(n - 1))
    for a in range(2, 400):
        if pow(a, n - 1, n) == 1 and all(pow(a, (n - 1) // f, n) != 1 for f in factors):
            break
    else:
        raise RuntimeError('prime certificate')
    d = n - 1
    for f in factors:
        while d % f == 0 and pow(2, d // f, n) == 1:
            d //= f
    return a, d


def signatures(primes):
    """A complete orbit label for simultaneous doubling on the unit factors."""
    ns = [orders(x)[1] for x in primes]
    target = prod(x - 1 for x in primes) // lcm(*ns)
    if not primes:
        return target, lambda z: ()
    periods = [gcd(ns[0], n) for n in ns]
    periods[0] = lcm(*periods[1:])
    for j, n in enumerate(ns):
        for m in ns[:j]:
            need(ns[0] % gcd(m, n) == 0, 'CRT relation')

    def local(x, n, d):
        exponent = n // d
        a = orders(x)[0]
        table = {}
        for i in range((x - 1) // n):
            z = pow(a, exponent * i, x)
            step = pow(2, exponent, x)
            for j in range(d):
                table[z] = (i, j)
                z = z * step % x
        need(len(table) * exponent == x - 1, 'local orbit partition')
        if x < 500000:
            indexed = [None] + [table[pow(t, exponent, x)] for t in range(1, x)]
            return lambda z: indexed[z % x]
        return lambda z: table[pow(z % x, exponent, x)]

    ops = [local(x, n, d) for x, n, d in zip(primes, ns, periods)]

    def key(z):
        first, phase = ops[0](z)
        row = [first]
        for op, d in zip(ops[1:], periods[1:]):
            a, b = op(z)
            row.append(a * d + (b - phase) % d)
        return tuple(row)

    return target, key


# Each record gives k, odd count p, even count q, normalized numerator,
# dyadic refinement, prime factors of D and optional additional zero factors.
A4 = 36559146417367582805245498184
P11 = 300688231603755932434274811358471331371166108225793851196607
ROWS = (
    (3, 6, 3, 896, 0, (7, 31), (31,)),
    (
        4,
        58,
        29,
        A4,
        0,
        (4555386192335572300559213161,),
        (4555386192335572300559213161,),
    ),
    (5, 9, 5, 52816, 2, (3299,), ()),
    (5, 18, 10, 2142556614, 2, (3299, 36067), ()),
    (6, 7, 4, 4502, 0, (139,), (139,)),
    (7, 33, 19, 71485114288323882, 6, (47, 8627, 2603061983), (47, 8627)),
    (
        8,
        57,
        33,
        43174925102641814982792027850,
        0,
        (193, 349, 458651, 10749976990892077),
        (193, 349),
    ),
    (9, 12, 7, 1835696, 0, (23, 311), (23, 311)),
    (9, 24, 14, 1963502384512, 0, (23, 311, 131, 8059), ()),
    (10, 36, 21, 3145438306594147262, 0, (7, 23, 311, 119419368919), (7, 311)),
    (
        11,
        166,
        97,
        1178360620024524484827885892909727282993697787954661204592290731413829365683804792,
        2,
        (7, 525177884770506529, P11),
        (),
    ),
    (
        12,
        65,
        38,
        343054635256272411952301264958890,
        0,
        (5, 409, 15217, 276191, 4871903, 3817447343),
        (409,),
    ),
)


def word_sum(p, even):
    return sum((3 ** (p - j + i)) << j for i, j in enumerate(even))


def pieces(p, q, g):
    # The sum is over even dates. Output equals the odd constant modulo D.
    if p <= 12:
        for even in combinations(range(p + q), q):
            yield word_sum(p, even)
        return
    if p == 58:
        for tail in ((5, 5, 5), (5, 5, 7), (5, 5, 10), (7, 5, 10), (7, 10, 7)):
            yield sum(9 ** (28 - i) * 8**i * c for i, c in enumerate((5,) * 26 + tail))
        return
    if p in (18, 24, 33):
        width, e = {18: (14, 5), 24: (19, 7), 33: (21, 6)}[p]
        need(2 * e <= q and 2 * (width - e) <= p, 'even placements')
        block = [word_sum(p, row) for row in combinations(range(width), e)]
        divisor = 3 ** (width - e)
        need(all(not z % divisor for z in block), 'block shift')
        right = ((z // divisor) << width for z in block)
        fixed = word_sum(p - 2 * (width - e), range(q - 2 * e)) << (2 * width)
        left = [x + fixed for x in block]
    else:
        # Independent swaps of OE and EO, with a fixed suffix.
        size = min(30, q, p)
        base = word_sum(p, list(range(1, 2 * size, 2)) + list(range(p + size, p + q)))

        def sums(init, indices):
            values = [init]
            for i in indices:
                step = (3 ** (p - i - 1)) << (2 * i)
                values += [z + step for z in values]
            return values

        left = sums(base, range(size // 2))
        right = sums(0, range(size // 2, size))
    bins = {}
    for x in left:
        bins.setdefault(x % g, []).append(x)
    for y in right:
        for x in bins.get(-y % g, ()):
            yield x + y


def coverage(k, p, q, a, factors, optional, quick):
    counts = []
    d = prod(factors)
    fixed = gcd(d, a)
    if (k, p) == (5, 18):
        fixed = 3299
    if (k, p) == (9, 24):
        fixed = 7153
    need(gcd(a * fixed, d) == fixed, 'gcd at the required modulus')
    for i in range(1 << len(optional)):
        g = fixed * prod(z for j, z in enumerate(optional) if i >> j & 1)
        if (k, p, g) == (9, 12, 7153):
            continue
        units = [x for x in factors if g % x]
        target, key = signatures(units)
        if quick and k in (7, 8, 10, 11, 12):
            continue
        hits = set()
        for c in pieces(p, q, g):
            if gcd(c, d) == g:
                hits.add(key(c))
                if len(hits) == target:
                    break
        need(len(hits) == target, f'coverage {k} {p} {g} {len(hits)} of {target}')
        counts.append((g, len(hits)))
    return counts


def upper(k, p, q, t):
    b = 1 << t
    n = (1 << (k - 1)) * b

    def index(z):
        return ((z - n) // (2 * b)) * b + z % b

    edges = []
    for z in range(n, 2 * n):
        if z & b:
            continue
        row = set()
        for x in (z, z + b):
            for wrap in (0, 1):
                w = 2 << wrap
                for y in range(3 * x // w, (3 * x + 2) // w + 1):
                    if n <= y < 2 * n:
                        row.add((index(y), p * wrap - q))
        need(row and index(z) == len(edges), 'mantissa graph')
        edges.append(sorted(row))
    h = [0] * len(edges)
    for it in range(len(h) + 1):
        new = [min(h[i], min(h[y] + c for y, c in row)) for i, row in enumerate(edges)]
        if new == h:
            break
        h = new
    need(all(h[x] <= h[y] + c for x, row in enumerate(edges) for y, c in row), 'dual')
    return len(h), it


def normalized(k, p, q, a):
    d = 3**p - (1 << (p + q))
    n = 1 << (k - 1)
    z = a
    wraps = switches = 0
    trace = []
    for _ in range(p):
        need(n * d < z < 2 * n * d and z % d and not z % 2, 'strict departure')
        w = int(3 * z >= 4 * n * d)
        wraps += w
        y, rem = divmod(3 * z, 2 << w)
        need(rem == 0 and y % d and n * d < y < 2 * n * d, 'strict arrival')
        delta = 0 if y % 2 == 0 else 1 - 2 * ((y // d) % 2)
        switches += abs(delta)
        z = y + delta * d
        trace.append((w, delta))
    need(z == a and wraps == q and switches, 'normalized closing')
    return trace, switches


# Number of changing rounds by digit. The two second certificates
# multiply both costs by two and keep the same stabilization time.
ROUNDS = (1, 1, 8, 6, 32, 18, 11, 11, 165, 64)
SWITCHES = (2, 30, 4, 8, 6, 22, 46, 8, 11, 28, 103, 50)
# Expected (gcd, number of orbits) pairs in subset order.
ORBITS = (
    [(7, 6), (217, 1)],
    [(1, 4), (4555386192335572300559213161, 1)],
    [(1, 1)],
    [(3299, 3)],
    [(1, 1), (139, 1)],
    [(1, 4), (47, 2), (8627, 4), (405469, 2)],
    [(1, 20160), (193, 840), (349, 1680), (67357, 70)],
    [(1, 4), (23, 2), (311, 2)],
    [(7153, 6)],
    [(23, 24), (161, 4), (7153, 12), (50071, 2)],
    [(7, 2376)],
    [(5, 65280), (2045, 160)],
)


def left(checker, quick):
    valid = True
    for p in range(5, 85):
        d = 3**p - (2 << p)
        a = 2 * d + (1 << p)
        trace, switches = normalized(2, p, 1, a)
        need(trace == [(0, -1)] * (p - 1) + [(1, 0)], 'second digit orbit')
        for u in range(p + 1):
            valid &= (a * 3**u - word_sum(p, (p - u,)) * 2**u) % d == 0
    checker.check(
        'Second digit, 5 through 84 odd steps, all powers through the odd count',
        valid,
    )
    for i, (k, p, q, a, t, factors, optional) in enumerate(ROWS):
        d = 3**p - 2 ** (p + q)
        need(d > 0 and prod(factors) == d and len(set(factors)) == len(factors), 'D')
        for prime in factors:
            orders(prime)
        trace, switches = normalized(k, p, q, a)
        need(spectrum(p, p + q, switches) > 1, 'positive lift')
        size, count = upper(k, p, q, t)
        checker.check(
            f'Digit {k}, length {p + q}, dual inequalities and homogeneous return',
            (size, count, switches) == (1 << (k + t - 2), ROUNDS[k - 3], SWITCHES[i]),
        )
        counts = coverage(k, p, q, a, factors, optional, quick)
        if not quick or k not in (7, 8, 10, 11, 12):
            checker.check(
                f'Digit {k}, length {p + q}, complete doubling orbits {counts}',
                counts == ORBITS[i],
            )
        else:
            print(f'Quick mode skips the word search at digit {k}')


def right_block(h, row):
    start = h
    v = 1
    p = 0
    for a in row:
        need(v == a % 16, 'block low digit')
        x = 32 * h + a
        y = shortcut_step(x)
        p += x % 2
        h, u = divmod(y, 32)
        v = u % 16
    need(v == 1, 'block end')
    return h, (h << len(row)) - 3**p * start


DOWN = (1, 2)
UP6 = (1, 18, 9, 14, 7, 11)
UP7 = (1, 18, 9, 30, 15, 7, 11)


def opposite(z, b, r):
    m = r << b
    return z + m if (z // m) % 2 == 0 else z - m


def fixed_right(checker):
    for b in range(7):
        for r in (1, 3, 25):
            m = r << b
            for x in range(4 * m, 6 * m):
                y = opposite(x, b, r)
                v, w = x, y
                for _ in range(b):
                    need((v - w) % 2 == 0, 'prediction prefix')
                    v, w = shortcut_step(v), shortcut_step(w)
                need((v - w) % 2 == 1, 'prediction bit')
    bad = []
    for h in range(128):
        need(right_block(h, DOWN)[1] <= 0, 'down')
        if right_block(h, UP6)[1] > 0:
            bad.append(h)
        need(min(right_block(h, w)[1] for w in (UP6, UP7)) <= 0, 'up')
        for bit in range(2):
            y = shortcut_step(2 * h + bit) // 2
            need(2 * (y + 1) >= (1 + 2 * bit) * (h + 1), 'last bit')
    checker.check(
        'Right bits 0 through 6 and all 128 block residues', bad == [11, 32, 75, 96]
    )
    for threshold, expected in (
        (128, (12, 19)),
        (2048, (183, 290)),
        (65536, (1954, 3097)),
    ):
        h = threshold
        seen = {}
        p = s = 0
        while h not in seen:
            need(threshold // 2 <= h <= 2 * threshold, 'trap')
            seen[h] = p, s
            row = DOWN if h >= threshold else UP6 if h % 64 not in (11, 32) else UP7
            h, e = right_block(h, row)
            need(e <= 0, 'one-sided rounding')
            p += sum(a % 2 for a in row)
            s += len(row)
        p0, s0 = seen[h]
        need(3 ** (p - p0) > 1 << (s - s0), 'positive right return')
        checker.check(
            f'Positive return from the block rule at H={threshold}',
            (p - p0, s - s0) == expected,
        )


def forecast_test(b, h, r):
    a = r << h
    m = r << b
    need(1000 * (b + 1) * m <= a, 'band hypothesis')
    x = 2 * a
    mask = 0
    for j in range(b):
        if 4 * x < 9 * a:
            mask |= 1 << j
            x = (3 * x + 1) // 2
        else:
            x = (x + 1) // 2
    z = 2 * a
    for i in range(b):
        y = z
        for _ in range(i):
            y = shortcut_step(y)
        if (y ^ (mask >> i)) & 1:
            z += 1 << i
    visited = {}
    p = 0
    while True:
        need(a <= z < 4 * a, 'two shells')
        u = min(z, opposite(z, b, r))
        if u in visited:
            i, p0 = visited[u]
            return p - p0, len(visited) - i
        visited[u] = len(visited), p
        trial_z = z
        for _ in range(b):
            trial_z = shortcut_step(trial_z)
        if (trial_z % 2) != int(4 * trial_z < 9 * a):
            z = opposite(z, b, r)
        p += z % 2
        z = shortcut_step(z)


def morse(edges, expected):
    # Barycentric subdivision of every edge, including loops.
    nodes = {}
    for i, (v, w) in enumerate(edges):
        for j, x in enumerate((v, w)):
            old, new = (0, x), (1, i)
            nodes.setdefault(old, []).append((new, (i, j)))
            nodes.setdefault(new, []).append((old, (i, j)))
    depth = {}
    pairs = {}
    roots = 0
    for root in nodes:
        if root in depth:
            continue
        roots += 1
        depth[root] = 0
        queue = [root]
        for x in queue:
            for y, edge in nodes[x]:
                if y not in depth:
                    depth[y] = depth[x] + 1
                    pairs[y] = edge
                    queue.append(y)
    need(len(set(pairs.values())) == len(pairs), 'partial matching')
    for y, e in pairs.items():
        lower = [depth[x] for x, f in nodes[y] if e == f]
        need(lower == [depth[y] - 1], 'V-path descent')
    need((roots, 2 * len(edges) - len(pairs)) == expected, 'critical cells')


def phase(edges, label, expected):
    # Exact root-of-unity exponents. Label each departure and arrival by
    # an injective integer code on its common state, or by its physical ID.
    misses = 0
    for i, (_, y) in enumerate(edges):
        z = edges[(i + 1) % len(edges)][0]
        a, b = label(y), label(z)
        need(isinstance(a, int) and isinstance(b, int), 'phase labels')
        m = 2 + abs(a) + abs(b)
        need(((a - b) % m == 0) == (a == b), 'locked phase')
        misses += a != b
    need(misses == expected, 'phase defect')


def spectrum(p, s, switches, multiplier=3):
    # Two slices of the binomial amoeba. Raising to s clears the slope root.
    gain = F(multiplier**p, 1 << s)
    for w in (F(1), F(1, 2)):
        z_power = gain * w**switches
        need(
            (z_power < 1) == (multiplier**p < (1 << s) * (w.denominator**switches)),
            'spectral side',
        )
    # Count the phases solving the binomial at one turn/modulus for w.
    for modulus in (3, 17):
        n = gcd(s, modulus)
        roots = sum((switches - s * i) % modulus == 0 for i in range(modulus))
        need(roots == (n if switches % n == 0 else 0), 'binomial phase count')
    if switches:
        need(gain * F(1, 2 ** (2 * s * switches)) < 1, 'penalty')
    return gain


def control_lap(tag, start, a, c, gaps):
    x = start
    edges = []
    alt = []
    for g in gaps:
        y, h = syracuse_step(x, a, c)
        need(h == g and x > 0 and (1 << g) * y == a * x + c, 'control step')
        alt.append(int((1 << g) * y != 3 * x + 1 or x.denominator != 1))
        edges.append((x, y))
        x = y
    need(x == start and len(set(t for t, _ in edges)) == len(edges), 'primitive')
    need(all(z == int(tag != 'native') for z in alt), 'domain and map')
    morse(edges, (1, 1))
    phase(edges, lambda z: z.numerator, 0)
    s = sum(gaps)
    gain = spectrum(len(edges), s, 0, a)
    need((gain > 1) == (c < 0), 'signed affine cycle')
    return gain


def controls(checker):
    # The nominal slope alone does not test the integer domain or arrow law.
    for start, a, c, gaps, expected in (
        (1, 3, 1, [2], F(3, 4)),
        (1, 3, -1, [1], F(3, 2)),
        (5, 3, -1, [1, 2], F(9, 8)),
        (17, 3, -1, [1, 1, 1, 2, 1, 1, 4], F(2187, 2048)),
        (19, 3, 5, [1, 1, 3], F(27, 32)),
        (5, 3, 7, [1, 3], F(9, 16)),
        (7, 3, 7, [2], F(3, 4)),
        (F(1, 17), 3, 1, [2, 5], F(9, 128)),
        (F(19, 5), 3, 1, [1, 1, 3], F(27, 32)),
        (1, 5, 1, [1, 4], F(25, 32)),
        (13, 5, 1, [1, 1, 5], F(125, 128)),
        (17, 5, 1, [1, 3, 3], F(125, 128)),
    ):
        tag = 'native' if (a, c, start) == (3, 1, 1) else 'control'
        gain = control_lap(tag, start, a, c, gaps)
        checker.check(
            f'Locked {tag} lap, {a}x{c:+d} from {start}, slope {expected}',
            gain == expected,
        )
    need(syracuse_step(1, 3, 7)[0] == 5, 'entry into 5 cycle')
    x = 7
    chain = []
    for _ in range(512):
        y, g = syracuse_step(x, 5, 1)
        need((y << g) == 5 * x + 1 and (y << g) != 3 * x + 1, 'five law')
        chain.append((x, y))
        x = y
    morse(chain, (1, 0))
    need(x.bit_length() == 161, 'finite endpoint')
    checker.check(
        '512 odd steps from 7 for 5x+1, finite path only',
        x == 2436098365094693394535933435999406916999704630683,
    )
    core = []
    anchor = 445
    need(syracuse_step(anchor) == (167, 3), '445')
    for i, y in enumerate((83, 41)):
        edges = [(anchor, y)]
        s = 4 + i
        need((y << s) - 3 * anchor == (-7, -23)[i], 'alternate law')
        while y != anchor:
            z, g = syracuse_step(y)
            s += g
            edges.append((y, z))
            y = z
            need(len(edges) <= 17, '445 route')
        need(len(edges) == 17 and s - len(edges) == 10, '445 duration')
        need(spectrum(len(edges), s, 0) < 1, '445 slope')
        phase(edges, int, 0)
        morse(edges, (1, 1))
        core.extend(edge for edge in edges if edge not in core)
    morse(core, (1, 2))
    need(len(core) == 20, '445 union')
    need(not any(y == 167 for _, y in core), 'native exit disjoint')
    morse(core + [(445, 167)], (1, 2))
    morse([(x, y) for x, y in core if x != anchor] + [(445, 167)], (1, 0))
    checker.check(
        'Two edited laps at 445 and a tree after repair',
        len({x for x, y in core}) == 19,
    )
    m = 10**12 + 3
    route = []
    x = m
    while x != 1:
        y = shortcut_step(x)
        route.append((x, y))
        x = y
        need(len(route) <= 162, 'trap length')
    need(len(route) == 162 and sum(x % 2 for x, _ in route) == 77, 'trap counts')
    morse(route, (1, 0))
    morse([(m, m)], (1, 1))
    phase([(m, m)], int, 0)
    need(2 * m != 3 * m + 1 and spectrum(1, 1, 0) > 1, 'trap offset')
    checker.check(
        'Single edit creates a loop at the initial site only',
        sum(x == m for x, _ in route) == 1,
    )
    counts = []
    for q in (-1, 3, 9, 6, 12, 24, 72, 2**10 * 27, 2**20 * 81):
        h = 2 * (abs(q) & -abs(q))
        x = 9 * h - 1
        route = []
        edits = 0
        for _ in range(128):
            y = shortcut_step(x)
            options = [z for z in (y, y + q) if (z + 1) % h == 0]
            need(len(options) == 1, 'ready')
            z = options[0]
            need(z % 2 and z % 3 and 3 * z >= 4 * x and (z - y) % q == 0, 'ready chain')
            if z != y:
                need(2 * z != 3 * x + 1, 'ray law')
                edits += 1
            route.append((x, z))
            x = z
        morse(route, (1, 0))
        need(edits, 'ray edits')
        counts.append(edits)
    checker.check(
        'Nine edited rays through 128 steps',
        counts == [63, 66, 66, 66, 66, 66, 66, 67, 66],
    )


def closing_equation(edges, r, k):
    """Read a record from an actual projected circuit at a minimum shell."""

    def height(x):
        return (x // r).bit_length() - k

    start = min(range(len(edges)), key=lambda i: height(edges[i][0]))
    path = edges[start:] + edges[:start]
    x0 = path[0][0]
    base = height(x0)
    need(base >= 0, 'minimum shell')
    m = r << base
    constant = coefficient = odds = 0
    for i, (x, y) in enumerate(path):
        z = path[(i + 1) % len(path)][0]
        bit = x % 2
        odds += bit
        level = height(y) - base
        need(height(z) == height(y) and level >= 0, 'arrival shell')
        need(height(y) - height(x) in ((0, 1) if bit else (-1,)), 'height increment')
        box, rem = divmod(y, m << level)
        delta = 0 if y == z else (-1) ** box
        need(z == (box + delta) * (m << level) + rem, 'switch box')
        constant = 3**bit * constant + (bit << i)
        coefficient = 3**bit * coefficient - (delta << (level + i + 1))
    d = 3**odds - (1 << len(edges))
    return d * x0 == m * coefficient - constant


def geometry(checker):
    route = []
    x = 927
    for _ in range(11):
        y = shortcut_step(x)
        route.append((x, y))
        x = y
    need(x == 991 and sum(x % 2 for x, _ in route) == 7, '11 steps')

    def cell(x):
        return x & ~(1 << (x.bit_length() - 4))

    morse(route, (1, 0))
    morse([(cell(x), cell(y)) for x, y in route], (1, 1))
    phase(route, int, 1)
    phase(route, cell, 0)
    checker.check('11-step closing equation', closing_equation(route, 1, 4))
    need(3**7 - 2**11 == 139 and spectrum(7, 11, 1) > 1, 'positive')
    for sep in range(1, 129):
        x = 2 * sep - 1
        need(shortcut_step(x) == x + sep, 'arbitrary gap')
        morse([(x, x + sep)], (1, 0))
        morse([(x, x)], (1, 1))
    checker.check('The 11-step path closes at one hidden digit', cell(927) == cell(991))
    need(orders(139)[1] == 138, 'order for one switch')
    for odd, expected in ((range(7), 2059), ((0, 1, 2, 3, 5, 6, 7), 2363)):
        constant = sum((3 ** (6 - i)) << j for i, j in enumerate(odd))
        checker.check(f'Eleven-step affine constant {expected}', constant == expected)
    # A closed 87-step witness with a deliberately chosen odd r.
    p, q = 58, 29
    d = 3**p - 2 ** (p + q)
    trace, _ = normalized(4, p, q, A4)
    even = list(range(2, 87, 3))
    # All OOE gives zero modulo D. Use OEO in the last triple instead.
    even[-1] -= 1
    c = d + word_sum(p, even)
    j = 180
    r = (c * pow(A4 << j, -1, d)) % d
    if not r % 2:
        r += d
    m = r << j
    x, rem = divmod(m * A4 - c, d)
    need(not rem and x > 0, '87 integrality')
    edges = []
    i = 0
    for pos in range(p + q):
        need(x % 2 == int(pos not in even), '87 parity')
        y = shortcut_step(x)
        edges.append((x, y))
        if x % 2:
            w, delta = trace[i]
            m <<= w
            i += 1
        else:
            m >>= 1
            delta = 0
        need(
            8 * m <= y < 16 * m
            and (
                not delta or opposite(y, (m // r).bit_length() - 1, r) == y + delta * m
            ),
            '87 switch',
        )
        x = y + delta * m

    def project(x):
        return min(x, opposite(x, (x // r).bit_length() - 4, r))

    need(x == edges[0][0] and m == r << j and i == p, '87 return')
    phase(edges, int, 30)
    phase(edges, project, 0)
    checker.check('87-step closing equation', closing_equation(edges, r, 4))
    cells = [(project(x), project(y)) for x, y in edges]
    morse(cells, (1, 1))
    morse(edges, (30, 0))
    checker.check(
        '87 distinct cells split into 30 paths',
        r == 4015773656707937979295590391 and len({x for x, y in cells}) == 87,
    )


def simultaneous(checker):
    # One common odd modulus with a one-switch return at every listed digit.
    rows = (
        (2, 6, 9),
        (3, 9, 14),
        (4, 7, 11),
        (5, 89, 141),
        (6, 24, 38),
        (7, 624, 989),
        (8, 465, 737),
        (9, 53, 84),
        (10, 1024, 1623),
        (11, 25576, 40537),
        (12, 21586, 34213),
        (13, 18261, 28943),
        (14, 16931, 26835),
        (15, 665, 1054),
    )
    r, period = 1, 2
    for k, p, s in rows:
        d = 3**p - (1 << s)
        c = 3**p - (1 << p)
        need(d > 1 and gcd(d, period) == 1, 'disjoint congruences')
        lower = ((1 << s) - 1) // d
        need(lower.bit_length() == k and not lower % 2, 'left position')
        residue = (c - (r << s)) * pow(period << s, -1, d) % d
        r += period * residue
        period *= d
    r += period
    need(r % 2 == 1, 'odd common modulus')
    for k, p, s in rows:
        a = 3**p
        d = a - (1 << s)
        c = a - (1 << p)
        x, rem = divmod((r << s) - c, d)
        need(not rem and x > 0 and a * x + c == (x + r) << s, 'one switch')
        need((x // r).bit_length() == k and not (x // r) % 2, 'common digit')
    checker.check(
        'One odd modulus for all digits 2 through 15',
        r.bit_length() == 135117 and r % 1000000007 == 251694748,
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    controls(checker)
    geometry(checker)
    left(checker, args.quick)
    simultaneous(checker)
    fixed_right(checker)
    for b, h, r, expected in (
        (0, 12, 3, (53, 84)),
        (3, 16, 1, (200, 317)),
        (15, 30, 1, (665, 1054)),
    ):
        checker.check(
            f'Forecast return b={b}, h={h}, r={r}', forecast_test(b, h, r) == expected
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
