"""Check balanced sums of sites and stopped marks, record cells and edge charges.

uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16003_balanced_additive_joinings/evidence/main.py
Run from the repository root. Only tools and the standard library are needed.
Both modes use exact arithmetic and should take seconds. The quick run skips
the larger finite populations and keeps the central record cell and controls.
These tests cannot verify the limiting laws or the existence of an escape.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import prod

from tools import Checker, evidence_parser


ONE = F(1)
ZERO = F(0)


def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def S(x, a=3, c=1):
    n = a * x + c
    g = (n & -n).bit_length() - 1
    return n >> g, g


def check(condition, reason):
    if not condition:
        raise ArithmeticError(reason)


def alpha(x):
    return F(3 * x, 3 * x + 1)


def step(x, y, g):
    beta = F(3 * x, y << g)
    c = (y << g) - 3 * x
    check((beta == alpha(x)) == (c == 1) == (S(x) == (y, g)), 'native edge test')
    check((alpha(x) - beta) * (c - 1) >= 0, 'slope charge sign')
    return beta


def telescope(path):
    al = [alpha(x) for x, _, _ in path]
    be = [step(*edge) for edge in path]
    mark = [ONE]
    for a in reversed(al):
        mark.append(a * mark[-1])
    mark.reverse()
    for power in (-2, 0, 1, 3):
        actual, slope, charge = prod(al), prod(be), ZERO
        left = right = ONE
        for i, (a, b) in enumerate(zip(al, be)):
            q = mark[i + 1]
            change = mark[i] ** power - a * q**power
            actual += left * change
            slope += right * change
            charge += right * (a - b) * q**power
            left *= a
            right *= b
        check(mark[0] ** power == actual == slope + charge, 'Mellin and slope repair')
    return mark[0]


def controls():
    # Each tuple gives numerator, odd denominator, multiplier, offset and gaps.
    laps = (
        (1, 1, 3, -1, (1,)),
        (5, 1, 3, -1, (1, 2)),
        (17, 1, 3, -1, (1, 1, 1, 2, 1, 1, 4)),
        (19, 1, 3, 5, (1, 1, 3)),
        (5, 1, 3, 7, (1, 3)),
        (1, 17, 3, 1, (2, 5)),
        (19, 5, 3, 1, (1, 1, 3)),
        (1, 1, 5, 1, (1, 4)),
        (13, 1, 5, 1, (1, 1, 5)),
        (17, 1, 5, 1, (1, 3, 3)),
    )
    for start, den, a, c, gaps in laps:
        x = start
        edges = []
        for i, gap in enumerate(gaps):
            y, g = S(x, a, c * den)
            check(
                g == gap and y % 2 and (y << g) - 3 * x == (a - 3) * x + c * den,
                'offset and duration',
            )
            check((y == start) == (i + 1 == len(gaps)), 'first return')
            beta = step(x, y, g)
            check(beta > alpha(x) if c < 0 else beta < alpha(x), 'lap sign')
            if den != 1:
                z = 3 * F(x, den) + 1
                for _ in range(gap):
                    check(z.numerator % 2 == 0, 'rational halving')
                    z *= F(1, 2)
                check(z == F(y, den) and beta == alpha(F(x, den)), 'rational return')
            edges.append((x, y, g))
            x = y
        telescope(edges)
    check(step(1, 1, 1) == 2 * alpha(1) and step(1, 1, 2) == alpha(1), 'alias')
    x = 7
    for _ in range(256):
        y, g = S(x, 5, 1)
        check(
            step(x, y, g) < alpha(x) and (y << g) - 3 * x == 2 * x + 1, 'finite probe'
        )
        x = y
    check(x == 23084025796104060873, 'finite endpoint')

    x = 445
    check(S(x) == (167, 3), 'native 445')
    for y, g, ratio, c in [(83, 4, F(167, 166), -7), (41, 5, F(167, 164), -23)]:
        check(
            step(x, y, g) == ratio * alpha(x) and (y << g) - 3 * x == c,
            'relaxed offset',
        )
        edges = [(x, y, g)]
        for _ in range(16):
            check(y != x, 'early return')
            z, t = S(y)
            edges.append((y, z, t))
            y = z
        check(y == x and sum(t - 1 for _, _, t in edges) == 10, '445 lap')
        telescope(edges)

    m = 10**12 + 3

    def trap(n):
        return m if n == m else T(n)

    check(trap(m) == m != T(m) and step(m, m, 1) == F(3, 2), 'trap')
    check(all(trap(n) == T(n) for n in (27, m - 1, m + 1)), 'trap neighbors')
    return len(laps), sum(len(gaps) for *_, gaps in laps)


def ready():
    rays = changes = 0
    for s, q in [(0, -1)] + list(product(range(7), (3, 9, 15))):
        for extra in (0, 2, 4, 6):
            x = (3 << (s + 1 + extra)) - 1
            edges = []
            seen = set()
            for _ in range(22):
                y = T(x)
                if (y + 1) % (2 << s):
                    y += q << s
                check((y + 1) % (2 << s) == 0 and y % 3 and 3 * y >= 4 * x, 'readiness')
                check(2 * y - 3 * x in (1, 1 + 2 * (q << s)), 'ready offset')
                b = step(x, y, 1)
                if b != alpha(x):
                    check((alpha(x) - b) * q > 0, 'nonzero incident atom')
                    g = next(i for i in range(10, 16) if (x << i) % 9 == 4)
                    parent = ((x << g) - 1) // 3
                    check(parent % 3 and S(parent) == (x, g), 'clean parent')
                    seen.add(y)
                    changes += 1
                edges.append((x, y, 1))
                x = y
            check(seen and len(seen) == sum(y != T(x) for x, y, _ in edges), 'targets')
            telescope(edges)
            rays += 1
    check(rays == 88 and changes == 839, 'ray totals')
    for s in range(1, 7):
        q = 3 << s
        for x in range(1001, 1025, 2):
            if x % 3 == 0:
                continue
            for i in range(2 << s):
                y = T(x) + i * q
                z = y
                for _ in range(s):
                    z = T(z)
                if (z + 1) % (2 << s) == 0:
                    break
            else:
                raise RuntimeError('finite link')
            check(y % 3 and (y - T(x)) % q == 0, 'link congruence')
    print('Ready prefixes', rays, 'changed arrivals', changes, 'link levels 6')


def path_to_one(x):
    bits = []
    states = [x]
    while x != 1:
        check(len(bits) < 2000, 'stopped finite range')
        bits.append(x % 2)
        x = T(x)
        states.append(x)
    return bits, states


@lru_cache(maxsize=None)
def score(t, j, tilt):
    return F(2 ** ((tilt - 1) * t), 3 ** (tilt * j))


def stopped():
    marks = {}
    cuts = recuts = 0
    for x in range(1, 1025):
        bits, states = path_to_one(x)
        n, j = len(bits), sum(bits)
        a = F(x * 3**j, 2**n)
        marks[x] = a
        check(a == prod(alpha(y) for y in states[:-1] if y % 2), 'height')
        if x % 2 == 0:
            check(a == marks[x // 2], 'doubling')
        if x < 128 and x % 2:
            edges = [(y, *S(y)) for y in states[:-1] if y % 2]
            check(telescope(edges) == a, 'stopped Mellin')
        counts = [0]
        for bit in bits:
            counts.append(counts[-1] + bit)
        cut = max(range(n + 1), key=lambda i: score(i, counts[i], 128))
        u = states[cut]
        check(
            u % 2
            and all(
                score(cut - t, counts[cut] - counts[t], 128) > 1 for t in range(cut)
            ),
            'first root record',
        )
        cuts += 1
        ratios = [
            F(1 << i, 3 ** (counts[cut] - counts[cut - i])) for i in range(cut + 1)
        ]
        for h in (4, 6, 8, 10):
            if not u < 1 << h <= x:
                continue
            q = F(1 << h, u)
            i = max(t for t in range(cut + 1) if ratios[t] < q) + 1
            check(q <= ratios[i] < 2 * q, 'last crossing')
            pos = max(range(cut - i + 1), key=lambda t: score(t, counts[t], 256))
            length = cut - pos
            check(
                ratios[length] >= q
                and score(length, counts[cut] - counts[pos], 256)
                <= score(i, counts[cut] - counts[cut - i], 256),
                'second cut',
            )
            offset = states[pos] - F(x * 3 ** counts[pos], 1 << pos)
            check(0 <= offset <= 128, 'record offset')
            recuts += 1
    check(recuts == 2740, 'second cut count')
    print('Stopped heights', len(marks), 'root cuts', cuts, 'second cuts', recuts)
    return marks


def words():
    lookups = joins = hits = 0
    for n in range(1, 12):
        rows = {}
        fibres = defaultdict(list)
        for x in range(1, (1 << n) + 1):
            y = x
            code = j = c = 0
            increment = ZERO
            for i in range(n):
                bit = y % 2
                if bit:
                    c = 3 * c + (1 << i)
                code = 2 * code + bit
                j += bit
                if bit:
                    increment += F(1 << i, 3**j)
                y = T(y)
            check(increment == F((y << n) - x * 3**j, 3**j), 'prefix increments')
            check((y << n) == x * 3**j + c, 'affine numerator')
            rows[x % (1 << n)] = (y, j, code, c, x)
            fibres[(j, c % 3**j)].append(c)
            lookups += 1
        check(len({v[2] for v in rows.values()}) == 1 << n, 'parity bijection')
        for (j, _), values in fibres.items():
            ref = min(values)
            grid = [(c - ref) // 3**j for c in values]
            check(
                all(ref + z * 3**j == c for z, c in zip(grid, values)), 'grid spacing'
            )
            check(sum(a == b for a in grid for b in grid) == len(grid), 'period energy')
        for d in (1, -1, 3, 8, 31, 64, 125):
            left = right = 0
            for residue, (y, j, _, c, x) in rows.items():
                z, k, _, e, base = rows[(residue + d) % (1 << n)]
                ok = j == k and c - e == d * 3**j
                if ok:
                    for r in (1, 4):
                        seed = x + (r + 128) * (1 << n)
                        check(3**j * seed + c == 3**k * (seed + d) + e, 'meeting lift')
                        check(
                            F(3**k * (seed + d), 1 << n) - F(3**j * seed, 1 << n)
                            == F(d * 3**j, 1 << n),
                            'phase increment',
                        )
                    left += 1
                right += int(j == k and y == z + ((x + d - base) >> n) * 3**k)
                joins += 1
            check(left == right, 'cylinder count')
            hits += left
    check((lookups, joins, hits) == (4094, 28658, 3319), 'word counts')
    print(
        'Affine words', lookups, 'translated cylinders', joins, 'equal-count hits', hits
    )


def exceptional_fibres():
    tests = 0
    total = 0
    for n in range(1, 10):
        period = 1 << n
        for shift in (1, 3, 17, 43):
            lists = defaultdict(list)
            failures = 0
            for x in range(1, period + 1):
                y, z, j, k = x, x + shift, 0, 0
                for _ in range(n):
                    j += y % 2
                    k += z % 2
                    y, z = T(y), T(z)
                if (y, j) != (z, k):
                    lists[j].append((x, y))
                    failures += 1
            norm = ZERO
            for count, cells in sorted(lists.items()):
                q = 3**count
                per_class = Counter(y % q for _, y in cells)
                weights = [F(q * size, period) for size in per_class.values()]
                check(F(sum(weights), q) == F(len(cells), period), 'binary event mean')
                norm += F(sum(weights), q)
                for x, y in cells:
                    for step_index in (0, 1, 5):
                        source = x + step_index * period
                        dest, odds = source, 0
                        for _ in range(n):
                            odds += dest % 2
                            dest = T(dest)
                        check(
                            dest == y + step_index * q and odds == count,
                            'ternary period',
                        )
                        total += 1
                tests += 1
            check(norm == F(failures, period), 'total failed mass')
    check((tests, total) == (216, 11133), 'fibre counts')
    print('Exceptional fibre lists', tests, 'lifted failures', total)


def signed_boundary(marks):
    # Encode the log variable by its positive rational exponential.
    q = {x: F(marks[x], x) for x in marks}
    e = defaultdict(F)
    for x, value in q.items():
        e[x] += value
        e[2 * x] -= F(value, 2)
        e[F(2 * x, 3)] -= F(value, 2)
    for t in range(2, 512):
        edge = F(
            sum(v for x, v in q.items() if t < 2 * x <= 2 * t)
            - sum(v for x, v in q.items() if 2 * t < 2 * x <= 3 * t),
            2,
        )
        check(edge == sum(v for x, v in e.items() if x <= t), 'signed boundary')
    print('Harmonic signed cuts 510')


def smoothing(marks):
    check(3**4 < 2**7 and 3**5 < 2**8, 'positive drift')
    check(3**80 < 2**127 and 3**3 < 2**5, 'record fractions')
    check(8**200 * 3**125 < 2**192 * 5**125 * 3**200, 'binomial tail exponent')
    check((F(5, 2)) ** 5 < 2**5 * F(3, 2) ** 3, 'clock floor')
    check(F(21, 20) * F(3, 2) < 2 * F(17, 20), 'linearization margin')
    check(
        F(1, 4) - F(1, 2) < 0
        and 1 - F(2, 25) == F(23, 25)
        and 1 - F(4, 25) == F(21, 25),
        'smoothing exponents',
    )
    # Use the exact character sum over a full residue group.
    tests = 0
    for scale in range(2, 9):
        modulus = 1 << scale
        xs = [int(marks[i] * modulus) % modulus for i in range(1, 48, 2)]
        ys = [int(marks[i] * modulus) % modulus for i in range(49, 88, 2)]
        conv = Counter((x + y) % modulus for x in xs for y in ys)
        diffa = Counter((x - y) % modulus for x in xs for y in xs)
        diffb = Counter((x - y) % modulus for x in ys for y in ys)
        energy = sum(v * v for v in conv.values())
        check(
            energy == sum(v * diffb[-r % modulus] for r, v in diffa.items()),
            'pair energy',
        )
        check(
            energy <= len(ys) ** 2 * diffa[0] and energy <= len(xs) ** 2 * diffb[0],
            'discrete smoothing',
        )
        check(sum(conv.values()) == len(xs) * len(ys), 'convolution mass')
        for shift in range(4):
            lhs = sum(
                (conv[i] - conv[(i - shift) % modulus]) ** 2 for i in range(modulus)
            )
            rhs = 2 * (
                energy - sum(v * diffb[(shift - r) % modulus] for r, v in diffa.items())
            )
            check(lhs == rhs, 'difference norm')
            tests += 1
    print('Frequency grids 7 difference identities', tests, 'strict pair margin 1/4')


def valuation(z, p):
    check(z != 0, 'valuation of zero')
    count = 0
    while z % p == 0:
        count += 1
        z //= p
    return count


def finite_gaps():
    # A finite forward-closed unit population, with the stop included.
    bound = 16384
    panel = {1: ONE}
    pairs = {1: (0, 0)}
    for start in range(1, bound + 1, 2):
        if start % 3 == 0:
            continue
        x = start
        trail = []
        while x not in panel:
            y, g = S(x)
            check(len(trail) < 1024 and y % 3 and y % 2, 'unit path')
            trail.append((x, y, g))
            x = y
        for x, y, gap in reversed(trail):
            j, t = pairs[y]
            j, t = j + 1, t + gap
            pairs[x] = (j, t)
            panel[x] = panel[y] * alpha(x)
            check(panel[x] == F(x * 3**j, 1 << t), 'endpoint clock')
            check(
                panel[x].denominator == 1 << t
                and valuation(panel[x].numerator, 3) == j,
                'valuation rigidity',
            )
    values = sorted((a, v) for v, a in panel.items())
    gaps = []
    for (a, v), (b, _) in zip(values, values[1:]):
        y, g = S(v)
        check(0 < b - a <= F(a, 3 * v) == panel[y] - a, 'finite gap crossing')
        check(pairs[y] == (pairs[v][0] - 1, pairs[v][1] - g), 'phase shift')
        gaps.append((b - a, a, b, v))
    gaps.sort(reverse=True)
    check(gaps[0][3] == 5 and gaps[0][1] == F(15, 16), 'largest panel gap')
    parents = 0
    for v in (1, 5, 7, 11, 13, 17, 19):
        exps = [e for e in range(1, 49) if (v << e) % 9 in (4, 7) and (v, e) != (1, 2)]
        check(
            exps[0] <= 4 and max(b - a for a, b in zip(exps, exps[1:])) == 4,
            'parent exponent gap',
        )
        for e in exps:
            u = ((v << e) - 1) // 3
            check(u % 3 and S(u) == (v, e), 'unit parent')
            check(1 - alpha(u) == F(1, v << e), 'backward distance')
            parents += 1
    wide = [z for z in gaps if z[0] >= F(16, 3 * bound)]
    check(len(wide) == 35, 'wide panel gaps')
    # Compare logarithmic distances by raising the ratios to power 32.
    for g, a, b, v in wide:
        check(min(F(a, values[0][0]), F(1, b)) ** 32 >= F(b, a), 'outer log bridge')
        check(a - values[0][0] >= F(g, 16) and 1 - b >= F(g, 16), 'outer bridge')
        for h, c, d, w in wide:
            if b <= c:
                check(c - b >= F(min(g, h), 16), 'middle bridge')
                check(F(c, b) ** 32 >= min(F(b, a), F(d, c)), 'middle log bridge')
    print(
        'Forward-closed panel',
        len(values),
        'gaps',
        len(gaps),
        'wide',
        len(wide),
        'largest left',
        gaps[0][1],
        'width',
        gaps[0][0],
        'parent checks',
        parents,
    )
    return panel, pairs, gaps


def factors(panel, pairs, gaps):
    unit_set = set(panel.values())
    # Every nontrivial two-term set factor needs the minimum plus the
    # displacement and maximum minus it. Check all such candidates.
    lo, hi = min(unit_set), max(unit_set)
    tests = merges = 0
    for v, a in sorted(panel.items()):
        if a == lo:
            continue
        offset = a - lo
        if hi - offset in unit_set:
            check(
                any(
                    x - offset not in unit_set and x + offset not in unit_set
                    for x in sorted(unit_set)
                ),
                'additive panel pairing',
            )
            merges += 1
        ratio = F(a, lo)
        if F(hi, ratio) in unit_set:
            check(
                any(
                    F(x, ratio) not in unit_set and x * ratio not in unit_set
                    for x in sorted(unit_set)
                ),
                'multiplicative panel pairing',
            )
            merges += 1
        tests += 2
    repeated = 0
    for _, a, _, v in gaps[:120]:
        for _, b, _, w in gaps[:120]:
            if v == w:
                continue
            j, t = pairs[v]
            l, n = pairs[w]
            z = b - a
            jdiff = valuation(z.numerator, 3)
            check(
                jdiff >= min(j, l) and (j == l or jdiff == min(j, l)),
                'translation divisibility',
            )
            ratio = F(b, a)
            check(
                F(w, v) * F(2) ** (t - n) * F(3) ** (l - j) == ratio,
                'Mellin multiplier',
            )
            check(
                w != v
                and ratio.numerator % F(w, v).numerator == 0
                and ratio.denominator % F(w, v).denominator == 0,
                'unit ratio',
            )
            check(
                (F(w, v).numerator % 6 in (1, 5))
                and (F(w, v).denominator % 6 in (1, 5))
                and F(w, v) != ONE,
                'smooth ratio exclusion',
            )
            repeated += 1
    # Test the finite graph step behind local translation rigidity.
    graphs = 0
    for mask in range(1, 128):
        base = {j for j in range(7) if mask & (1 << j)}
        for d in ((0, 2), (0, 1, 4), (0, 3, 5, 9)):
            steps = {i - j for i in d for j in d}
            full = {e + i for e in base for i in d}
            component = {min(base)}
            while True:
                after = component | ({v + i for v in component for i in steps} & base)
                if after == component:
                    break
                component = after
            for v in component:
                for i in d:
                    check(
                        v + i in full
                        and {v + i - j for j in d if v + i - j in base} <= component,
                        'local graph',
                    )
            graphs += 1
    check((tests, merges, repeated, graphs) == (17430, 2, 14280, 381), 'factor counts')
    print(
        'Panel factor candidates',
        tests,
        'endpoint survivors',
        merges,
        'gap ratios',
        repeated,
        'finite graphs',
        graphs,
    )


def porosity():
    # Use half-open dyadic cells and the deficient tree mass recursion.
    cases = splits = 0
    for mask in range(1, 256):
        cells = [j for j in range(8) if mask & (1 << j)]
        counts = Counter()
        for j in cells:
            deficient = 0
            for k in range(3):
                parent = j >> (k + 1)
                children = {v >> k for v in cells if v >> (k + 1) == parent}
                check(len(children) in (1, 2), 'tree branching')
                deficient += int(len(children) == 1)
            counts[deficient] += 1
        check(sum(size * (1 << b) for b, size in counts.items()) == 8, 'tree charge')
        for b in range(4):
            check(
                sum(size for k, size in counts.items() if k >= b) * (1 << b) <= 8,
                'deficient cell bound',
            )
        cases += 1
    for m in (16, 32):
        for length in range(1, 65):
            g = F(length, 71)
            left = F(g, m)
            check(m * left == g and (m - 1) * left < g, 'bridge split')
            splits += 1
    check(F(16, 3) > 2 and 11 >= 2 * 4 + 3, 'cover constants')
    print('Porosity trees', cases, 'interval split checks', splits)


def records_at_height(x, threshold):
    bits, states = path_to_one(x)
    j = best_j = best_i = last = 0
    for i, bit in enumerate(bits, 1):
        j += bit
        if 1 << (127 * (i - best_i)) > 3 ** (128 * (j - best_j)):
            best_i, best_j = i, j
            if states[i] >= threshold:
                last = i
    return states[last], last, sum(bits[:last]), F(x * 3**j, 1 << len(bits))


def section():
    # 2^(1/128) > 1+1/192 gives C_b < 64.
    h = 1 << 15
    check(F(193, 192) ** 128 < 2 and h > 2 + 64 * 193, 'geometric record floor')
    section_sites = {}
    samples = arrivals = lifts = 0
    for x in list(range(h, h + 512)) + list(range(3 * h, 3 * h + 512)):
        y, t, j, a = records_at_height(x, h)
        z, r, _, b = records_at_height(y, h)
        check(z == y and r == 0 and y >= h, 'section eligibility')
        check(F(a, x) == F(b * 3**j, y << t), 'exact harmonic weighting')
        check(0 <= b - a <= F(64, y), 'record localization')
        check(records_at_height(2 * x, h)[:3] == (y, t + 1, j), 'section doubling')
        if y % 3:
            section_sites[y] = b
        else:
            check(j == 0, 'only halvings to a multiple of three')
        samples += 1
        arrivals += int(t > 0)
    small = sorted(section_sites)[:24]
    check(len(small) == 24 and arrivals > 0, 'height samples')
    for y in small:
        cells = [(y, 0)]
        b = section_sites[y]
        for t in range(1, 11):
            next_cells = []
            row = ZERO
            for v, j in cells:
                opts = [(2 * v, j)]
                if v % 3 == 2:
                    opts.append(((2 * v - 1) // 3, j + 1))
                for x, k in opts:
                    if score(t, k, 128) <= 1:
                        continue
                    check(T(x) == v and x > y, 'record predecessor')
                    z, l, i, a = records_at_height(x, h)
                    check((z, l, i) == (y, t, k), 'section recapture')
                    check(F(a, x) == F(b * 3**k, y << t), 'inverse weight')
                    next_cells.append((x, k))
                    row += F(3**k, 1 << t)
                    lifts += 1
            check(
                row
                == sum(
                    F(n * 3**k, 1 << t)
                    for k, n in Counter(k for _, k in next_cells).items()
                ),
                'normalized row',
            )
            cells = next_cells
    check((samples, arrivals, lifts) == (1024, 512, 1555), 'section counts')
    print(
        'Height',
        h,
        'starts',
        samples,
        'later arrivals',
        arrivals,
        'record lifts',
        lifts,
    )
    return {y: section_sites[y] for y in small}


def bins(sites):
    tests = 0
    for h in (256, 512, 1024):
        for op in (lambda a, b: a + b, lambda a, b: a * b):
            weights = defaultdict(F)
            for y, a in sites.items():
                for z, b in sites.items():
                    weights[int(h * op(a, b))] += F(1, y * z)
            check(
                sum(weights.values()) == sum(F(1, y) for y in sites) ** 2,
                'section mass',
            )
            energy = sum(v * v for v in weights.values())
            check(
                energy
                == sum(
                    weights[int(h * op(a, b))] * F(1, y * z)
                    for y, a in sites.items()
                    for z, b in sites.items()
                ),
                'collision count',
            )
            check(
                energy <= max(weights.values()) * sum(weights.values()),
                'histogram bound',
            )
            tests += 1
    check(12 * 2 < 25 < 13 * 2 and 2 * 13 == 26, 'threshold arithmetic')
    print('Section histograms', tests, 'site count', len(sites))


def joining(panel, pairs):
    fibres = defaultdict(list)
    for x in sorted(panel):
        fibres[pairs[x]].append(x)
    rows = []
    for key in sorted(fibres):
        group = fibres[key]
        if len(group) < 4:
            continue
        sums = defaultdict(list)
        for i, a in enumerate(group):
            for b in group[:i]:
                sums[a + b].append((a, b))
        for t, values in sorted(sums.items()):
            if len(values) >= 2:
                row = values[0] + values[1]
                check(len(set(row)) == 4, 'distinct sites')
                a, b, c, d = row
                check(
                    a + b == c + d == t and panel[a] + panel[b] == panel[c] + panel[d],
                    'exact balanced marks',
                )
                rows.append(row)
                break
    check(rows, 'no finite coupling')
    row = min(rows, key=lambda r: (max(r), r))
    sym = []
    for i, j, k in product((0, 1), repeat=3):
        x = row[:2][:: 1 - 2 * i]
        y = row[2:][:: 1 - 2 * j]
        sym.append(y + x if k else x + y)
    check(
        all(
            Counter(t[i] for t in sym) == Counter({x: 2 for x in row}) for i in range(4)
        ),
        'common marginal',
    )
    for a, b, c, d in sym:
        check(panel[a] + panel[b] - panel[c] == panel[d], 'three-input image')
    check(row == (419, 409, 421, 407), 'least witness in chosen rows')
    print(
        'Balanced fibres',
        len(rows),
        'witness',
        *row,
        'odd count and duration',
        *pairs[row[0]],
        'symmetric rows',
        len(sym),
    )
    return len(rows)


def projections(units, h):
    # Group equal sides first. Recount the projected mass by completing the
    # missing coordinates, once for each pair of retained side lengths.
    sides = defaultdict(list)
    for row in product(units, repeat=h):
        sides[sum(row)].append(row)
    rows = [x + y for group in sides.values() for x in group for y in group]
    distinct = sum(len(set(row)) == 2 * h for row in rows)
    for a, b in product(range(h + 1), repeat=2):
        if not 1 <= a + b < 2 * h:
            continue
        projected = Counter(sum(row[:a]) - sum(row[h : h + b]) for row in rows)
        retained = Counter(
            sum(row[:a]) - sum(row[a:]) for row in product(units, repeat=a + b)
        )
        missing = Counter(
            sum(row[: h - a]) - sum(row[h - a :])
            for row in product(units, repeat=2 * h - a - b)
        )
        check(
            projected
            == Counter({s: count * missing[-s] for s, count in retained.items()}),
            'signed projection count',
        )
    return len(rows), distinct


def central_cell():
    target = 32770
    length = 48
    count = 24
    check(records_at_height(target, 32768)[:2] == (target, 0), 'target is eligible')
    valid = {
        (t, j): 1 << (127 * t) > 3 ** (128 * j)
        for t in range(1, length + 1)
        for j in range(count + 1)
    }

    def lift(v, t, j):
        if t == length:
            check(j == count, 'central count terminal')
            yield v
            return
        if t - j < length - count:
            yield from lift(2 * v, t + 1, j)
        if j < count and v % 3 == 2 and valid[t + 1, j + 1]:
            yield from lift((2 * v - 1) // 3, t + 1, j + 1)

    starts = sorted(lift(target, 0, 0))
    check(len(starts) == len(set(starts)) == 68, 'central cell size')
    units = [x for x in starts if x % 6 == 1]
    check(len(units) == 13, 'unit cell size')
    ratio = F(1 << length, 3**count)
    marks = {}
    for x in starts:
        y, t, j, a = records_at_height(x, 32768)
        check((y, t, j) == (target, length, count), 'exact central section')
        marks[x] = a
        if x % 2:
            z = T(x)
            check((z % 9 == 2) == (x % 6 == 1), 'one unit class')
            shorter = F(3 * ratio, 2)
            check(F(x, ratio) == F(z, shorter) - F(1, 2 * shorter), 'odd phase shift')
    check(len({F(x, marks[x]) for x in starts}) == 1, 'one common height')
    pair = Counter(x + y for x in units for y in units)
    energy = sum(n * n for n in pair.values())
    all_rows = distinct = 0
    for x, y, z, w in product(units, repeat=4):
        delta = x + y - z - w
        check(delta % 6 == 0, 'shorter period')
        check(
            (delta == 0) == (marks[x] + marks[y] == marks[z] + marks[w]),
            'simultaneous equalities',
        )
        if delta == 0:
            all_rows += 1
            distinct += int(len({x, y, z, w}) == 4)
    check(all_rows == energy and distinct == 88, 'restricted pair energy')
    x, y, z, w = (32658697, 32658595, 32658607, 32658685)
    check({x, y, z, w} <= set(units) and x + y == z + w, 'unit witness')
    print(
        'Central cell',
        target,
        length,
        count,
        'size',
        len(starts),
        'class one',
        len(units),
        'energy',
        energy,
        'distinct ordered equalities',
        distinct,
    )
    check(projections(units, 2) == (energy, distinct), 'four-site projections')
    check(projections(units, 3) == (31357, 5976), 'six-site projections')
    return len(units), energy, distinct


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    if args.quick:
        print('Quick run with controls and both balanced witnesses only')
    checker.check(
        'Ten control laps with the prescribed odd periods', controls() == (10, 28)
    )
    ready()
    row = (419, 409, 421, 407)
    values = [records_at_height(x, 1) for x in row]
    checker.check(
        'The four stops share a clock and both sums agree',
        all(v[:3] == (1, 28, 12) for v in values)
        and sum(row[:2]) == sum(row[2:]) == 828
        and sum(v[3] for v in values[:2])
        == sum(v[3] for v in values[2:])
        == F(110008287, 67108864),
    )
    size, energy, distinct = central_cell()
    checker.check(
        'Restricted central cell size, energy and distinct tuples',
        (size, energy, distinct) == (13, 425, 88),
    )
    if not args.quick:
        marks = stopped()
        checker.check('Stopped records and second cuts', len(marks) == 1024)
        panel, pairs, gaps = finite_gaps()
        checker.check(
            'Forward closure, gap crossings and bridges',
            len(panel) == 8716
            and len(gaps) == 8715
            and gaps[0][0] == F(484154532714236181, 9223372036854775808),
        )
        factors(panel, pairs, gaps)
        porosity()
        sites = section()
        bins(sites)
        checker.check(
            'Height classes admitting distinct balanced pairs',
            joining(panel, pairs) == 292,
        )
        words()
        exceptional_fibres()
        signed_boundary(marks)
        smoothing(marks)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
