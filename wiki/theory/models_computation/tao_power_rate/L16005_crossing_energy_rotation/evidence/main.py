"""Check the rotation polynomial, crossing sums and finite control graphs.

uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16005_crossing_energy_rotation/evidence/main.py

From the repository root. Uses only tools and standard integer and rational
arithmetic. Allow tens of seconds for all three tables through 2**22 - 1.
Quick mode uses 2**12 - 1 and smaller polynomial, mask and block samples.
Neither run verifies asymptotic estimates or detects native escape.
"""

from fractions import Fraction as Q
from itertools import pairwise
from math import comb, gcd, lcm, prod

from tools import Checker, evidence_parser


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


# Each triple represents (a*x-b) raised to the indicated multiplicity in P.
ROTATION_FACTORS = ((1, 2, 2), (1, 3, 3), (1, 4, 2), (5, 12, 1))


def rotation_bounds(checker):
    def upper(k):
        numerator = prod(
            max(abs(a * k - 100 * b), abs(a * (k + 1) - 100 * b)) ** t
            for a, b, t in ROTATION_FACTORS
        )
        return Q(numerator, (100 * k) ** 4)

    peak, index = max((upper(k), k) for k in range(200, 400))
    require(
        index == 364 and peak == Q(441045, 127848448) < Q(1, 288), 'rotation maximum'
    )

    lo, hi = Q(13, 5), Q(27, 10)
    require(
        hi - lo == Q(1, 10) and hi**4 <= 81 and 3 - hi >= hi * Q(1, 12),
        'lower interval',
    )
    lower = Q(1, 81)
    for (a, b, t), floor in zip(
        ROTATION_FACTORS, (Q(1, 2), Q(1, 4), 1, 1), strict=True
    ):
        left, right = a * lo - b, a * hi - b
        require(
            left * right > 0 and min(abs(left), abs(right)) >= floor,
            'linear factor minimum',
        )
        lower *= floor**t
    require(lower == Q(1, 20736) > Q(1, 2**15), 'rotation minimum bound')
    require(
        prod((a + b) ** t for a, b, t in ROTATION_FACTORS) < 2**18, 'coefficient bound'
    )
    require(Q(4**4, 288) == Q(8, 9) and Q(9, 8) ** 8 > 2, 'scaled integral decay')
    checker.check(
        'Rotation quotient on 200 intervals, unique largest upper bound at 364',
        sum(upper(k) == peak for k in range(200, 400)) == 1 and lower > Q(1, 2**15),
    )


def rotation_integrality(checker, quick):
    def valuation(value, prime):
        require(value > 0, 'valuation input')
        exponent = 0
        while value % prime == 0:
            value //= prime
            exponent += 1
        return exponent

    # A linear choice loses at most e from the weight of a constant term.
    endpoints = (2, 3, 4)
    weights = []
    for y, prime in zip(endpoints, (2, 3, 2), strict=True):
        e = valuation(y, prime)
        weight = sum(t * min(e, valuation(b, prime)) for a, b, t in ROTATION_FACTORS)
        require(prime**e == y and weight >= 4 * e, 'endpoint prime valuation')
        weights.append(weight)

    max_n = 8 if quick else 64
    limits = [1]
    for m in range(1, 4 * max_n + 2):
        limits.append(lcm(limits[-1], m))
        r = (m + 1) // 2
        central = comb(m, r)
        require(limits[r] * central % limits[m] == 0, 'lcm multiple')
        require(central <= 4 ** (m - r) and limits[m] <= 4**m, 'lcm bound')

    # Expand (3-x)P^n in ascending degree and integrate the nonlogarithmic terms.
    coeffs = [3, -1]
    for n in range(1, max_n + 1):
        for a, b, t in ROTATION_FACTORS:
            for _ in range(t):
                updated = [0] * (len(coeffs) + 1)
                for j, c in enumerate(coeffs):
                    updated[j] -= b * c
                    updated[j + 1] += a * c
                coeffs = updated
        require(
            len(coeffs) == 8 * n + 2 and abs(coeffs[4 * n]) < 4 * 2 ** (18 * n),
            'rotation polynomial',
        )
        dn = limits[4 * n + 1]
        values = [Q(0)] * len(endpoints)
        for j, c in enumerate(coeffs):
            power = j - 4 * n
            if power == 0:
                continue
            require(dn % abs(power) == 0, 'integral denominator')
            for i, y in enumerate(endpoints):
                if power < 0:
                    numerator, remainder = divmod(c, y ** (4 * n - j))
                    require(remainder == 0, 'endpoint divisibility')
                else:
                    numerator = c * y**power
                values[i] += Q(numerator, power)
        for left, right in pairwise(values):
            require((dn * (right - left)).denominator == 1, 'D_n R(a,b) integrality')
    checker.check(
        f'Endpoint weights and rational integrals through n={max_n}',
        weights == [5, 4, 8] and len(limits) == 4 * max_n + 2,
    )


def step(x, c=1, a=3):
    return (a * x + c) >> 1 if x & 1 else x >> 1


def lap(x, c):
    path = [x]
    for _ in range(1000):
        x = step(x, c)
        if x == path[0]:
            return path
        require(x not in path, 'wrong cycle representative')
        path.append(x)
    raise RuntimeError('cycle time')


M = 10**12 + 3


def odd_step(x, a=3, c=1):
    y = a * x + c
    g = (y & -y).bit_length() - 1
    return y >> g, g


def controls(checker):
    # Slope, offset, odd start, gap list and lap obstruction.
    laps = [
        (3, -1, 1, (1,), -1),
        (3, -1, 5, (1, 2), -1),
        (3, -1, 17, (1, 1, 1, 2, 1, 1, 4), -139),
        (3, 5, 19, (1, 1, 3), 5),
        (3, 7, 5, (1, 3), 7),
        (3, 17, Q(1, 17), (2, 5), 119),
        (3, 5, Q(19, 5), (1, 1, 3), 5),
        (5, 1, 1, (1, 4), 7),
        (5, 1, 13, (1, 1, 5), 3),
        (5, 1, 17, (1, 3, 3), 3),
    ]
    for a, c, start, gaps, obstruction in laps:
        x = start.numerator
        seen = set()
        v = start
        for gap in gaps:
            require(x not in seen, 'early return')
            seen.add(x)
            x, h = odd_step(x, a, c)
            require(h == gap, 'odd return gap')
            if start.denominator > 1:
                v = (3 * v + 1) * Q(1, 2**gap)
                require(v.numerator == x and v.denominator == c, 'reduced lattice')
        checker.check(
            f'{a}x+({c}) at {start}, primitive gaps {gaps}',
            x == start.numerator and (1 << sum(gaps)) - a ** len(seen) == obstruction,
        )
    x = 7
    for _ in range(200):
        x, h = odd_step(x, 5, 1)
        require(x & 1 and h > 0, 'slope five odd iterate')
    checker.check(
        'Slope five, 200 odd steps only', x == 44220208247203233 and 5 > 2**2 > 3
    )
    checker.check('Native return from 445', odd_step(445) == (167, 3))
    for edit, y, h, diff in ((664, 83, 4, -8), (656, 41, 5, -24)):
        require(edit == y << (h - 1) and (y << h) - 1336 == diff, 'row residual')
        for _ in range(16):
            require(y != 445, 'premature return to 445')
            y, k = odd_step(y)
            h += k
        checker.check(
            f'445 redirected to {edit} alone, 17 odd steps',
            y == 445 and h == 27 and 2**h - 3**17 == 5077565,
        )
    x = M
    trap = {M: M}
    for i in range(162):
        require(x != 1 and (i == 0 or x != M), 'premature visit')
        if i:
            require(trap.get(x, step(x)) == step(x), 'off the trap')
        x = step(x)
    checker.check(
        'Fixed point edit at M replaces a native first hit at 162',
        x == 1 and trap.get(M, step(M)) == M and step(M) != M,
    )
    left, right = lap(1, 17), lap(25, 17)
    checker.check(
        'Disjoint numerator cycles at denominator 17',
        len(left) == 7 and len(right) == 31 and set(left).isdisjoint(right),
    )
    checker.check('Odd return at 1 for offset five', odd_step(1, 3, 5) == (1, 3))
    checker.check(
        'Transient site 1 for offset seven', 1 not in lap(5, 7) and step(1, 7) == 5
    )
    for d, b0, order, u in ((5, 1, 4, 3), (7, 2, 3, 1), (17, 2, 8, 7)):
        residues = {3**w * 2**i % d for w in range(b0) for i in range(order)}
        checker.check(
            f'Unit sheets modulo {d}',
            residues == set(range(1, d))
            and (3**b0 - 2**u) % d == 0
            and order * b0 == d - 1,
        )


def chain(z, q, length):
    x = z
    changed = {}
    u = Q(1)
    error = Q(0)
    energy = Q(0)
    main = Q(0)
    for j in range(length):
        y = t = step(x)
        if q:
            stride = 2 * (q & -q)
            require((x + 1) % stride == 0, 'chain class')
            if (y + 1) % stride:
                y += q
            require((y + 1) % stride == 0, 'class preserved')
        elif not y & 1:
            y -= 1
        require(y & 1 and y % 3 and 3 * y >= 4 * x, 'chain growth')
        if t != y:
            changed[x] = y
        v = u * Q(3 * x, 2 * y)
        require(y * v == z * Q(3, 2) ** (j + 1), 'transport')
        energy += x * (v - u) ** 2
        main += Q(1, 9 * x) * u * u
        error += (Q(x * (2 * y - 3 * x) ** 2, 4 * y * y) - Q(1, 9 * x)) * u * u
        require(energy == main + error, 'critical energy')
        u, x = v, y
    require(energy > 0, 'nonconstant')
    return changed


def classify(c, power):
    # Use 1 for hits, 2 for misses and 0 for unclassified sites.
    end = 3 * (1 << power) + 10
    f = bytearray(end)
    seeds = {-1: (1, 5, 17), 5: (1, 5, 19, 23, 187, 347), 1: (1,)}
    for z in seeds[c]:
        for x in lap(z, c):
            require(f[x] == 0, 'overlap')
            f[x] = 1 if z == 1 else 2
    rays = set()
    if c == 1:
        x = 11
        while x <= end << 100:
            require(x & 1 and x % 3 and x >= 11, 'signed ray unit')
            rays.add(x)
            if x < end:
                f[x] = 2
            y = step(x)
            z = y - (1 - (y & 1))
            require(3 * z >= 4 * x and 2 * z - 3 * x in (-1, 1), 'signed ray step')
            x = z
        cap = x
    else:
        cap = None
    for n in range(3, end, 2):
        if f[n]:
            continue
        x = n
        for _ in range(2000):
            if x < n or (x < end and f[x]):
                break
            if cap:
                require(x < cap, 'uncovered ray')
                if x in rays:
                    break
            x = (3 * x + c) >> 1 if x & 1 else x >> 1
        else:
            raise RuntimeError('no certified suffix')
        if x in rays:
            f[n] = 2
        else:
            x //= x & -x
            require(f[x] != 0, 'uncertified label')
            f[n] = f[x]
    for n in range(2, end, 2):
        f[n] = f[n >> 1]
    require(f.count(0) == 1, 'missing label')
    require(
        all(
            f[x] == f[(3 * x + c) >> 1]
            for x in range(1, 1 << power, 2)
            if x not in rays
        ),
        'base invariant labels',
    )
    return f


def crossings(checker, quick, c, expected):
    name = {1: 'signed11', -1: 'minus', 5: 'plus5'}[c]
    power = 12 if quick else 22
    f = classify(c, power)
    unit = 1 << 64
    lo = count = 0
    totals = [Q(0), Q(0)]
    rows = []
    for j in range(1, power):
        prev = lo
        hits = 0
        for x in range(1 << j, 2 << j, 2):
            s = f[3 * x + c] - f[x]
            if s:
                if c == 5:
                    require(x % 5, 'multiple crossing')
                hits += 1
                lo += unit // x
                if x <= 256:
                    totals[int(s > 0)] += Q(1, x)
        count += hits
        if j in (11, 15, 19, 21):

            def micros(a, b):
                k = (a * 10**6) >> 64
                require((a + b) * 10**6 < (k + 1) * unit, 'ambiguous enclosure')
                return k

            rows.append((j + 1, hits, micros(lo - prev, hits), micros(lo, count)))
    checker.check(
        f'{name} last octave counts and mass floors {rows}',
        rows == (expected[:1] if quick else expected),
    )
    require(any(totals), 'empty cut')
    cost = sum(totals)
    resistance = Q(1, cost)
    require(
        sum(Q(1, x) * resistance**2 for x in range(2, 257, 2) if f[x] != f[3 * x + c])
        == resistance,
        'unit flow',
    )
    checker.check(
        f'{name} through 256, minus {totals[0]}, plus {totals[1]}, resistance {resistance}',
        all(totals)
        and sum(Q(resistance, x) for x in range(2, 257, 2) if f[x] != f[3 * x + c])
        == 1,
    )


def samples(checker, quick):
    crossings(
        checker,
        quick,
        -1,
        [
            (12, 419, 140568, 2271934),
            (16, 6170, 130236, 2817099),
            (20, 93851, 124017, 3323456),
            (22, 367209, 121374, 3567578),
        ],
    )
    crossings(
        checker,
        quick,
        5,
        [
            (12, 229, 77230, 1637285),
            (16, 3370, 71391, 1934560),
            (20, 50925, 67448, 2210289),
            (22, 196645, 65015, 2341257),
        ],
    )
    crossings(
        checker,
        quick,
        1,
        [
            (12, 451, 152824, 2276892),
            (16, 6785, 143734, 2871220),
            (20, 101829, 134785, 3423486),
            (22, 397464, 131524, 3687917),
        ],
    )


def components(limit, a, c, edits, d):
    roots = {}
    for x in range(1, limit + 1):
        if gcd(d, x) == 1:
            roots[x] = x

    def root(x):
        while roots[x] != x:
            roots[x] = roots[roots[x]]
            x = roots[x]
        return x

    for x in roots:
        y = edits.get(x, step(x, c, a))
        if y in roots:
            i, k = root(x), root(y)
            roots[max(i, k)] = min(i, k)
    return {x: root(x) for x in roots}


def network(a, c, edits, d, goal):
    # Star-mesh reduction with independent flow and energy recovery.
    limit = 127
    h = components(limit, a, c, edits, d)
    edges = [
        (h[x], h[a * x + c], Q(1, x))
        for x in h
        if x % 2 == 0 and a * x + c in h and h[x] != h[a * x + c]
    ]
    t = {x: {} for x in h.values()}

    def add(i, k, w):
        t[i][k] = t[i].get(k, 0) + w
        t[k][i] = t[k].get(i, 0) + w

    for i, k, w in edges:
        add(i, k, w)
    require(edges, 'empty test graph')
    u, v = h[1], h[goal]
    reached = {u}
    for _ in t:
        reached |= {i for k in reached for i in t[k]}
    if a == 5:
        require(v == 5 and v not in reached, 'disconnected class of 13')
        v = h[7]
    require(u != v and v in reached, 'terminals')
    recover = []
    for z in sorted(set(t) - {u, v}):
        row = t.pop(z)
        if row:
            total = sum(row.values())
            recover.append((z, row, total))
            for i in row:
                del t[i][z]
                for k in row:
                    if i < k:
                        add(i, k, Q(row[i] * row[k], total))
    C = t[u][v]
    pot = {x: Q(0) for x in h.values()}
    pot[v] = Q(1)
    for z, row, total in reversed(recover):
        pot[z] = Q(sum(pot[i] * w for i, w in row.items()), total)
    R = Q(1, C)
    div = dict.fromkeys(pot, Q(0))
    cost = flow = Q(0)
    for i, k, w in edges:
        delta = pot[i] - pot[k]
        current = delta * w * R
        div[i] += current
        div[k] -= current
        cost += delta * delta * w
        flow += Q(current * current, w)
    require(cost == C and flow == R and C > 0, 'resistance')
    require(all(div[x] == (x == v) - (x == u) for x in div), 'current conservation')
    return u, v, C


def decimate(a, c, edits, d, quick):
    h = components(16000 if quick else 60000, a, c, edits, d)

    def f(x):
        return Q(h[x] % 11, 10)

    def D(x):
        return f(a * x + c) - f(x)

    def B(x):
        return f(2 * x + c) - f(x)

    count = 0
    vertical = cost = Q(0)
    for x in range(200, 208 if quick else 600):
        if x not in h:
            continue
        # Binary decimation applies to all the tested slopes.
        u = f(x)
        level = [x]
        budget = Q(0)
        for depth in range(4):
            require(all(f(2 * t) == f(t) for t in level), 'even descent')
            budget += Q(sum(B(t) ** 2 for t in level), 2 * len(level))
            level = [y for t in level for y in (2 * t, 2 * t + c)]
            lhs = Q(sum((f(t) - u) ** 2 for t in level), len(level))
            require(lhs <= (depth + 1) * budget, 'binary block inequality')
        if a != 3:
            continue
        n = x
        w = 4 * n + 3 * c
        if {4 * n + c, 2 * n + c, 12 * w + c, n, 3 * n + 2 * c} & edits.keys():
            continue
        require(B(2 * n) == D(n), 'first descent')
        require(B(2 * n + c) == D(3 * n + 2 * c) - D(4 * w), 'second descent')
        if n & 1:
            require(D(n) == 0, 'odd guard')
        if (3 * n + 2 * c) & 1:
            require(D(3 * n + 2 * c) == 0, 'odd guard 2')
        vertical += Q(B(2 * n) ** 2, 2 * n) + Q(B(2 * n + c) ** 2, 2 * n + c)
        cost += (
            Q(D(n) ** 2, n)
            + Q(D(3 * n + 2 * c) ** 2, 3 * n + 2 * c)
            + Q(D(4 * w) ** 2, 4 * w)
        )
        count += 1
    require(vertical <= 24 * cost, 'bridge domination')
    if a == 3:
        require(count >= (5 if quick else 300), 'descent count')
    return count


def finite_graphs(checker, quick):
    configs = [
        ('native', 3, 1, {}, 1, 31),
        ('minus', 3, -1, {}, 1, 5),
        ('plus5', 3, 5, {}, 1, 19),
        ('plus7-hit', 3, 7, {1: 1}, 1, 5),
        ('Q5', 3, 5, {}, 5, 19),
        ('Q17', 3, 17, {}, 17, 25),
        ('five', 5, 1, {}, 1, 13),
        ('445a', 3, 1, {445: 664}, 1, 31),
        ('445b', 3, 1, {445: 656}, 1, 31),
        ('trap', 3, 1, {M: M}, 1, 31),
    ]
    for q, z, n in ((0, 11, 35), (3, 11, 29), (6, 11, 30), (12, 23, 30)):
        edits = chain(z, q, 64)
        require(len(edits) == n, 'changes')
        configs.append(('chain ' + str(q), 3, 1, edits, 1, z))
    expected = [
        (27, Q(1, 10)),
        (5, Q(44851, 48240)),
        (3, Q(13, 14)),
        (5, Q(3, 20)),
        (3, Q(13, 14)),
        (9, Q(113, 112)),
        (7, Q(1, 2)),
        (27, Q(1, 10)),
        (27, Q(1, 10)),
        (27, Q(1, 10)),
        (7, Q(47, 48)),
        (7, Q(1783, 1680)),
        (7, Q(1699, 1680)),
        (15, Q(49, 260)),
    ]
    rows = 0
    for (name, a, c, edits, d, goal), (v, capacity) in zip(
        configs, expected, strict=True
    ):
        checker.check(
            f'{name} connected classes 1 and {v}, conductance {capacity}',
            network(a, c, edits, d, goal) == (1, v, capacity),
        )
        rows += decimate(a, c, edits, d, quick)
    checker.check(
        f'Four binary levels and {rows} guarded slope-three rows',
        rows == (101 if quick else 5073),
    )


def bridges(checker):
    for z, ta, tb, expected in (
        (445, 17, 32, Q(519, 65860)),
        (M, 197, 198, Q(583333333335, 166666666667500000000001)),
    ):
        x = (z - 1) // 3
        require(x % 2 == 0 and 3 * x + 1 == z, 'entry')
        for y, t in ((x, ta), (6 * z + 1, tb)):
            for _ in range(t):
                require(y not in (1, z), 'premature hit')
                y = step(y)
            require(y == 1, 'exit')
        checker.check(f'Opposite crossings for {z}', Q(1, x) + Q(1, 2 * z) == expected)
    require(5**5 * 2**3 < 4**5 * 3**3 and 3**3 < 2**5 and 3**40 < 2**64, 'rates')


def masks(checker, quick):
    # Equal-count masks, including their validity on lifted cylinders.
    for r, expected in ((6, 46), (9, 342), (12, 2620)):
        if quick and r == 12:
            break
        ref = None
        for c in (1, -1, 5, 7, 17):
            miss = []
            offsets = set()
            for k in range(1 << r):
                z = (32 << r) + k
                x, y = z, z + c
                w, v = x + (1 << r), y + (1 << r)
                i = j = 0
                for _ in range(r):
                    i += x & 1
                    j += y & 1
                    x, y, w, v = (step(a, c) for a in (x, y, w, v))
                require(w - x == 3**i and v - y == 3**j, 'cylinder')
                val = (x << r) - 3**i * z
                require(val % c == 0, 'word offset')
                offsets.add((i, val // c))
                miss.append(int(i != j or x != y))
            require(
                len(offsets) == 1 << r and sum(miss) >= comb(r, r // 2),
                'word or reflection',
            )
            if ref is None:
                ref = miss
            require(
                all(miss[(k * c) % (1 << r)] == bit for k, bit in enumerate(ref)),
                'offset conjugacy',
            )
        checker.check(
            f'Depth {r} failures of equal-count merger across five offsets',
            sum(ref) == expected,
        )


def period(checker):
    # Exact rectangular box count on a common period. Coefficients
    # describe t, (27 over 16)t and (729 over 512)t.
    ratios = [(1, 1), (27, 16), (729, 512)]
    for x in range(-8, 9):
        for y in range(-8, 9):
            for z in range(-8, 9):
                if x or y or z:
                    require(x * 512 + y * 864 + z * 729, 'short relation')
    # Sample all half-open constancy cells of three depth-three masks.
    horizon = 4096
    pts = {Q(0), Q(horizon)}
    for u, v in ratios:
        pts.update(Q(v * i, u) for i in range(horizon * u // v))
    pts = sorted(pts)
    mask = []
    for x in range(8):
        a, b = x, x + 1
        i = j = 0
        for _ in range(3):
            i += a & 1
            j += b & 1
            a, b = step(a), step(b)
        mask.append(int(i != j or a != b))
    mass = Q(0)
    moment = Q(0)
    for left, right in pairwise(pts):
        bits = [mask[(left * u // v) % 8] for u, v in ratios]
        mass += (right - left) * int(all(bits))
        moment += (right - left) * Q(sum(bits), 3) ** 2
    p = Q(sum(mask), 8)
    checker.check('Joint ordinary mask mass', Q(mass, horizon) == p**3 == Q(343, 512))
    require(p * p <= Q(moment, horizon) == Q(77, 96) <= p, 'second moment')
    # The actual doubled input of the vertical mask, integrated exactly.
    even = [mask[2 * i % 8] for i in range(8)]
    joint = Q(0)
    total2 = Q(0)
    for left, right in pairwise(pts):
        bits = [even[(left * u // v) % 8] for u, v in ratios]
        joint += (right - left) * int(all(bits))
        total2 += (right - left) * Q(sum(bits), 3) ** 2
    checker.check(
        'Vertical mask mass and square mean',
        Q(joint, horizon) == Q(27, 64) and Q(total2, horizon) == Q(5, 8),
    )


def stopped(checker):
    # Exact stopped-walk averaging and dyadic orthogonality on finite arrays.
    src = [[Q((11 * k + z * z) % 19, 19) for z in range(64)] for k in range(7)]

    def rotate(row, n):
        n %= len(row)
        return row[n:] + row[:n]

    def energy(row):
        return Q(sum(x * x for x in row), len(row))

    def avg(row, n):
        return [Q(sum(row[z : z + n]), n) for z in range(0, 64, n) for _ in range(n)]

    total = [Q(0)] * 64
    for state in range(1 << 6):
        odds = 0
        for t in range(1, 7):
            odds += (state >> (t - 1)) & 1
            if 3**odds * 4 <= 2**t:
                break
        part = rotate(src[t], odds)
        total = [x + Q(y, 64) for x, y in zip(total, part, strict=True)]
    dec = energy(avg(total, 64))
    for i in range(6):
        a, b = avg(total, 2**i), avg(total, 2 ** (i + 1))
        dec += energy([x - y for x, y in zip(a, b, strict=True)])
    checker.check(
        'Stopped average over 64 paths and Haar energy',
        dec == energy(total) == Q(3216143, 11829248),
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    controls(checker)
    rotation_bounds(checker)
    rotation_integrality(checker, args.quick)
    finite_graphs(checker, args.quick)
    bridges(checker)
    masks(checker, args.quick)
    period(checker)
    stopped(checker)
    samples(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
