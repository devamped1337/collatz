"""Check the reflected pole certificates and two descent floors.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16179_poles_from_reflected_cycles/evidence/main.py

Allow a few minutes for both signs below 2^30. The --quick run uses 2^23
instead and takes seconds. Both modes check the seven control families,
edited rays, switches, exit columns, first hits through 20000, the cyclic
inverses and all 665 anchors. The shorter run cannot certify the full disk.
No computation establishes meromorphic continuation or cycle completeness.
Use Python integers and fractions, the repository harness, odd_paths.py and
scripts/collatz_controls.py. No external data files are required.
"""

from __future__ import annotations

import sys
from collections import Counter
from fractions import Fraction as Q
from math import prod
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent.joinpath('util')))
from odd_paths import check, loss, norm_sq, oracle, read_path, step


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
    oracle.verify_oracle()
    a, b = oracle.L526_CONTROLS, oracle.L529_CONTROLS
    five = b['5x+1_cycles_and_escape_candidate']
    specs = a['3x-1_cycles'] + [a['3x+5_cycle'], a['3x+7_cycle_mod6_match']]
    specs += a['Q_gt_1_cycles'] + five['cycles']
    lengths = []
    for case in specs:
        p = case['start']
        x, den = p.numerator, p.denominator
        edges = []
        for gap in case['expected_gaps']:
            if den > 1:
                z, g = oracle.rational_syracuse_step(Q(x, den))
                y = z.numerator
                check(
                    z.denominator == den and (y, g) == oracle.syracuse_step(x, 3, den),
                    'rational lattice',
                )
            else:
                y, g = oracle.syracuse_step(x, case['a'], case['c'])
            check(gap == g, 'gap record')
            edges.append((x, y, g))
            x = y
        check(len(edges) == case['expected_period'] and x == p.numerator, 'lap return')
        lap(edges)
        lengths.append(sum(e[2] for e in edges))
    check(lengths == [1, 3, 11, 5, 4, 7, 5, 5, 7, 7], 'ten durations')
    x = five['empirical_escape_start']
    steps = []
    for _ in range(200):
        y, g = oracle.syracuse_step(x, 5, 1)
        check(y > 0 and y % 2 and y << g == 5 * x + 1, 'finite five')
        steps.append((x, y, g))
        x = y
    arm(steps, True)
    spec = b['445_positive_gap_scc']
    p = spec['anchor']
    check(step(p) == (spec['native_successor'], 3), 'native 445')
    arcs = set()
    for y, g in zip(spec['relaxed_successors'][1:], [4, 5]):
        path = [(p, y, g)]
        while y != p and len(path) < 18:
            v, h = step(y)
            path.append((y, v, h))
            y = v
        check(
            len(path) == spec['loop_odd_steps']
            and sum(e[2] - 1 for e in path) == spec['loop_delta_E'],
            'relaxed laps',
        )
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
    m = b['one_point_tampered_T_M']['example_M']
    check(oracle.tampered_step(m) == m, 'trap')
    track = [m]
    while len(track) < 78:
        x = track[-1]
        check(step(x) == oracle.syracuse_step(x), 'native M')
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
    return lengths, len(steps), len(sites), len(arcs)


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
                t = oracle.shortcut_step(x)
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
    # Restore the congruence after a fixed number of native shortcuts.
    links = 0
    for inc in (6, 12, 24, 72):
        s = (inc & -inc).bit_length() - 1
        for x in range(501, 701, 2):
            if not x % 3:
                continue
            mod = 2 << s
            t = oracle.shortcut_step(x)

            def followed(y):
                for _ in range(s):
                    y = oracle.shortcut_step(y)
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
    return samples, count, changes, links, comparisons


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
                t = oracle.shortcut_step(x)
                y = t if t % 2 else t + inc
                check(3 * y >= 4 * x and y % 2 and y % 3, 'band ray')
                high[x] = y, 1
                x = y
            t = oracle.shortcut_step(p)
            even = t + inc if t % 2 else t
            lowbit = even & -even
            below[p] = even // lowbit, lowbit.bit_length()
        if inc == -1:
            # Only the signed successors on the launched rays are injective.
            check(len({y for y, _ in high.values()}) == len(high), 'signed ray images')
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
    return len(band), len(pins)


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
    certificates = {}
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
        row = [Q(value, scale) for value in lower]
        mat = {i: {j: row[(i - j) % L] for j in range(L)} for i in range(L)}
        inv = solve(mat, {0: 1})[1]
        norm = sum(abs(v) for v in inv.values())
        error = Q(4 * m * m, limit) + Q(len(data[m]), scale) + Q(110 * 8 * m * m, lo)
        check(norm < 3 and norm * error < Q(1, 5), 'all phases survive')
        check(4 * sum(Q(m, x) ** 14 for x in sites[1:]) < 1, 'no terminal cancellation')
        certificates[m] = (lo, lower)
    return certificates


def floor_sieve(sign, bits):
    # On r mod 2^k, T^k equals a + 3^j h at x=r+2^k h.
    width = 16
    mod = 1 << width
    mask = mod - 1
    jump = []
    for r in range(mod):
        a, power = r, 1
        for _ in range(width):
            if a & 1:
                a = (3 * a + sign) >> 1
                power *= 3
            else:
                a >>= 1
        jump.append((a, power))
    known = (1, 5, 17) if sign < 0 else (1,)
    # Every x<2^15 directly reaches a marked site.
    start = 1 << 15
    for x in range(1, start):
        y = x
        for _ in range(1024):
            if y in known:
                break
            y = oracle.shortcut_step(y, 3, sign)
        check(y in known, 'initial descent')
    # Prune as soon as an entire progression decreases strictly.
    limit = 22
    trials = blocks = longest = 0
    survivors = pruned = skipped = 0
    stack = [(0, 0, 1, 0)]
    end = 1 << bits
    while stack:
        r, a, power, k = stack.pop()
        m = 1 << k
        h = max(0, (start - r + m - 1) // m)
        first = r + h * m
        if power < m and a + h * power < first:
            pruned += len(range(first, end, m))
            continue
        if k == limit:
            survivors += 1
            for x in range(first, end, m):
                if (2 * x - sign) % 3 == 0:
                    skipped += 1
                    continue
                y = a + power * (x >> k)
                trials += 1
                n = 0
                while y >= x and n < 128:
                    low, factor = jump[y & mask]
                    y = low + factor * (y >> width)
                    n += 1
                if y >= x or y < 1:
                    raise RuntimeError('uncertified descent')
                blocks += n
                if n > longest:
                    longest = n
            continue
        for d in (0, 1):
            y = a + power * d
            v = power
            if y & 1:
                y = 3 * y + sign
                v *= 3
            stack.append((r + d * m, y >> 1, v, k + 1))
    check(pruned + skipped + trials == end - start, 'complete floor coverage')
    check(survivors == 93222 and trials > 0 and blocks > 0, 'sieve coverage')
    if bits == 30:
        expected = (15909388, 28469316, 25) if sign < 0 else (15909421, 28467571, 24)
        check((trials, blocks, longest) == expected, 'sieve totals')
    return start - 1 + pruned + skipped + trials


def disk():
    size = 1 << 30
    length = 665
    factor = Q(3 * size - 1, 3 * size - 1 - length)
    numbers = {}
    for j in range(1 - length, length):
        power = Q(3) ** j
        k = power.numerator.bit_length() - power.denominator.bit_length()
        if power < Q(2) ** k:
            k -= 1
        mantissa = power * Q(2) ** (-k)
        check(1 <= mantissa < 2, 'dyadic reduction')
        if j > 0:
            check(mantissa > factor, 'no lower wrap')
        if j < 0:
            check(mantissa * factor < 2, 'no upper wrap')
        numbers[j] = Q(factor if j > 0 else 1, mantissa)
    windows = [sum(numbers[j] for j in range(length))]
    for i in range(1, length):
        windows.append(windows[-1] + numbers[-i] - numbers[length - i])
    peak = max(windows)
    check(peak < length * Q(722, 1000), 'mean reciprocal bound')
    root = (1 - Q(722, 1000 * (3 * size - 1))) ** 2
    check(root > Q(60002, 60003) ** 2 and root > 1 - Q(45, 10**11), 'certified disk')
    check(peak * 10**6 // length == 721739, 'anchor maximum')
    check(root**7 * Q(2187, 2048) ** 2 > 1, 'known poles inside')
    # Check first-hit factorization, then the negative exterior recurrence.
    checks = 0
    for m in (1, 5, 17):
        sites, delay = negative_lap(m)
        ell = len(sites)
        gain = Q(3**ell, 1 << delay) ** 2
        for x in range(1, 256, 2):
            y, slope = x, Q(1)
            for t in range(112):
                if y == m:
                    break
                y, g = step(y, -1)
                slope *= Q(3, 1 << g)
            if y != m:
                continue
            first_weight = slope
            seq = []
            for j in range(3 * ell):
                seq.append(slope**2 * Q(1, y**16))
                y, g = step(y, -1)
                slope *= Q(3, 1 << g)
            for i in range(2 * ell):
                check(seq[i + ell] == gain * seq[i], 'forward and backward periods')
            # Step back over a full lap using the separate edge slopes.
            before = first_weight
            for i in reversed(range(ell)):
                site = sites[i]
                _, delay = step(site, -1)
                before *= Q(1 << delay, 3)
                exterior = -Q(before**2, site**16)
                check(-gain * exterior == seq[i], 'exterior coefficient')
            checks += 1
    check(checks == 128, 'terminal coverage')
    return windows.index(peak), root


def main() -> int:
    """Compare exact finite data and certify the requested descent range."""
    args = evidence_parser(__doc__ or 'Check reflected poles.').parse_args()
    chk = Checker()
    chk.check(
        'Seven control families and finite path from seven',
        controls() == ([1, 3, 11, 5, 4, 7, 5, 5, 7, 7], 200, 19, 20),
    )
    chk.check(
        'Native responses, ready rays, links and switches',
        edits_and_pins() == (24, 18, 622, 229, 42),
    )
    chk.check('Launched band and independent signed exits', band_pair() == (38, 9))
    chk.check(
        'Lower radii and cyclic masses at scale 10^12',
        pole_tests()
        == {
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
        },
    )
    bits = 23 if args.quick else 30
    for sign in (-1, 1):
        chk.check(
            f'Offset {sign}, positive starts below 2^{bits}',
            floor_sieve(sign, bits) == (1 << bits) - 1,
        )
    chk.check(
        'Maximum anchor and radius at the 2^30 floor',
        disk() == (664, Q(2594073382591930565349321, 2594073383754792960250000)),
    )
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
