"""Check the finite crossing calculations for L16200.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16200_logarithmic_growth_of_crossings/evidence/main.py

Allow a few minutes and about 50 MiB for three successive label tables.
Use --quick to stop at 2^12-1 instead of 2^24-1 and polynomial power 1
instead of 4. The full run compares the mass ratios at 12 and 24.
Both modes check all seven controls, two opposite bridges for each modified
anchor, parity masks through depth 12 and signed grouping through depth 9.
Use integers and fractions with 64-bit downward reciprocal enclosures.
This requires tools, scripts/collatz_controls.py and util/crossing_paths.py.
Neither the limiting crossing estimates nor native separation is tested.
"""

import sys
from fractions import Fraction as Q
from math import comb, gcd, lcm, prod
from pathlib import Path

from tools import Checker, evidence_parser

root = next(
    p
    for p in Path(__file__).resolve().parents
    if p.joinpath('tools', '__init__.py').is_file()
)
sys.path.insert(0, str(root.joinpath('scripts')))
sys.path.insert(0, str(Path(__file__).resolve().parent.joinpath('util')))
import collatz_controls as oracle
from crossing_paths import M, chain, check, exact_cut, step


FACTORS = ((1, 2, 48), (1, 3, 76), (1, 4, 52), (5, 12, 21), (11, 24, 3))
DIVISORS = (
    1,
    2,
    3,
    5,
    6,
    7,
    10,
    12,
    18,
    20,
    21,
    28,
    30,
    35,
    36,
    42,
    60,
    63,
    70,
    84,
    90,
    105,
    126,
    180,
    210,
    252,
    315,
    420,
    630,
    1260,
)
WEIGHTS = (
    6,
    -6,
    -6,
    -6,
    6,
    -6,
    6,
    -6,
    -6,
    -4,
    4,
    6,
    -6,
    2,
    10,
    -6,
    10,
    -4,
    -2,
    2,
    10,
    -6,
    2,
    -12,
    8,
    -5,
    -3,
    -3,
    -2,
    -8,
)


def rotation_bounds():
    coeffs = list(zip(DIVISORS, WEIGHTS, strict=True))
    check(all(1260 % d == 0 for d, _ in coeffs), 'period')
    check(sum(Q(a, d) for d, a in coeffs) == 0, 'factorial balance')
    g = [sum(a * (k // d) for d, a in coeffs) for k in range(1261)]
    check(min(g) == g[-1] == 0 and min(g[1:15]) >= 6, 'majorization')
    powers = [(d, -a * (1260 // d)) for d, a in coeffs]
    lhs = prod(d ** (25 * b) for d, b in powers if b > 0)
    rhs = (1 << 269892) * prod(d ** (-25 * b) for d, b in powers if b < 0)
    check(lhs < rhs and Q(269892, 25) * Q(15, 84 * 1260) == Q(153, 100), 'lcm rate')
    print(
        'factorial certificate | period 1260 | first 14',
        *g[1:15],
        '| lcm rate < 153/100',
    )
    best_num, best_den, index = 0, 1, 0
    for k in range(2000, 4000):
        u = prod(
            max(abs(a * k - 1000 * b), abs(a * (k + 1) - 1000 * b)) ** h
            for a, b, h in FACTORS
        )
        v = (1000 * k) ** 100
        check((u << 210) < v, 'integral upper')
        if u * best_den > v * best_num:
            best_num, best_den, index = u, v, k
    check(index == 3632, 'peak index')
    lower = prod(abs(a * 3632 - 1000 * b) ** h for a, b, h in FACTORS)
    check((lower << 211) > 3632000**100, 'integral lower')
    check(
        prod((14 * a + 5 * b) ** h for a, b, h in FACTORS) < (70**100 << 413),
        'central bound',
    )
    check(
        210 - 153 == 57 and 413 + 153 == 566 and 413 + 211 - 57 == 567,
        'integral powers',
    )
    check(Q(567, 57) < Q(199, 20) < 10, 'rotation exponent')
    print(
        'rotation | 2000 intervals | peak index',
        index,
        '| exponents 210 211 413 | 567/57 < 199/20',
    )


def rotation_integrality(max_n):
    def weight(b, p, e):
        return sum(b % (p**i) == 0 for i in range(1, e + 1))

    weights = [
        sum(h * weight(b, p, e) for a, b, h in FACTORS)
        for p, e in ((2, 1), (3, 1), (2, 2))
    ]
    check(weights == [124, 100, 200], 'valuation')
    coeffs = [3, -1]
    for n in range(1, max_n + 1):
        for a, b, h in FACTORS:
            for _ in range(h):
                row = [0] * (len(coeffs) + 1)
                for j, v in enumerate(coeffs):
                    row[j] -= b * v
                    row[j + 1] += a * v
                coeffs = row
        check(
            len(coeffs) == 200 * n + 2 and 0 < abs(coeffs[100 * n]) <= (6 << (413 * n)),
            'polynomial',
        )
        den = lcm(*range(1, 100 * n + 2))
        for y in (2, 3, 4):
            total = Q(0)
            for j, v in enumerate(coeffs):
                power = j - 100 * n
                if not power:
                    continue
                if power < 0:
                    check(v % y ** (-power) == 0, 'endpoint power')
                total += Q(v, power) * Q(y) ** power
            check((den * total).denominator == 1, 'integral rational part')
    print('rotation | endpoint weights', *weights, '| rational parts at n=1..', max_n)


def lap(x, c):
    path = [x]
    for _ in range(1000):
        x = step(x, c)
        if x == path[0]:
            return path
        check(x not in path, 'wrong cycle representative')
        path.append(x)
    raise RuntimeError('cycle time')


def controls(chk):
    oracle.verify_oracle()
    a = oracle.L526_CONTROLS
    b = oracle.L529_CONTROLS
    five = b['5x+1_cycles_and_escape_candidate']
    specs = a['3x-1_cycles'] + [a['3x+5_cycle'], a['3x+7_cycle_mod6_match']]
    specs += a['Q_gt_1_cycles'] + five['cycles']
    det = []
    for spec in specs:
        v = spec['start']
        p = spec.get('a', 3)
        s = spec.get('c', Q(v).denominator)
        x = Q(v).numerator
        seen = set()
        g = 0
        for h in spec['expected_gaps']:
            check(x not in seen, 'primitive')
            seen.add(x)
            x, k = oracle.syracuse_step(x, p, s)
            if 'c' not in spec:
                v, j = oracle.rational_syracuse_step(v)
                check(v == Q(x, s) and j == k == h, 'rational conjugacy')
            check(k == h, 'gap')
            g += k
        check(x == Q(spec['start']).numerator, 'closure')
        det.append((1 << g) - p ** len(seen))
    chk.check('Ten lap obstructions', det == [-1, -1, -139, 5, 7, 119, 5, 7, 3, 3])
    print('lap obstructions', *det)
    x = five['empirical_escape_start']
    for _ in range(200):
        x, h = oracle.syracuse_step(x, 5, 1)
        check(x & 1 and h, 'slope five probe')
    check(5 > 2**2 > 3, 'drift')
    chk.check('Finite slope-five probe after 200 odd steps', x.bit_length() == 56)
    print('5x+1 finite odd steps 200 | final bit length', x.bit_length())
    r = b['445_positive_gap_scc']
    check(r['anchor'] == 445 and oracle.syracuse_step(445) == (167, 3), 'native 445')
    for y, h, diff in ((83, 4, -8), (41, 5, -24)):
        check(y in r['relaxed_successors'] and (y << h) - 1336 == diff, 'row residual')
        for _ in range(r['loop_odd_steps'] - 1):
            check(y != 445, 'early return')
            y, k = oracle.syracuse_step(y)
            h += k
        check(
            y == 445 and h - 17 == r['loop_delta_E'] and 2**h - 3**17 == 5077565,
            '445 loop',
        )
    check(
        b['one_point_tampered_T_M']['example_M'] == M and oracle.tampered_step(M) == M,
        'trap',
    )
    x = M
    for _ in range(162):
        check(x != 1 and (x == M or oracle.tampered_step(x) == step(x)), 'native path')
        x = step(x)
    check(x == 1, 'arrival')
    short, long = lap(1, 17), lap(25, 17)
    check(
        len(short) == 7
        and len(long) == 31
        and 5 in short
        and set(short).isdisjoint(long),
        'denominator 17',
    )
    check(1 not in lap(5, 7) and step(1, 7) == 5, 'transient')
    for d, b0, l, u in ((5, 1, 4, 3), (7, 2, 3, 1), (17, 2, 8, 7)):
        check(
            {3**w * 2**i % d for w in range(b0) for i in range(l)} == set(range(1, d)),
            'sheets',
        )
        check((3**b0 - 2**u) % d == 0 and l * b0 == d - 1, 'sheet return')
    print('445 two separate loops 5077565 | trap native time 162 | sheets 5 7 17')


def classify(c, power):
    # Assign every label from a proved cycle, a ready chain or a smaller integer.
    seeds = {-1: (1, 5, 17), 5: (1, 5, 19, 23, 187, 347), 1: (1,)}
    laps = {z: lap(z, c) for z in seeds[c]}
    end = max(3 * (1 << power) + 10, max(map(max, laps.values())) + 1)
    f = bytearray(end)
    for z, path in laps.items():
        for x in path:
            check(f[x] == 0, 'overlap')
            f[x] = 1 if z == 1 else 2
    rays = set()
    if c == 1:
        x = 11
        while x <= end << 100:
            check(x & 1 and x % 3 and x >= 11, 'signed ray unit')
            rays.add(x)
            if x < end:
                f[x] = 2
            y = step(x)
            z = y - (1 - (y & 1))
            check(3 * z >= 4 * x and 2 * z - 3 * x in (-1, 1), 'signed ray step')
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
                check(x < cap, 'uncovered ray')
                if x in rays:
                    break
            x = (3 * x + c) >> 1 if x & 1 else x >> 1
        else:
            raise RuntimeError('no certified suffix')
        if x in rays:
            f[n] = 2
        else:
            x //= x & -x
            check(f[x] != 0, 'uncertified label')
            f[n] = f[x]
    for n in range(2, end, 2):
        f[n] = f[n >> 1]
    check(f.count(0) == 1, 'missing label')
    check(
        all(
            f[x] == f[(3 * x + c) >> 1]
            for x in range(1, 1 << power, 2)
            if x not in rays
        ),
        'base invariant labels',
    )
    return f


def crossings(chk, quick, c, expected):
    name = {1: 'signed11', -1: 'minus', 5: 'plus5'}[c]
    power = 12 if quick else 24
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
                    check(x % 5, 'multiple crossing')
                hits += 1
                lo += unit // x
                if x <= 256:
                    totals[int(s > 0)] += Q(1, x)
        count += hits
        if j in (5, 11, 17, 21, 23):

            def micros(a, b):
                k = (a * 10**6) >> 64
                check((a + b) * 10**6 < (k + 1) * unit, 'ambiguous enclosure')
                return k

            rows.append((j + 1, hits, micros(lo - prev, hits), micros(lo, count)))
    chk.check(
        f'{name} counts and two mass floors through 2^{power}-1',
        rows == [row for row in expected if row[0] <= power],
    )
    if not quick:
        _, _, m12, t12 = rows[1]
        _, _, m24, t24 = rows[-1]
        check(2 * (m24 - 1) ** 2 > (m12 + 1) ** 2 and m24 + 1 < m12, 'octave ratio')
        check(t24**2 > 2 * (t12 + 1) ** 2 and t24 + 1 < 2 * t12, 'total ratio')
    check(all(totals), 'orientations')
    cost = sum(totals)
    resistance = Q(1, cost)
    check(
        sum(Q(1, x) * resistance**2 for x in range(2, 257, 2) if f[x] != f[3 * x + c])
        == resistance,
        'unit flow',
    )
    print(name, 'N=256 out in resistance', *totals, resistance)
    for row in rows:
        print(name, 'power count-last micro-last micro-total', *row)


def bridges_and_masks(chk):
    for z, ta, tb in ((445, 17, 32), (M, 197, 198)):
        x = (z - 1) // 3
        check(x % 2 == 0 and 3 * x + 1 == z, 'entry')
        for y, t in ((x, ta), (6 * z + 1, tb)):
            for _ in range(t):
                check(y not in (1, z), 'premature hit')
                y = step(y)
            check(y == 1, 'exit')
        cost = Q(1, x) + Q(1, 2 * z)
        check(
            cost == exact_cut([(1, z, Q(1, x)), (z, 1, Q(1, 2 * z))], 1, z),
            'forced cut',
        )
        print('two forced bridges to and from', z, 'restricted capacity all p', cost)
    check(5**5 * 2**3 < 4**5 * 3**3 and 3**3 < 2**5 and 3**40 < 2**64, 'rates')
    # Equal-count masks, including their validity on lifted cylinders.
    for r in (6, 9, 12):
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
                check(w - x == 3**i and v - y == 3**j, 'cylinder')
                val = (x << r) - 3**i * z
                check(val % c == 0, 'word offset')
                offsets.add((i, val // c))
                miss.append(int(i != j or x != y))
            check(
                len(offsets) == 1 << r and sum(miss) >= comb(r, r // 2),
                'word or reflection',
            )
            if ref is None:
                ref = sum(miss)
            check(ref == sum(miss), 'offset conjugacy')
        chk.check(f'Failures at depth {r}', ref == {6: 46, 9: 342, 12: 2620}[r])
        print('mask depth', r, 'failures', ref, 'of', 1 << r)


def samples(chk, quick):
    crossings(
        chk,
        quick,
        -1,
        [
            (6, 7, 156924, 1371775),
            (12, 419, 140568, 2271934),
            (18, 24087, 127332, 3073355),
            (22, 367209, 121374, 3567578),
            (24, 1438122, 118849, 3806507),
        ],
    )
    crossings(
        chk,
        quick,
        5,
        [
            (6, 4, 110178, 1124067),
            (12, 229, 77230, 1637285),
            (18, 13052, 69244, 2074461),
            (22, 196645, 65015, 2341257),
            (24, 765691, 63327, 2468722),
        ],
    )
    crossings(
        chk,
        quick,
        1,
        [
            (6, 10, 223256, 1276598),
            (12, 451, 152824, 2276892),
            (18, 26307, 139228, 3151346),
            (22, 397464, 131524, 3687917),
            (24, 1555161, 128632, 3946431),
        ],
    )


def grouped_dilations(chk, cutoff):
    tests = terms = 0
    for c in (1, -1, 5, 7, 17):
        d = abs(c)
        check((3**48 - 1) % d == (2**48 - 1) % d == 0, 'sheet preservation')
        for t in (4, 7, 9):
            length = 1 << t
            block = length * d
            base = 64 * block + 1
            groups = {}
            tags = {}
            data = {}
            for j in range(length):
                n = base + j * d
                u, v, h = n, n + block, 0
                for _ in range(t):
                    h += u & 1
                    u, v = step(u, c), step(v, c)
                check(v - u == d * 3**h, 'group period')
                if h > cutoff * t:
                    continue
                tags[j] = (u, h)
                groups.setdefault((u, h), []).append(j)
                for part in range(3):
                    y = 6 * n + (2 * part + 1) * (1 if c > 0 else -1) * d
                    data[j, part] = ((y * y + 5 * y + part) % 37) - 18
            check(groups, 'nonempty groups')
            fixed = sum(
                sum(data[j, part] for j in row) ** 2
                for row in groups.values()
                for part in range(3)
            )
            paired = 0
            for j in tags:
                for k in range(-j, length - j):
                    if tags[j] == tags.get(j + k):
                        paired += sum(
                            data[j, part] * data[j + k, part] for part in range(3)
                        )
                        terms += 1
            check(paired == fixed, 'signed pair expansion')
            lhs = sum(
                sum(data[j, part] for j in row for part in range(3)) ** 2
                for row in groups.values()
            )
            check(lhs <= 3 * paired, 'within-cell Cauchy')
            tests += 1
    print('signed cell group tests', tests, 'ordered pairs', terms, 'cutoff', cutoff)
    chk.check(
        f'Signed cell expansion at {cutoff}',
        tests == 15 and (terms == 8616 if cutoff == Q(3, 5) else terms > 0),
    )


def scale_checks():
    check(3**500 < 2**793, 'theta')
    check(Q(501, 1000) * Q(793, 500) < 1 - Q(51, 250), 'group exponent')
    check(Q(51, 250) - Q(1, 1000) - Q(201, 1000) == Q(2, 1000), 'anchor margin')
    check(Q(201, 100000) > Q(1, 500), 'power lower bound')
    check(4 * 11 + 4 < 49 and 33 < 49 < 50, 'rotation costs')
    check(1 + 2 - 5 == -2 and 2 - 4 == -2, 'bin costs')
    check(1 - Q(1, 2048) > Q(793, 500) * Q(63, 100), 'record bias')
    x = Q(347, 500)
    s, term = 1, 1
    for i in range(1, 6):
        term *= Q(x, i)
        s += term
    check(s > 2 and 2 * Q(13, 100) ** 2 * Q(19, 20) > x * Q(23, 500), 'cover tail')
    check(min(Q(19, 20) * Q(23, 500), Q(1, 20), Q(128, 2048)) > Q(1, 23), 'amplitude')
    print(
        'scale checks | rotation 44 < 49 | centered squared margin 2/1000 | power 1/500 | amplitude 1/23'
    )


def centered(chk):
    cases = pairs = 0
    for c in (1, -1, 5, 7, 17):
        d = abs(c)
        for v in range(2, 9):
            stride = 3 * d * (1 << v)
            for start in (stride + 1, stride * 2 + 3):
                groups = {}
                for k in range(1 << v):
                    n = start + k * d
                    x, y, h = n, n + stride, 0
                    for _ in range(v):
                        h += x & 1
                        x, y = step(x, c), step(y, c)
                    w = 3 * int((2 * n - c) % 3 == 0) - 1
                    check(y - x == d * 3 ** (h + 1), 'group translation')
                    check(
                        (2 * (n + stride) - c) % 3 == (2 * n - c) % 3,
                        'weight translation',
                    )
                    groups.setdefault((h, x), []).append((k, w))
                weights = {key: sum(w for k, w in row) for key, row in groups.items()}
                check(abs(sum(weights.values())) <= 2, 'whole block discrepancy')
                for lift in (0, 1, 5):
                    anchor = (start + lift * stride) % 19
                    direct = signed = bound = 0
                    for key, row in groups.items():
                        h, x = key
                        val = (x + d * 3 ** (h + 1) * lift) % 19 - anchor
                        signed += weights[key] * val
                        bound += abs(weights[key]) * abs(val)
                        for k, w in row:
                            t = start + lift * stride + d * k
                            for _ in range(v):
                                t = step(t, c)
                            direct += w * (t % 19 - anchor)
                            pairs += 1
                    check(
                        direct == signed and abs(signed) <= bound,
                        'centered discrepancy',
                    )
                    cases += 1
    chk.check('Centered discrepancy counts', (cases, pairs) == (210, 15240))
    print('centered residue identities | blocks', cases, '| tested entries', pairs)


def full_crossings():
    expected = {
        'native': [0, 0],
        'minus': [25, 33],
        'plus5': [21, 17],
        'Q5': [21, 17],
        'Q17': [31, 39],
        'plus7-hit': [18, 18],
        '445a': [19, 35],
        '445b': [19, 35],
        'trap': [0, 0],
    }
    for name, c, d, edit in (
        ('native', 1, 1, {}),
        ('minus', -1, 1, {}),
        ('plus5', 5, 1, {}),
        ('Q5', 5, 5, {}),
        ('Q17', 17, 17, {}),
        ('plus7-hit', 7, 1, {1: 1}),
        ('445a', 1, 1, {445: 664}),
        ('445b', 1, 1, {445: 656}),
        ('trap', 1, 1, {M: M}),
    ):
        labels = {}

        def hit(z):
            if z in labels:
                return labels[z]
            path = set()
            for _ in range(5000):
                if z == 1 or z in path:
                    break
                path.add(z)
                z = edit.get(z, step(z, c))
            else:
                raise RuntimeError('uncertified hitting label')
            return z != 1

        for x in range(1, 800):
            if gcd(d, x) == 1:
                labels[x] = int(hit(x))
        costs = [Q(0), Q(0)]
        counts = [0, 0]
        for x in range(2, 257, 2):
            if x not in labels:
                continue
            diff = labels[3 * x + c] - labels[x]
            if diff:
                j = int(diff > 0)
                costs[j] += Q(1, x)
                counts[j] += 1
        check(counts == expected[name], 'full crossing counts')
        if name in ('native', 'trap'):
            check(sum(costs) == 0, 'zero crossing')
        else:
            check(sum(costs) > 0, 'nonzero full cut')
        print('full N256', name, 'minus plus counts', *counts, 'mass', *costs)


def ray_crossings():
    for q, z in ((0, 11), (3, 11), (6, 11), (12, 23)):
        edits = chain(z, q, 100)
        x, ray = z, set()
        for _ in range(100):
            ray.add(x)
            x = edits.get(x, step(x))
        ceiling = x
        labels = {}
        for n in range(1, 800):
            x, seen = n, set()
            while x != 1 and x not in ray and x not in seen:
                check(x < ceiling, 'uncovered ray')
                seen.add(x)
                x = step(x)
            labels[n] = int(x != 1)
        terms = [labels[3 * i + 1] - labels[i] for i in range(2, 257, 2)]
        vals = [
            sum(Q(1, 2 * j) for j, v in enumerate(terms, 1) if v == s) for s in (-1, 1)
        ]
        check(all(vals), 'ray directions')
        check(
            (terms.count(-1), terms.count(1))
            == {0: (30, 39), 3: (26, 39), 6: (14, 35), 12: (23, 49)}[q],
            'chain crossing counts',
        )
        print(
            'full N256 chain',
            q,
            'minus plus counts',
            terms.count(-1),
            terms.count(1),
            'mass',
            *vals,
        )
    # A scaled signed ray has no unchanged odd incoming arrows.
    x = 11
    for _ in range(100):
        y = step(x)
        y -= 1 - (y & 1)
        check(
            6 * y - 9 * x in (-3, 3) and 3 * y >= 4 * x and (9 * x + 1) % 3,
            'nonunit example',
        )
        x = y
    print('nonunit signed ray | 100 scaled steps')
    for pin in (13, 17):
        cyc = set()
        x = pin
        while x not in cyc:
            cyc.add(x)
            x = step(x, 1, 5)
        check(x == pin, 'slope five control')

        def arrives(n):
            visited = set()
            while n not in visited and n < (1 << 128):
                visited.add(n)
                n = step(n, 1, 5)
            return n if n in visited else 0

        known = {n: arrives(n) for n in range(1, 1282)}
        hits = {1, 3, 8, 4, 2}
        cost = Q(0)
        for n in range(2, 257, 2):
            a, b = known[n], known[5 * n + 1]
            if (a in hits and b in cyc) or (a in cyc and b in hits):
                cost += Q(1, n)
        check(cost == (Q(1, 10) if pin == 13 else 0), 'certified slope five mass')
        print('five N256 certified direct crossing mass 1 vs', pin, cost)


def main() -> int:
    """Check the selected ranges and report all completed comparisons."""
    args = evidence_parser(__doc__).parse_args()
    chk = Checker()
    controls(chk)
    rotation_bounds()
    rotation_integrality(1 if args.quick else 4)
    bridges_and_masks(chk)
    grouped_dilations(chk, Q(3, 5))
    grouped_dilations(chk, Q(501, 1000))
    scale_checks()
    centered(chk)
    full_crossings()
    ray_crossings()
    samples(chk, args.quick)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
