"""Check finite arc, lag, parity, circuit and reflected pole calculations.

uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16001_arc_energies/evidence/main.py

Run at the repository root with the shared tools and standard library.
Use integers and fractions throughout. No data files are needed.
Allow seconds for the full run. Quick mode reduces the grid, record,
taper, parity and backward expansion samples. Neither mode checks an
individual escape, an unknown cycle or the limiting arguments.
"""

from collections import Counter
from fractions import Fraction as Q
from math import comb, gcd, prod

from tools import Checker, evidence_parser


def shortcut_step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def syracuse_step(x, a=3, c=1):
    numerator = a * x + c
    g = (numerator & -numerator).bit_length() - 1
    return numerator >> g, g


def tampered_step(x, trap):
    return trap if x == trap else shortcut_step(x)


def check(test, label):
    if not test:
        raise RuntimeError(label)


def step(x, sign=1):
    a = 3 * x + sign
    b = a & -a
    return a // b, b.bit_length() - 1


def loss(x):
    return Q(3 * x, 3 * x + 1)


def edge_value(edge, kind):
    x, y, g = edge
    if kind == 'D':
        return Q(3, 1 << g)
    if kind == 'L':
        return loss(x)
    if kind == 'P':
        return Q(1)
    if kind == 'G':
        return Q(max(3 * x, y << g), min(3 * x, y << g))
    raise RuntimeError('weight')


def solve(mat, rhs=None):
    order = list(mat)
    rows = [mat[x].copy() for x in order]
    vals = [Q((rhs or {}).get(x, 0)) for x in order]
    det = Q(1)
    for i, x in enumerate(order):
        pivot = next((k for k in range(i, len(rows)) if rows[k].get(x)), None)
        if pivot is None:
            check(rhs is None, 'singular system')
            return Q(0), {}
        if pivot != i:
            rows[i], rows[pivot] = rows[pivot], rows[i]
            vals[i], vals[pivot] = vals[pivot], vals[i]
            det = -det
        row = rows[i]
        det *= row[x]
        for k in range(i + 1, len(rows)):
            dest = rows[k]
            if not dest.get(x):
                continue
            t = Q(dest.pop(x), row[x])
            vals[k] -= vals[i] * t
            for col, v in row.items():
                if col != x and v:
                    dest[col] = dest.get(col, 0) - t * v
    sol = {}
    if rhs is not None:
        for i in reversed(range(len(rows))):
            row, x = rows[i], order[i]
            sol[x] = Q(
                vals[i] - sum(v * sol.get(y, 0) for y, v in row.items() if y != x),
                row[x],
            )
        for x in order:
            check(
                sum(v * sol[y] for y, v in mat[x].items()) == rhs.get(x, 0), 'residual'
            )
    return det, sol


def determinant(mat):
    return solve(mat)[0]


def pencil(sites, edges, u, kind, clock=True):
    mat = {x: {x: Q(1)} for x in sites}
    for edge in edges:
        x, y, g = edge
        if y in mat and x in mat:
            mat[y][x] = mat[y].get(x, 0) - edge_value(edge, kind) * u ** (
                g if clock else 1
            )
    return mat


def close(mat, p, row, t):
    out = {x: r.copy() for x, r in mat.items()}
    for x, v in row.items():
        out[p][x] = out[p].get(x, 0) - t * v
    return out


def dot(row, vec):
    return sum(v * vec[x] for x, v in row.items())


def arm(edges, bad):
    # Independent one-edge delay lines. Sum the squared affine deviations.
    gaps = Counter()
    for x, y, g in edges:
        gaps[g] += (y * (1 << g) - 3 * x - 1) ** 2
    check((sum(gaps.values()) > 0) == bad, 'law port')
    u = Q(1, 2)
    signal = sum(v * u**g for g, v in gaps.items())
    check(
        signal == sum(Q(((y << g) - 3 * x - 1) ** 2, 1 << g) for x, y, g in edges),
        'delay coefficients',
    )
    if len(edges) < 25:
        n = len(edges)
        mat = {i: {i: Q(1)} for i in range(2 * n)}
        for i, (x, y, g) in enumerate(edges):
            mat[n + i][i] = -(u**g) * ((y << g) - 3 * x - 1) ** 2
        for i in range(n):
            mat = close(mat, i, {n + j: Q(1) for j in range(n)}, -1)
        check(determinant(mat) == 1 + signal, 'law determinant')


def lap(edges):
    sites = [x for x, _, _ in edges]
    n = len(sites)
    gsum = sum(g for _, _, g in edges)
    check(
        len(set(sites)) == n and [y for _, y, _ in edges] == sites[1:] + sites[:1],
        'simple circuit',
    )
    arm(edges, True)
    loss_lap = prod(loss(x) for x in sites)
    check(0 < loss_lap < 1, 'stable loss cycle')
    # Lap coefficients in disjoint blocks give the full H2 norm.
    prefix = [Q(1)]
    for x in sites[:-1]:
        prefix.append(prefix[-1] * loss(x))
    energy = Q(norm_sq(prefix), 1 - loss_lap**2)
    for n in (16, 256):
        r = Q(2 * n - 1, 2 * n)
        t = 0
        entries = []
        for w, (_, _, gap) in zip(prefix, edges):
            entries.append(w * r**t)
            t += gap
        check(
            Q(norm_sq(entries), 1 - (loss_lap * r**t) ** 2) <= energy, 'radial lap norm'
        )
    for kind in ('D', 'P', 'L', 'G'):
        mass = prod(edge_value(e, kind) for e in edges)
        for u in (Q(-1, 2), Q(1, 3)):
            mat = pencil(sites, edges, u, kind)
            det, sol = solve(mat, {sites[0]: 1})
            check(
                det == 1 - mass * u**gsum and det * sol[sites[0]] == 1,
                'lap denominator',
            )
            front = Q(1)
            total = Q(0)
            for e in edges:
                total += front
                front *= edge_value(e, kind) * u ** e[2]
            check(sum(sol.values()) * det == total, 'marked circuit')
        check(
            determinant(pencil(sites, edges, Q(1), kind, False)) == 1 - mass, 'odd lap'
        )
    check(determinant(pencil(sites, edges, Q(1), 'P')) == 0, 'root at one')


def controls():
    # Multiplier, offset, first odd site, exact gap word.
    specs = [
        (3, -1, 1, [1]),
        (3, -1, 5, [1, 2]),
        (3, -1, 17, [1, 1, 1, 2, 1, 1, 4]),
        (3, 5, 19, [1, 1, 3]),
        (3, 7, 5, [1, 3]),
        (3, 1, Q(1, 17), [2, 5]),
        (3, 1, Q(19, 5), [1, 1, 3]),
        (5, 1, 1, [1, 4]),
        (5, 1, 13, [1, 1, 5]),
        (5, 1, 17, [1, 3, 3]),
    ]
    lengths = []
    for a, c, p, gaps in specs:
        x, den = p.numerator, p.denominator
        edges = []
        for gap in gaps:
            y, g = syracuse_step(x, a, c * den)
            if den > 1:
                z = a * Q(x, den) + c
                while z.numerator % 2 == 0:
                    z = Q(z, 2)
                check(z.denominator == den and z.numerator == y, 'rational lattice')
            check(gap == g, 'gap record')
            edges.append((x, y, g))
            x = y
        check(x == p.numerator, 'lap return')
        lap(edges)
        lengths.append(sum(e[2] for e in edges))
    check(lengths == [1, 3, 11, 5, 4, 7, 5, 5, 7, 7], 'ten durations')
    x = 7
    steps = []
    for _ in range(200):
        y, g = syracuse_step(x, 5, 1)
        check(y > 0 and y % 2 and y << g == 5 * x + 1, 'finite five')
        steps.append((x, y, g))
        x = y
    arm(steps, True)
    p = 445
    check(step(p) == (167, 3), 'native 445')
    check((167 - 1) // 2 == 83 and (83 - 1) // 2 == 41, 'relaxed successors')
    arcs = set()
    for y, g in ((83, 4), (41, 5)):
        path = [(p, y, g)]
        while y != p and len(path) < 18:
            v, h = step(y)
            path.append((y, v, h))
            y = v
        check(len(path) == 17 and sum(e[2] - 1 for e in path) == 10, 'relaxed laps')
        lap(path)
        arcs.update(path)
    sites = sorted({x for x, _, _ in arcs})
    check(len(sites) == 19 and len(arcs) == 20 and 167 not in sites, 'relaxed SCC')
    arm(sorted(arcs), True)
    for u in (Q(1, 3), Q(-2, 3), Q(1)):
        check(
            determinant(pencil(sites, sorted(arcs), u, 'D'))
            == 1 - 2 * Q(3**17, 1 << 27) * u**27,
            'branch determinant',
        )
    m = 10**12 + 3
    check(tampered_step(m, m) == m and tampered_step(27, m) == 41, 'trap')
    track = [m]
    while len(track) < 78:
        x = track[-1]
        check(step(x) == syracuse_step(x), 'native M')
        track.append(step(x)[0])
    check(len(set(track)) == 78 and track[-1] == 1, 'M return')
    edges = [(x, *step(x)) for x in track]
    check(sum(g for _, _, g in edges[:-1]) == 162, 'M shortcut')
    arm(edges, False)
    lap([(m, m, 1)])
    for kind in ('P', 'D', 'L'):
        u = Q(2, 3)
        old = determinant(pencil(track, edges, u, kind))
        new = determinant(pencil(track, [(m, m, 1)] + edges[1:], u, kind))
        check(
            old and new == old * (1 - u * edge_value((m, m, 1), kind)), 'trap quotient'
        )


def read_path(p, cut, edits):
    x = p
    path = []
    seen = set()
    while x <= cut and x not in seen:
        seen.add(x)
        y, g = edits.get(x, step(x))
        path.append((x, y, g))
        x = y
    return path, x


def response(p, cut, edits, u, entire):
    path, end = read_path(p, cut, edits)
    sites = list(range(1, cut + 1, 2)) if entire else [e[0] for e in path]
    edges = [(x, *edits.get(x, step(x))) for x in sites]
    mat = pencil(sites, edges, u, 'L')
    det, sol = solve(mat, {p: 1})
    check(det > 0, 'loss inverse')
    row = {x: loss(x) * u**g for x, y, g in edges if y > cut}
    tap = {x: Q(1) for x in sites}
    before = {}
    total = Q(0)
    h = Q(1)
    for x, y, g in path:
        before[x] = total, h
        total += h
        h *= loss(x) * u**g
    if end > cut:
        transmitted = h
    else:
        old, prior = before[end]
        total = old + Q(total - old, 1 - Q(h, prior))
        transmitted = Q(0)
    check(dot(row, sol) == transmitted and dot(tap, sol) == total, 'two readouts')
    for vec, answer in ((tap, total), (row, transmitted)):
        check(
            determinant(close(mat, p, vec, 5)) == det * (1 - 5 * answer), 'one channel'
        )
    if entire:
        # Full two-input feedback with independent rows.
        q = sites[-1]
        aux = solve(mat, {q: 1})[1]
        a, b, c, d = total, dot(tap, aux), transmitted, dot(row, aux)
        closed = close(close(mat, p, tap, 2), q, row, -3)
        check(
            determinant(closed) == det * ((1 - 2 * a) * (1 + 3 * d) + 6 * b * c),
            'matrix feedback',
        )
        # Schur elimination on the symmetric port matrix at a real frequency.
        for t in (Q(1, 2), Q(2)):
            block = {
                0: {0: t, 2: a, 3: b},
                1: {1: t, 2: c, 3: d},
                2: {0: a, 1: c, 2: t},
                3: {0: b, 1: d, 3: t},
            }
            check(
                determinant(block)
                == t**4
                - (a * a + b * b + c * c + d * d) * t * t
                + (a * d - b * c) ** 2,
                'Hermitian threshold',
            )
    return end, total, transmitted


def edits_and_pins():
    samples = 0
    for cut in (15, 31, 63, 95):
        for p in (3, 7, cut):
            for u in (Q(-1, 2), Q(1)):
                end, _, value = response(p, cut, {}, u, True)
                path, last = read_path(p, cut, {})
                if end > cut:
                    check(
                        value * end
                        == p * prod(Q(3, 1 << g) * u**g for x, y, g in path),
                        'exit gauge',
                    )
                check(last == end, 'endpoint')
                samples += 1
    count = changes = 0
    for inc in (0, 3, 6, 12, 24, 72):
        mod = 2 * (inc & -inc) if inc else 2
        for offset in (0, 1, 2):
            start = next(
                i
                for i in range(301 + offset * 300, 1301 + offset * 300)
                if (i + 1) % mod == 0 and i % 3
            )
            x = start
            edits = {}
            chain = []
            for _ in range(72):
                t = shortcut_step(x)
                y = t if (t + 1) % mod == 0 else t + (inc if inc else -1)
                check(y % 3 and (y + 1) % mod == 0 and 3 * y >= 4 * x, 'ready ray')
                if y != t:
                    edits[x] = y, 1
                    check(
                        (y << 1) - 3 * x - 1 == (2 * inc if inc else -2), 'ray defect'
                    )
                chain.append((x, y, 1))
                x = y
            arm(chain, True)
            check(len(edits) >= 2, 'ray edits')
            end, total, sent = response(start, x - 1, edits, Q(1), False)
            check(end == x and sent > 0 and total >= 72 * sent, 'ready transfer')
            check(Q(start, x) * Q(3, 2) ** 72 != sent, 'slope change')
            count += 1
            changes += len(edits)
    # even-offset linking rule on non-ready sites.
    links = 0
    for inc in (6, 12, 24, 72):
        s = (inc & -inc).bit_length() - 1
        for x in range(501, 701, 2):
            if not x % 3:
                continue
            mod = 2 << s
            t = shortcut_step(x)

            def followed(y):
                for _ in range(s):
                    y = shortcut_step(y)
                return y

            hits = [
                y for y in range(t, t + mod * inc, inc) if (followed(y) + 1) % mod == 0
            ]
            check(len(hits) == 1, 'unique link')
            if hits[0] != t:
                y = hits[0]
                v = y & -y
                arm([(x, y // v, v.bit_length())], True)
                links += 1
    check(
        samples == 24 and count == 18 and changes == 622 and links == 229,
        'sample coverage',
    )

    high = {313: (289, 2)}
    p = 217
    x = p
    for i in range(80):
        v, g = step(x)
        choices = [v + k for k in range(6, 49, 6) if (v + k) % 16 == 11]
        check(len(choices) == 1 and g == 2, 'switch rule')
        y = choices[0]
        z, h = step(y)
        check(
            v < y < x < z and h == 1 and z % 8 == 1 and x not in high, 'switch growth'
        )
        check(
            8 * z == 9 * x + 7 + 12 * (y - v) and 8 * z < 9 * x + 584,
            'switch constants',
        )
        high[x] = (y, 2)
        x = z
    low = high.copy()
    check(low.pop(p) == (187, 2) and step(p) == (163, 2), 'switch endpoints')
    arm([(p, *step(p))], False)
    arm([(p, *high[p])], True)
    check(
        [e[0] for e in read_path(313, 313, low)[0]]
        == [313, 289, 217, 163, 245, 23, 35, 53, 5, 1],
        'reverted path',
    )
    comparisons = 0
    for cut in (217, 245, 281, 315, 353, 429, 617):
        sites = list(range(1, cut + 1, 2))
        a, b = [[(x, *law.get(x, step(x))) for x in sites] for law in (high, low)]
        check([e for e in a if e[1] > cut] == [e for e in b if e[1] > cut], 'crossing')
        for kind in ('D', 'L', 'P'):
            for u in (Q(-1, 2), Q(2, 3)):
                check(
                    determinant(pencil(sites, a, u, kind))
                    == determinant(pencil(sites, b, u, kind))
                    != 0,
                    'open quotient',
                )
                comparisons += 1
        for law, edges in ((high, a), (low, b)):
            mat = pencil(sites, edges, Q(1), 'D')
            d, vec = solve(mat, {p: p})
            row = {x: Q(3, y << g) for x, y, g in edges if y > cut}
            answer = dot(row, vec)
            check(
                d > 0
                and determinant(close(mat, p, row, 5 * p)) == d * (1 - 5 * answer),
                'switch feedback',
            )
            _, _, sent = response(p, cut, law, Q(1), False)
            if law is high:
                check(
                    sent >= answer >= Q(217, 800) and 5 * answer > 1, 'positive switch'
                )
            elif cut >= 245:
                check(sent == answer == 0, 'closed route')

    check(comparisons == 42, 'sample coverage')


def band_pair():
    limit = 121
    band = [x for x in range(11, limit + 1, 2) if x % 3]
    pins = [x for x in band if 5 * x > 4 * limit]
    for inc in (-1, 3):
        high = {}
        below = {}
        for p in band:
            x = p
            while x <= 1001:
                t = shortcut_step(x)
                y = t if t % 2 else t + inc
                check(3 * y >= 4 * x and y % 2 and y % 3, 'band ray')
                high[x] = y, 1
                x = y
            t = shortcut_step(p)
            even = t + inc if t % 2 else t
            lowbit = even & -even
            below[p] = even // lowbit, lowbit.bit_length()
        low = high.copy()
        low.update(below)
        for p in band:
            path, end = read_path(p, limit, low)
            check(end == 1 and path[-1][0] == 1, 'paired bounded pin')
        for cut in (35, 121, 251, 401):
            sites = list(range(1, cut + 1, 2))
            first, second = [
                [(x, *law.get(x, step(x))) for x in sites] for law in (high, low)
            ]
            if cut >= 2 * limit:
                check(
                    [e for e in first if e[1] > cut]
                    == [e for e in second if e[1] > cut],
                    'paired crossing',
                )
            for kind in ('P', 'L', 'D'):
                check(
                    determinant(pencil(sites, first, Q(1, 3), kind))
                    == determinant(pencil(sites, second, Q(1, 3), kind))
                    != 0,
                    'paired open quotient',
                )
        if inc == -1:
            for cut in (251, 401, 1001):
                channels = {}
                for p in pins:
                    path, end = read_path(p, cut, high)
                    amp = prod(loss(x) for x, _, _ in path)
                    check(
                        end > cut and end not in channels and amp > Q(29, 33),
                        'independent signed exits',
                    )
                    channels[end] = p, amp
                check(len(channels) == len(pins), 'exit rank')
                if cut == 251:
                    sites = list(range(1, cut + 1, 2))
                    for law in (high, low):
                        edges = [(x, *law.get(x, step(x))) for x in sites]
                        mat = pencil(sites, edges, Q(1), 'L')
                        for p in pins:
                            column = solve(mat, {p: 1})[1]
                            observed = Counter()
                            for x, y, _ in edges:
                                if y > cut:
                                    observed[y] += loss(x) * column[x]
                            actual = {y: val for y, val in observed.items() if val}
                            expected = {
                                y: a for y, (q, a) in channels.items() if p == q
                            }
                            check(
                                actual == (expected if law is high else {}),
                                'exit column',
                            )

    check(len(band) == 38 and len(pins) == 9, 'sample coverage')


def negative_lap(m):
    sites = []
    v = m
    gsum = 0
    while v not in sites and len(sites) < 8:
        sites.append(v)
        v, g = step(v, -1)
        gsum += g
    check(v == m, 'negative circuit')
    return sites, gsum


def pole_tests():
    limit = 20000
    known = (1, 5, 17)
    laps = [negative_lap(m) for m in known]
    check(
        laps == [([1], 1), ([5, 7], 3), ([17, 25, 37, 55, 41, 61, 91], 11)],
        'negative lap data',
    )
    data = {m: [] for m in known}
    for x in range(1, limit + 1, 2):
        n, gsum, y = 0, 0, x
        while y not in data and n < 111:
            y, g = step(y, -1)
            gsum += g
            n += 1
        check(y in data, 'finite coverage')
        data[y].append((n, gsum))
    check([len(data[m]) for m in known] == [3258, 3238, 3504], 'basin counts')
    check(max(n for a in data.values() for n, _ in a) == 110, 'largest length')
    check(prod(Q(3 * x, 3 * x - 1) for x in range(3, 51, 2)) < 2, 'prefix bound')
    check(
        Q(303, 302) < Q(153, 152)
        and Q(153, 152) ** 7 < Q(2187, 2048)
        and Q(2187, 2048) ** 2 < Q(9, 8) ** 7,
        'strict radii',
    )
    for m, (sites, duration) in zip(known, laps):
        L = len(sites)
        lapwt = Q(3**L, 1 << duration)
        for sign in (1, -1):
            # Check the quotient against the corresponding open plus box.
            cut = 101
            edges = [(x, *step(x, sign)) for x in range(1, cut + 1, 2)]
            vs = [e[0] for e in edges]
            u = Q(1, m + 2)
            ratio = Q(
                determinant(pencil(vs, edges, u, 'G', False)),
                determinant(pencil(vs, edges, u, 'P', False)),
            )
            factors = (
                Q(1 - Q(4, 3) * u, 1 - u)
                if sign == 1
                else prod(
                    Q(1 - Q(3 ** len(c), 1 << d) * u ** len(c), 1 - u ** len(c))
                    for c, d in laps
                )
            )
            check(ratio == factors, 'gain determinant')
        if m == 1:
            continue
        scale = 10**12
        lo, hi = 0, scale
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if Q(mid, scale) ** L * lapwt**2 <= 1:
                lo = mid
            else:
                hi = mid
        check(
            Q(lo, scale) ** L * lapwt**2 <= 1 < Q(hi, scale) ** L * lapwt**2,
            'radius bracket',
        )
        lower = [0] * L
        for n, gsum in data[m]:
            lower[n % L] += (
                scale * 3 ** (2 * n) * lo**n // ((1 << (2 * gsum)) * scale**n)
            )
        expected = {
            5: (888888888888, [1345808621128, 685163796517]),
            17: (
                981412901043,
                [
                    1355523347700,
                    772852972117,
                    456399753232,
                    923062254663,
                    184334611330,
                    303414460999,
                    641671014178,
                ],
            ),
        }
        check((lo, lower) == expected[m], 'scaled phase coefficients')
        row = [Q(value, scale) for value in lower]
        mat = {i: {j: row[(i - j) % L] for j in range(L)} for i in range(L)}
        inv = solve(mat, {0: 1})[1]
        norm = sum(abs(v) for v in inv.values())
        error = Q(4 * m * m, limit) + Q(len(data[m]), scale) + Q(110 * 8 * m * m, lo)
        check(norm < 3 and norm * error < Q(1, 5), 'all phases survive')
        check(4 * sum(Q(m, x) ** 14 for x in sites[1:]) < 1, 'no terminal cancellation')


def affine(bits):
    odd_power = 1
    shift = 0
    for i, bit in enumerate(bits):
        if bit:
            shift = 3 * shift + (1 << i)
            odd_power *= 3
    return Q(1 << len(bits), odd_power), Q(shift, odd_power)


def realize(bits):
    modulus = 1 << len(bits)
    scale, offset = affine(bits)
    start = (-offset.numerator * pow(offset.denominator, -1, modulus)) % modulus
    x = start
    for bit in bits:
        check(x % 2 == bit, 'parity realization')
        x = shortcut_step(x)
    check(x * scale == start + offset, 'affine identity')
    return start, x


def order_two(x):
    check(x, 'valuation at zero')
    a, b = x.numerator, x.denominator
    return (a & -a).bit_length() - (b & -b).bit_length()


def compressed_row(power):
    parts = [([0, 1], [1]), ([1, 1, 0], [1, 0]), ([0], [1, 1, 0])]
    word = []
    values = []
    previous = Q(0)
    for gap, period in parts:
        a, b = affine(gap)
        scale, off = affine(period)
        fixed = Q(off, scale - 1)
        check(fixed * (scale - 1) == off, 'period affine fixed point')
        diff = previous + b - a * fixed
        entry = affine(word)[0] * diff
        check(diff and diff.denominator % 2, 'cluster term')
        values.append(entry)
        word.extend(gap + period * power)
        previous = fixed
    start, end = realize(word)
    check(start and end != fixed, 'nonclosing sample')
    values.append(Q(start))
    check(sum(values) == affine(word)[0] * (end - fixed), 'spacer compression')
    v = list(map(order_two, values[:-1] + [sum(values)]))
    check(all(x < y for x, y in zip(v, v[1:])), 'ordered valuations')
    return values, v


def arithmetic_checks(quick):
    check(
        3**3 * 50**5 < 99**5 and Q(5, 2) ** 5 < Q(99, 50) ** 5 * Q(3, 2) ** 3,
        'octave estimates',
    )
    check(3**3 * 100**5 < 197**5 and 2 * 197**128 < 199**128, 'moving counts')
    check(4 * (25 * 4 * Q(1, 1 << 24) + 4 * Q(1, 1 << 16)) < Q(1, 2048), 'error budget')
    check((1 << 11) * Q(2049, 2048) ** 2048 < 1 << 16, 'entropy budget')
    check(3**40 < 2**64 and 3**4 < 2**7, 'entropy and drift')
    check(3**36 > 2 ** (64 // 2) and 3**2 > 2**3, 'digit margin')
    check(2 * 251**8 > 256**8 and Q(17, 16) ** 8 < 2, 'record cutoff')
    check(
        Q(60003, 60002) < Q(303, 302) and Q(60003, 60002) ** 7 < Q(2187, 2048),
        'enlarged disk',
    )
    for k in range(2, 9 if quick else 66):
        base = 4096 * k * k
        check(300 * k * (k + 2) < base**2 and 60 * k < base, 'compression cost')
        gap = 30 * (k + 3) ** 2
        check(5**gap > 44 * base ** (k + 2), 'separated scales')
        check(
            gap * sum((d - 1) * (1 << (380 * d)) for d in range(2, k + 2))
            < 1 << (1000 * k),
            'exception count',
        )
        d = k + 1
        check(
            (30000 * d + 1) * (1 << d) * comb(30001 * d, d) <= 1 << (100 * d),
            'ordered grid',
        )
    vectors = []
    vals = []
    for power in (4, 36, 240, 1500):
        row, v = compressed_row(power)
        if vals:
            check(
                min(b - a for a, b in zip(v, v[1:])) > max(vals[-1]), 'gap separation'
            )
        vals.append(v)
        vectors.append(row)
    det = determinant({i: dict(enumerate(row)) for i, row in enumerate(vectors)})
    check(
        order_two(det) == sum(v[3 - i] for i, v in enumerate(vals)),
        'unique determinant minimizer',
    )
    words = 0
    for n in range(8 if quick else 12):
        residues = set()
        for w in range(1 << n):
            bits = [(w >> i) % 2 for i in range(n)]
            x, y = realize(bits)
            residues.add(x)
            scale, shift = affine(bits)
            off = Q(shift, scale)
            check((y - off).numerator % 3 ** sum(bits) == 0, 'terminal trits')
            if all(2 ** (7 * j) > 3 ** (8 * sum(bits[-j:])) for j in range(1, n + 1)):
                check(off < Q(16, 3), 'record offset')
            words += 1
        check(len(residues) == 1 << n, 'parity bijection')

    check(words == (255 if quick else 4095), 'sample coverage')


def positive_rows(c, m, n, mask):
    precision = 3**n * mask
    y = m * pow(c, -1, precision) % precision
    if not y % 2:
        y += precision
    states = [(y, m, 0)]
    for i in range(n):
        following = []
        modulus = precision // (3 ** (i + 1))
        for z, label, duration in states:
            for g in range(1, 5 * n - duration - (n - i - 1) + 1):
                a = (z << g) - 1
                b = (label << g) - c
                check((a % 3 == 0) == (b % 3 == 0), 'dual inverse domain')
                if a % 3:
                    continue
                x, v = a // 3, b // 3
                check(
                    x > 0 and x % 2 and v % 2 and (c * x - v) % modulus == 0,
                    'ternary propagation',
                )
                check(step(x) == (z, g) and step(v, c) == (label, g), 'edge recovery')
                following.append((x, v, duration + g))
        states = following
    check(len({x for x, _, _ in states}) == len(states), 'unique native columns')
    selected = [(v, duration) for x, v, duration in states if (c * x - m) % mask == 0]
    check(
        selected == [(v, t) for _, v, t in states if (v - m) % mask == 0], 'mask lift'
    )
    return selected, len(states)


def spectral_checks():
    laps = [
        (-1, 1, 1, 1),
        (-1, 5, 2, 3),
        (-1, 17, 7, 11),
        (1, 1, 1, 2),
        (5, 19, 3, 5),
        (7, 5, 2, 4),
        (17, 1, 2, 7),
    ]
    checks = words = 0
    for c, m, length, total in laps:
        check(gcd(c, m) == 1, 'primitive lattice')
        lap = Q(3**length, 1 << total)
        power = 2 if c < 0 else -2
        check(lap**power > 1, 'expansion')
        x = m
        duration = 0
        weight = Q(0)
        for n in range(1, length + 1):
            weight += Q(1, x**16)
            x, g = step(x, c)
            duration += g
            check((x == m) == (n == length), 'minimal length')
        check(duration == total, 'duration')
        # In Q[u] modulo the pole equation, compare u times derivative and numerator.
        for exponent in (0, power, -power):
            coeff = lap**exponent
            ul = Q(1, coeff)
            num = weight * coeff * ul
            derivative_times_u = -length * coeff * ul
            check(
                Q(num, derivative_times_u) == Q(-weight, length), 'normalized residue'
            )
        for n in sorted(set(range(1, 5)) | {length}):
            modulus = 3 ** (n * n + 10 * n)
            selected, count = positive_rows(c, m, n, modulus)
            words += count
            expected = [(m, total * (n // length))] if n % length == 0 else []
            check(selected == expected, 'diagonal extraction')
            for exponent in (-2, 0, 2):
                value = sum(Q(3**n, 1 << t) ** exponent for v, t in selected)
                target = lap ** (exponent * (n // length)) if expected else 0
                check(value == target, 'tilted Taylor coefficient')
            checks += 1
        if c == -1:
            mask = 1
            while mask <= (1 << 800) * m * m:
                mask *= 3
            check(Q((1 << 756) * m * m, mask) < Q(1, 4), 'uniform mask error')
            check(positive_rows(c, m, length, mask)[0] == [(m, total)], 'fixed mask')
    signed, _ = positive_rows(17, 1, 1, 3)
    check((-5, 1) in signed, 'signed auxiliary states required')
    for n in range(1, 51):
        scale = Q(3 ** (n * n + 10 * n), 1 << (5 * n + 2))
        check(
            scale >= 17 and (1 << (15 * n + 1)) * scale ** (-15) < Q(1, 1 << (n * n)),
            'entire tail bound',
        )

    check(checks == 29 and words == 5983, 'sample coverage')


def norm_sq(coeff):
    return sum(v * v for v in coeff)


def difference(coeff, h):
    result = list(coeff) + [Q(0)] * h
    for t, val in enumerate(coeff):
        result[t + h] -= val
    return result


def arc_minorant(coeff, degree):
    # Multiply by ((1-z)/2)^degree, then integrate against -cos(theta).
    front = coeff
    for _ in range(degree):
        front = [Q(v, 2) for v in difference(front, 1)]
    return -sum(a * b for a, b in zip(front, front[1:]))


def circle_checks():
    checks = 0
    minimum = None
    for p in (7, 27, 31, 41, 73, 97, 129, 171, 231, 313):
        cut = 2 * p
        path, end = read_path(p, cut, {})
        if end <= cut:
            continue
        coeff = []
        a = Q(1)
        for x, y, g in path:
            coeff.extend([a] + [Q(0)] * (g - 1))
            a *= loss(x)
        check(a * end == p * prod(Q(3, 1 << g) for _, _, g in path), 'prefix slope')
        mass = norm_sq(coeff)
        # Difference-filter energy and autocorrelations, including both ends.
        for h in (1, 2, 3, 7):
            filtered = difference(coeff, h)
            check(
                norm_sq(filtered)
                == 2 * (mass - sum(v * w for v, w in zip(coeff, coeff[h:]))),
                'lag identity',
            )
            mismatches = sum(
                bool(a) != bool(b) for a, b in zip(coeff + [0] * h, [0] * h + coeff)
            )
            check(
                norm_sq(filtered) >= mismatches * min(v for v in coeff if v) ** 2,
                'lag support',
            )
            corr = [
                sum(v * w for v, w in zip(filtered, filtered[j:]))
                for j in range(len(filtered))
            ]
            square = [Q(0)] * (2 * len(filtered) - 1)
            for i, v in enumerate(filtered):
                for j, w in enumerate(filtered):
                    square[i + j] += v * w
            check(norm_sq(square) == 2 * norm_sq(corr) - corr[0] ** 2, 'fourth moment')
        weighted = lower = budget = Q(0)
        for j in (2, 3, 4):
            n = 1 << (1 << j)
            radius = Q(2 * n - 1, 2 * n)
            charge = Q(1, (1 << j) * j * j)
            radial = [v * radius**t for t, v in enumerate(coeff)]
            check(
                radius >= Q(n, n + 1) and norm_sq(radial) <= mass, 'radial contraction'
            )
            check(2 * (1 + (n - 1) * (radius - 1)) >= 1, 'Bernoulli lower bound')
            weighted += charge * norm_sq(radial)
            lower += charge * arc_minorant(radial, 4)
            budget += charge
        check(
            0 < lower <= weighted <= budget * mass and budget < Q(1, 8),
            'half-circle Carleson certificate',
        )
        value = arc_minorant(coeff, 4)
        check(0 < value <= mass, 'half-circle lower bound')
        minimum = value if minimum is None else min(minimum, value)
        checks += 1
    check(checks == 10 and minimum > Q(52652, 10**6), 'ten arc lower bounds')
    count = 0
    for law in (-1, 3, 6, 12, 24, 72, 217):
        if law == 217:
            x = 217
        else:
            mod = 2 if law < 0 else 2 * (law & -law)
            x = next(y for y in range(301, 701, 2) if (y + 1) % mod == 0 and y % 3)
        coeff = []
        value = Q(1)
        for i in range(48):
            coeff.append(value)
            value *= loss(x)
            if law == 217 and i % 2 == 0:
                coeff.append(Q(0))
                y = step(x)[0]
                x = next(y + d for d in range(6, 49, 6) if (y + d) % 16 == 11)
            elif law == 217:
                x = step(x)[0]
            else:
                y = shortcut_step(x)
                x = y if (y + 1) % mod == 0 else y + law
        check(norm_sq(difference(coeff, 3)) <= 6, 'periodic tail control')
        count += 1

    check(count == 7, 'sample coverage')


def wiener_checks(quick):
    known = {1: [1], 5: [5, 7], 17: [17, 25, 37, 55, 41, 61, 91]}
    lookup = {x: lap for lap in known.values() for x in lap}
    tested = 0
    total_pre = 0
    for start in range(1, 32 if quick else 256, 2):
        x = start
        scale = Q(1)
        readings = []
        first = None
        for n in range(160):
            if x in lookup and first is None:
                first = n
                lap = lookup[x]
                length = len(lap)
                lapgain = prod(Q(3 * v, 3 * v - 1) for v in lap)
            readings.append(scale**2 * Q(1, x**16))
            y, g = step(x, -1)
            scale *= Q(3, 1 << g)
            x = y
        check(
            first is not None and first + 2 * length <= len(readings), 'first entrance'
        )
        initial = readings[first : first + length]
        extension = []
        for n, obs in enumerate(readings):
            k, j = divmod(n - first, length)
            pred = initial[j] * lapgain ** (2 * k)
            extension.append(pred)
            if n >= first:
                check(pred == obs, 'cycle extension exactness')
            if n >= length:
                check(pred == lapgain**2 * extension[n - length], 'recurrence backward')
        check(
            sum(extension[:first]) <= Q(sum(initial), lapgain**2 - 1),
            'summable transient',
        )
        check(
            Q(sum(Q(1, v**14) for v in lap), lapgain**2 - 1) <= 6, 'uniform lap divisor'
        )
        total_pre += first
        tested += 1

    check(
        tested == 16 if quick else (tested == 128 and total_pre == 699),
        'sample coverage',
    )


def record_checks(quick):
    # Compare the integral score 2^(7t) 3^(-8j) without taking a logarithm.
    final = Counter()
    selected = 0
    for p in range(257, 513 if quick else 4353):
        sites = [p]
        counts = [0]
        while sites[-1] > 256 and len(sites) <= 500:
            x = sites[-1]
            counts.append(counts[-1] + x % 2)
            sites.append(shortcut_step(x))
        check(128 < sites[-1] <= 256, 'finite floor entrance')
        top = 0
        for i in range(1, len(sites)):
            if 1 << (7 * (i - top)) > 3 ** (8 * (counts[i] - counts[top])):
                top = i
        y = sites[top]
        final[y] += 1
        for i in range(top):
            width = top - i
            odd = counts[top] - counts[i]
            check(1 << (7 * width) > 3 ** (8 * odd), 'incoming record suffix')
            check(
                0 <= (y << width) - 3**odd * sites[i]
                and 3 * ((y << width) - 3**odd * sites[i]) < (16 << width),
                'affine record interval',
            )
        for i in range(top + 1, len(sites)):
            check(
                1 << (7 * (i - top)) < 3 ** (8 * (counts[i] - counts[top])),
                'no later improvement',
            )
        if p % 17 == 0:
            bits = [z % 2 for z in sites[:top]]
            a = Q(1)
            coeff = []
            for x, bit in zip(sites, bits):
                coeff.append(a * bit)
                if bit:
                    a *= loss(x)
            check(sum(bits) - sum(coeff) <= Q(272, 9 * y - 48), 'record weight loss')
            for lag in (0, 1, 3, 8):
                raw = sum(v * w for v, w in zip(bits, bits[lag:]))
                marked = sum(v * w for v, w in zip(coeff, coeff[lag:]))
                check(
                    0 <= raw - marked <= 2 * (sum(bits) - sum(coeff)), 'lag stability'
                )
            selected += 1
    for n in range(1, 6 if quick else 11):
        totals = Counter()
        for p in range(1 << n, 2 << n):
            x = p
            bits = []
            for _ in range(n):
                bits.append(x % 2)
                x = shortcut_step(x)
            for j in range(n):
                totals[j] += sum(a * b for a, b in zip(bits, bits[j:]))
        check(totals[0] * 2 == n * (1 << n), 'fair mass')
        check(
            all(4 * totals[j] == (n - j) * (1 << n) for j in range(1, n)),
            'fair correlations',
        )

    check(
        sum(final.values()) == 256
        if quick
        else (sum(final.values()) == 4096 and len(final) == 349 and selected == 241),
        'sample coverage',
    )


def taper_checks(quick):
    for n in range(1, 9 if quick else 65):
        taper = [Q(max(0, min(i - 9 * n, n, 41 * n - i)), n) for i in range(41 * n + 1)]
        check(
            sum(abs(v) for v in difference(difference(taper, 1), 1)) == Q(4, n),
            'taper second differences',
        )
        check(all(v == 1 for v in taper[10 * n : 40 * n + 1]), 'plateau')
        for period in (1, 3):
            masked = [v if i % period == 0 else Q(0) for i, v in enumerate(taper)]
            check(
                sum(abs(v) for v in difference(difference(masked, period), period))
                <= Q(4 * period, n),
                'periodic taper decay',
            )


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    if args.quick:
        print('Quick mode reduces grid, record, parity, taper and expansion samples.')
    for name, run in (
        ('Circuit, ray and trap controls', controls),
        ('Two-port feedback, edited paths and switches', edits_and_pins),
        ('Equal open determinants and distinct exit ranks', band_pair),
        (
            'Parity words, grid bounds and compressed rows',
            lambda: arithmetic_checks(args.quick),
        ),
        ('Half-circle minorants, lags and periodic tails', circle_checks),
        (
            'Record cuts, prefix losses and fair octaves',
            lambda: record_checks(args.quick),
        ),
        ('Second differences of the taper', lambda: taper_checks(args.quick)),
        ('First hits through 20000 and both cyclic inverses', pole_tests),
        ('Backward periodic expansion', lambda: wiener_checks(args.quick)),
        ('Signed lifts, masks and normalized residues', spectral_checks),
    ):
        try:
            run()
        except RuntimeError as exc:
            checker.check(name, False, str(exc))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
