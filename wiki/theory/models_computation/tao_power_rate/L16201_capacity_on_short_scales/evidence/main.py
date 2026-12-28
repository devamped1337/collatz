"""Check finite networks and synchronized words for L16201.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16201_capacity_on_short_scales/evidence/main.py

Allow up to a minute. Use --quick to check affine depths 1 to 3 instead
of 1 to 5 and vertical starts 200 to 239 instead of 200 to 599.
Both modes use 16 internal graphs through 127, 511 or 1023, four binary levels on
1 to 60000, and 5120 synchronized lifts. Integer and rational arithmetic
includes certified upper roots on the grid of step 2^-24. Dependencies
are tools and the crossing_paths helper at L16200. The flow bounds for
p=5,6,12 are trials. No separation or asymptotic rate is inferred.
"""

import sys
from fractions import Fraction as Q
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser

helpers = (
    Path(__file__)
    .resolve()
    .parents[2]
    .joinpath('L16200_logarithmic_growth_of_crossings', 'evidence', 'util')
)
sys.path.insert(0, str(helpers))
from crossing_paths import M, chain, check, exact_cut, step


# Least members of the pin classes, cut, quadratic capacity, and the two
# million-scaled floors of the trial bounds for exponent six.
targets = {
    'native': (1, 27, Q(1, 10), Q(1, 10), 99999, 100000),
    'minus': (1, 5, Q(4831, 5040), Q(44851, 48240), 695792, 867892),
    'plus5': (1, 3, Q(1), Q(13, 14), 644653, 840512),
    'plus7-hit': (1, 5, Q(3, 20), Q(3, 20), 149999, 150000),
    'Q5': (1, 3, Q(1), Q(13, 14), 644653, 840512),
    'Q17': (1, 9, Q(113, 112), Q(113, 112), 1008928, 1008928),
    'minus17': (1, 17, Q(67, 168), Q(44851, 115944), 189871, 344281),
    'five': (1, 5, Q(9, 65), Q(11, 85), 62070, 107712),
    'five17': (1, 17, Q(1, 34), Q(1, 38), 2391, 15090),
    '445a': (
        1,
        27,
        Q(546218124797370545762761, 885969309809288700515520),
        Q(2370910054544244991409, 3928765801721469508800),
        529460,
        584266,
    ),
    '445b': (
        1,
        27,
        Q(546218124797370545762761, 885969309809288700515520),
        Q(2370910054544244991409, 3928765801721469508800),
        529460,
        584266,
    ),
    'trap': (1, 27, Q(1, 10), Q(1, 10), 99999, 100000),
    'chain0': (1, 7, Q(47, 48), Q(47, 48), 979166, 979166),
    'chain3': (1, 7, Q(259, 240), Q(1783, 1680), 977627, 1039294),
    'chain6': (1, 7, Q(247, 240), Q(1699, 1680), 927827, 989294),
    'chain12': (1, 15, Q(49, 260), Q(49, 260), 188461, 188461),
}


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


def network(chk, name, a, c, edits, d, goal):
    # Star-mesh reduction with independent flow and energy recovery.
    limit = 1023 if name.startswith('445') else 511 if name.startswith('five') else 127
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
    check(edges, 'empty test graph')
    # Wire the class of 1 against its complement in the finite quotient.
    source = h[1]
    plus = [
        x for x in h if not x % 2 and a * x + c in h and h[x] == source != h[a * x + c]
    ]
    minus = [
        x for x in h if not x % 2 and a * x + c in h and h[x] != source == h[a * x + c]
    ]
    out_mass = sum((Q(1, x) for x in minus), Q(0))
    in_mass = sum((Q(1, x) for x in plus), Q(0))
    wired = out_mass + in_mass
    check(wired == sum(t[source].values()) > 0, 'finite crossing')
    check(
        sum(w * int((i == source) != (k == source)) ** 6 for i, k, w in edges) == wired,
        'wired p6',
    )
    print(
        'finite crossing',
        limit,
        name,
        'minus plus counts',
        len(minus),
        len(plus),
        'mass',
        out_mass,
        in_mass,
    )
    u, v = h[1], h[goal]
    reached = {u}
    for _ in t:
        reached |= {i for k in reached for i in t[k]}
    if v == u or v not in reached:
        u, v = edges[0][:2]
    cut = exact_cut(edges, u, v)
    check(name in ('trap', 'native') or (u, v) == (h[1], h[goal]), 'proxy ' + name)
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
    check(cost == C and flow == R and C > 0, 'resistance')
    check(all(div[x] == (x == v) - (x == u) for x in div), 'current conservation')
    for p in (5, 6, 12):
        upper = sum(w * abs(pot[i] - pot[k]) ** p for i, k, w in edges)
        check(upper <= C, 'trial monotonicity')
        # Exact dual enclosure from the quadratic flow, with upward rounding.
        total = Q(0)
        for i, k, w in edges:
            t0 = abs(pot[i] - pot[k]) * R
            if not t0:
                continue
            n = ceil_root(t0, p - 1, 1 << 24)
            total += w * t0 * Q(n, 1 << 24)
        lower = Q(1, total ** (p - 1))
        check(0 < lower <= upper, 'dual p bounds')
        if p == 6:
            report = (lower * 10**6 // 1, upper * 10**6 // 1)
    print('p6 micro floors of lower and upper', name, *report)
    check(C <= cut <= wired, 'cut upper')
    chk.check(
        f'{name} cut, capacity and sixth-power floors',
        (u, v, cut, C, *report) == targets[name],
    )
    print(
        'internal',
        limit,
        'C1',
        cut,
        name,
        'terminals',
        u,
        v,
        'capacity',
        C,
        'resistance',
        R,
    )


def decimate(a, c, edits, d, quick):
    h = components(60000, a, c, edits, d)

    def f(x):
        return Q(h[x] % 11, 10)

    def D(x):
        return f(a * x + c) - f(x)

    def B(x):
        return f(2 * x + c) - f(x)

    count = 0
    vertical = cost = Q(0)
    for x in range(200, 240 if quick else 600):
        if x not in h:
            continue
        # Binary decimation applies to all the tested slopes.
        u = f(x)
        level = [x]
        budget = Q(0)
        for depth in range(4):
            check(all(f(2 * t) == f(t) for t in level), 'even descent')
            budget += Q(sum(B(t) ** 2 for t in level), 2 * len(level))
            level = [y for t in level for y in (2 * t, 2 * t + c)]
            lhs = Q(sum((f(t) - u) ** 2 for t in level), len(level))
            check(lhs <= (depth + 1) * budget, 'binary block inequality')
        if a != 3:
            continue
        n = x
        w = 4 * n + 3 * c
        if {4 * n + c, 2 * n + c, 12 * w + c, n, 3 * n + 2 * c} & edits.keys():
            continue
        check(B(2 * n) == D(n), 'first descent')
        check(B(2 * n + c) == D(3 * n + 2 * c) - D(4 * w), 'second descent')
        if n & 1:
            check(D(n) == 0, 'odd guard')
        if (3 * n + 2 * c) & 1:
            check(D(3 * n + 2 * c) == 0, 'odd guard 2')
        vertical += Q(B(2 * n) ** 2, 2 * n) + Q(B(2 * n + c) ** 2, 2 * n + c)
        cost += (
            Q(D(n) ** 2, n)
            + Q(D(3 * n + 2 * c) ** 2, 3 * n + 2 * c)
            + Q(D(4 * w) ** 2, 4 * w)
        )
        count += 1
    check(vertical <= 24 * cost, 'bridge domination')
    if a == 3:
        check(count >= (30 if quick else 300), 'descent count')


def finite_graphs(chk, quick):
    configs = [
        ('native', 3, 1, {}, 1, 31),
        ('minus', 3, -1, {}, 1, 5),
        ('plus5', 3, 5, {}, 1, 19),
        ('plus7-hit', 3, 7, {1: 1}, 1, 5),
        ('Q5', 3, 5, {}, 5, 19),
        ('Q17', 3, 17, {}, 17, 25),
        ('minus17', 3, -1, {}, 1, 17),
        ('five', 5, 1, {}, 1, 13),
        ('five17', 5, 1, {}, 1, 17),
        ('445a', 3, 1, {445: 664}, 1, 445),
        ('445b', 3, 1, {445: 656}, 1, 445),
        ('trap', 3, 1, {M: M}, 1, 31),
    ]
    for q, z, n in ((0, 11, 35), (3, 11, 29), (6, 11, 30), (12, 23, 30)):
        edits = chain(z, q, 64)
        check(len(edits) == n, 'changes')
        configs.append(('chain' + str(q), 3, 1, edits, 1, z))
        print('Edited chain q', q, 'changes in 64', n)
    for args in configs:
        network(chk, *args)
        decimate(*args[1:-1], quick)
    print(
        'binary decimation 4 levels all graphs | guarded slope-three bridge rows passed'
    )


def ceil_root(value, e, scale):
    x, y = 0, 1
    a, b = value.numerator * scale**e, value.denominator
    while y**e * b < a:
        y *= 2
    while y - x > 1:
        mid = (x + y) // 2
        if mid**e * b < a:
            x = mid
        else:
            y = mid
    check((y - 1) ** e * b < a <= y**e * b, 'root bracket')
    return y


def affine_fibres(chk, quick):
    for t in range(1, 4 if quick else 6):
        m = 1 << t
        words = []
        for x in range(m):
            u, r = x, 0
            for _ in range(t):
                r += u & 1
                u = step(u)
            words.append((r, m * u - 3**r * x))
        peak = count = 0
        for a in range(1, m, 2):
            for b in range(m):
                count += 1
                total = 0
                for high in range(m):
                    slope = a + m * high
                    hist = {}
                    for x, (r, first) in enumerate(words):
                        y = (a * x + b) % m
                        s, second = words[y]
                        alpha = slope * pow(3, s - r, m * m) % (m * m)
                        z = 3**s * b + second - alpha * first
                        check(z % m == 0, 'offset integrality')
                        key = (r, s, z // m % m)
                        hist[key] = hist.get(key, 0) + 1
                    total += sum(n * n for n in hist.values())
                check(2 * total <= (2 + t) * m * m, 'mean collision bound')
                peak = max(peak, total)
        chk.check(
            f'Maximum mean collision at depth {t}',
            Q(peak, m**3)
            == [Q(1, 2), Q(9, 32), Q(5, 32), Q(175, 2048), Q(189, 4096)][t - 1],
        )
        print(
            'affine collision t',
            t,
            'low states',
            count,
            'max',
            Q(peak, m**3),
            'bound',
            Q(2 + t, 2 * m),
        )


def synchrony(chk):
    # Common low-bit lifts for two doubled and shifted grid points.
    cases = 0
    for c in (1, -1, 5, 7, 17):
        d = abs(c)
        for g, e in ((1, 1), (2, 3), (4, 6), (6, 10)):
            for start in range(1, 65):
                n = 100 * d + start
                a = n * 3**g
                sheet = a * pow(2, -e, d) % d
                v = sheet + d * ((a - (sheet << e)) // (d << e))
                if c < 0 and (v << e) != a:
                    v += d
                check(0 <= (a - (v << e)) * (1 if c > 0 else -1) < d << e, 'grid')
                for x, slope, delay, off in ((n, d << e, e, 0), (v, d * 3**g, 0, g)):
                    for base in (2 * x, 2 * x + c):
                        u, w, h = base, base + 2 * slope, off
                        for _ in range(delay + 1):
                            check((u - w) % 2 == 0, 'matched low bits')
                            h += u & 1
                            u, w = step(u, c), step(w, c)
                        check(w - u == d * 3**h, 'aligned slope')
                        cases += 1
    chk.check('Synchronized lifts', cases == 5120)
    print('synchronized lifts', cases)


def late_exponents(chk):
    for p in (3, 4, 5, 6, 12, 100, 10000):
        beta = Q(1, 2) - Q(1, 100 * p)
        q = Q(p, p - 2)
        check(Q(1, 3) < beta < Q(1, 2), 'averaging interval')
        check(
            Q(1, 100 * p) - Q(beta, p) + Q(Q(1, 2) - beta, q) <= -Q(47, 100 * p),
            'late gain',
        )
        chk.check(f'Mask exponent at p={p}', (2 - Q(2, p)) * q == 2 + Q(2, p - 2))
    print('late exponent margins at p = 3 4 5 6 12 100 10000')


def main() -> int:
    """Check the selected ranges and report all completed comparisons."""
    args = evidence_parser(__doc__).parse_args()
    chk = Checker()
    affine_fibres(chk, args.quick)
    synchrony(chk)
    late_exponents(chk)
    finite_graphs(chk, args.quick)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
