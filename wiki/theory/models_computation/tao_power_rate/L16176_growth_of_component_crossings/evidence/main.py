"""Check the finite crossing calculations for L16176.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16176_growth_of_component_crossings/evidence/main.py

Allow a few minutes and about 50 MiB for three successive label tables.
Use --quick to stop at 2^12-1 instead of 2^24-1 and degree parameter 8
instead of 64. The full run compares the mass ratios at 12 and 24.
Both modes check all seven controls, two opposite bridges for each modified
anchor, parity masks through depth 12 and signed grouping through depth 9.
Use integers and fractions with 64-bit downward reciprocal enclosures.
This requires tools, scripts/collatz_controls.py and util/crossing_paths.py.
Neither the limiting crossing estimates nor native separation is tested.
"""

import sys
from fractions import Fraction as Q
from math import comb, lcm, prod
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
from crossing_paths import M, check, step


# Each triple represents (a*x-b) raised to the indicated multiplicity in P.
ROTATION_FACTORS = ((1, 2, 2), (1, 3, 3), (1, 4, 2), (5, 12, 1))


def rotation_bounds():
    def upper(k):
        numerator = prod(
            max(abs(a * k - 100 * b), abs(a * (k + 1) - 100 * b)) ** t
            for a, b, t in ROTATION_FACTORS
        )
        return Q(numerator, (100 * k) ** 4)

    peak, index = max((upper(k), k) for k in range(200, 400))
    check(index == 364 and peak == Q(441045, 127848448) < Q(1, 288), 'rotation maximum')

    lo, hi = Q(13, 5), Q(27, 10)
    check(
        hi - lo == Q(1, 10) and hi**4 <= 81 and 3 - hi >= hi * Q(1, 12),
        'lower interval',
    )
    lower = Q(1, 81)
    for (a, b, t), floor in zip(
        ROTATION_FACTORS, (Q(1, 2), Q(1, 4), 1, 1), strict=True
    ):
        left, right = a * lo - b, a * hi - b
        check(
            left * right > 0 and min(abs(left), abs(right)) >= floor,
            'linear factor minimum',
        )
        lower *= floor**t
    check(lower == Q(1, 20736) > Q(1, 2**15), 'rotation minimum bound')
    check(
        prod((a + b) ** t for a, b, t in ROTATION_FACTORS) < 2**18, 'coefficient bound'
    )
    check(Q(4**4, 288) == Q(8, 9) and Q(9, 8) ** 8 > 2, 'scaled integral decay')
    print(
        'Rotation | 200 intervals | max',
        peak,
        'at k',
        index,
        '< 1/288 | lower',
        lower,
        '> 2^-15',
    )


def rotation_integrality(max_n):
    def valuation(value, prime):
        check(value > 0, 'valuation input')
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
        check(prime**e == y and weight >= 4 * e, 'endpoint prime valuation')
        weights.append(weight)
    check(weights == [5, 4, 8], 'endpoint weights')

    limits = [1]
    for m in range(1, 4 * max_n + 2):
        limits.append(lcm(limits[-1], m))
        r = (m + 1) // 2
        central = comb(m, r)
        check(limits[r] * central % limits[m] == 0, 'lcm multiple')
        check(central <= 4 ** (m - r) and limits[m] <= 4**m, 'lcm bound')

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
        check(
            len(coeffs) == 8 * n + 2 and abs(coeffs[4 * n]) < 4 * 2 ** (18 * n),
            'rotation polynomial',
        )
        dn = limits[4 * n + 1]
        values = [Q(0)] * len(endpoints)
        for j, c in enumerate(coeffs):
            power = j - 4 * n
            if power == 0:
                continue
            check(dn % abs(power) == 0, 'integral denominator')
            for i, y in enumerate(endpoints):
                if power < 0:
                    numerator, remainder = divmod(c, y ** (4 * n - j))
                    check(remainder == 0, 'endpoint divisibility')
                else:
                    numerator = c * y**power
                values[i] += Q(numerator, power)
        for left, right in zip(values, values[1:]):
            check((dn * (right - left)).denominator == 1, 'D_n R(a,b) integrality')
    print(
        'Rotation | endpoint weights',
        *weights,
        f'| D_n R(a,b) in Z on both intervals for n=1..{max_n}',
        f'| lcm(1..m) <= 4^m for m=1..{len(limits) - 1}',
    )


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
        print('two forced bridges to and from', z, 'conductance', Q(1, x) + Q(1, 2 * z))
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


def grouped_dilations(chk):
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
                if 5 * h > 3 * t:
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
    check(3**5 < 2**8 and 24 * 32 < 25 * 31, 'group exponent')
    check(2000**2 * 100 < 10**9 and 302000 * 4 < 10**9, 'mesh margins')
    check(2 * 60 + 12 + 16 < 200 and 200 + 2 * 60 + 1 + 16 < 90000, 'bin margins')
    print('signed cell group tests', tests, 'ordered pairs', terms)

    chk.check('Signed cell expansion', tests == 15 and terms == 8616)


def main() -> int:
    """Check the selected ranges and report all completed comparisons."""
    args = evidence_parser(__doc__).parse_args()
    chk = Checker()
    controls(chk)
    rotation_bounds()
    rotation_integrality(8 if args.quick else 64)
    bridges_and_masks(chk)
    grouped_dilations(chk)
    samples(chk, args.quick)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
