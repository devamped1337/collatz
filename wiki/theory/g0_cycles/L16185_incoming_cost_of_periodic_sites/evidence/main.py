"""Check the incoming costs and the two periodic excess bounds.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L16185_incoming_cost_of_periodic_sites/evidence/main.py

Use the repository harness and local arithmetic helper with integers and
fractions. Allow tens of minutes for unit descent below 417942208512,
the clocks through octave 500 and both tail estimates. With --quick
check descent below 2^24 and sample the clocks. Both modes include the
seven controls and edited chains. The infinite reductions are analytic.
"""

import sys
from bisect import bisect_left
from collections import Counter
from fractions import Fraction as F
from math import comb, isqrt
from pathlib import Path

from tools import Checker, evidence_parser

helpers = Path(__file__).resolve().parent.joinpath('util')
sys.path.insert(0, str(helpers))
from clock_arithmetic import DEPTH, M, Q, START, check, logs


def step(x):
    return (3 * x + 1) >> 1 if x & 1 else x >> 1


def controls(chk):
    # Check the odd return words before testing the edited rules.
    for title, a, c, examples in (
        ('minus', 3, -1, ((1, '1'), (5, '12'), (17, '1112114'))),
        ('plus5', 3, 5, ((19, '113'), (1, '3'))),
        ('plus7', 3, 7, ((5, '13'), (7, '2'))),
        ('rational', 3, 1, ((F(1, 17), '25'), (F(19, 5), '113'))),
        ('five', 5, 1, ((1, '14'), (13, '115'), (17, '133'))),
        ('native', 3, 1, ((1, '2'),)),
    ):
        for start, gaps in examples:
            x = F(start)
            seen = set()
            S = 0
            errors = set()
            for char in gaps:
                check(
                    x > 0 and x.numerator & 1 and x.denominator & 1 and x not in seen,
                    'odd cycle',
                )
                seen.add(x)
                y = a * x + c
                g = (y.numerator & -y.numerator).bit_length() - 1
                check(g == int(char), 'gaps')
                S += g
                errors.add(y - 3 * x - 1)
                x = y * F(1, 1 << g)
            check(x == start, 'return')
            p = len(gaps)
            D = (1 << S) - 3**p
            check((D < 0) == (c < 0), 'sign')
            check(
                (errors == {0} and all(v.denominator == 1 for v in seen))
                == (title == 'native'),
                'native test',
            )
            if start == 1 and c == 5:
                check(1 << S > 2 * 3**p, 'non-ceiling control')
            chk.check(f'{title} at {start} with gaps {gaps}', len(seen) == p)
    x = 7
    seen = set()
    for _ in range(513):
        check(x not in seen, 'finite 5x+1 trace')
        seen.add(x)
        x = (5 * x + 1) >> 1 if x & 1 else x >> 1
    chk.check('multiplier five from 7', len(seen) == 513)
    check(
        step(step(step(445))) == 167
        and (167 + 1) // 2 - 1 == 83
        and (83 + 1) // 2 - 1 == 41,
        '445 successors',
    )
    for v, y, err in ((668, 167, -2), (664, 83, -8), (656, 41, -24)):
        x = 445
        lap = []
        errors = []
        for _ in range(27):
            lap.append(x)
            z = v if x == 445 else 250 if x == 167 else step(x)
            if z != step(x):
                errors.append(2 * (z - step(x)))
            x = z
        check(
            x == 445 and len(set(lap)) == 27 and next(t for t in lap[1:] if t & 1) == y,
            'relaxed return',
        )
        check(sum(t & 1 for t in lap) == 17 and errors == [err], 'relaxed totals')
        chk.check(f'445 via {y}', sum(errors) == err)
    trap = 10**12 + 3

    def tamper(x):
        return trap if x == trap else step(x)

    check(
        tamper(27) == 41
        and tamper(trap) == trap
        and 2 * trap - 3 * trap - 1 == -trap - 1,
        'trap',
    )
    x = trap
    for _ in range(162):
        check(x != 1, 'early trap return')
        x = step(x)
    check(x == 1, 'native trap trace')
    chk.check('edited fixed point', step(trap) != trap)
    links = chains = edits = 0
    for q in [-1] + [w << s for s in range(9) for w in (3, 9, 15, 75)]:
        s = (q & -q).bit_length() - 1
        m = 2 << s
        if q > 0:
            for x in (5, 7, 11, 13, 17, 23):
                hits = 0
                for k in range(m):
                    y = step(x) + k * q
                    for _ in range(s):
                        y = step(y)
                    hits += (y + 1) % m == 0
                check(hits == 1, 'edited link')
                links += 1
        x = m * 1001 - 1
        if x % 3 == 0:
            x += 2 * m
        start_edits = edits
        for _ in range(128):
            check(x % 3 and (x + 1) % m == 0, 'edited readiness')
            z = step(x)
            y = z + q * (((x + 1) // m) & 1)
            check(y % 3 and (y + 1) % m == 0 and 3 * y >= 4 * x, 'edited growth')
            check((y - z) % q == 0 and 2 * y - 3 * x - 1 in (0, 2 * q), 'edited edits')
            edits += y != z
            x = y
        check(edits > start_edits, 'unchanged edited tail')
        chains += 1
    chk.check('edited chains', (links, chains, edits) == (216, 37, 2267))


def ceil(a, b):
    return -(-a // b)


def table(k):
    rows = [(1, 0)]
    for _ in range(k):
        new = []
        for h in (0, 1):
            for a, v in rows:
                z = v + h * a
                new.append((3 * a, (3 * z + 1) >> 1) if z & 1 else (a, z >> 1))
        rows = new
    return rows


def prefix(k):
    live = [(1, 0, 0)]
    for t in range(1, k + 1):
        new = []
        for a, b, v in live:
            for u in range(2):
                z = v + u * a
                c, w = (3 * a, (3 * z + 1) >> 1) if z & 1 else (a, z >> 1)
                if c > 1 << t:
                    new.append((c, b + (u << (t - 1)), w))
        live = new
    return live


def suffix(k, h, a):
    rows = [(1, 0, True)]
    for i in range(1, h + 1):
        new = []
        for u in (0, 1):
            for r, v, alive in rows:
                z = v + u * r
                c, w = (3 * r, (3 * z + 1) >> 1) if z & 1 else (r, z >> 1)
                new.append((c, w, alive and a * c > 1 << (k + i)))
        rows = new
    return rows


def sieve(chk, quick):
    base = 1 << 16
    k, h = 24, 17
    for t in range(1, k + h + 1):
        for j in range(t + 1):
            if 3**j < 1 << t:
                check((3 * base + 1) ** j < (base**j) << t, 'first drop')
    for start in range(3, base, 2):
        x = step(start)
        for _ in range(1000):
            if x < start:
                break
            x = step(x)
        check(x < start, 'small starts')
    allowed = [
        i
        for i in range(27)
        if i % 3
        and ((2 * i - 1) % 3 or (2 * i - 1) % 9 == 0)
        and ((8 * i - 5) % 9 or (8 * i - 5) % 27 == 0)
    ]
    check(allowed == [1, 4, 5, 7, 10, 14, 16, 19, 23, 25], 'inverse classes')
    limit = 1 << k if quick else M
    width = ceil(limit, 1 << k)
    block = 1 << h
    check(width <= block and width << k >= limit, 'coverage')
    first = sorted(prefix(k))
    more = table(14)
    mask = (1 << 14) - 1
    count = 0
    tested = 0
    padded = 0
    prev = 0
    for a, b, v in first:
        if a != prev:
            prev = a
            inv = pow(a, -1, block)
            rows = suffix(k, h, a)
            opts = [[] for _ in range(27)]
            for m in range(block + width):
                q, z = divmod(m * a, block)
                r, s, live = rows[z]
                if live:
                    for i in allowed:
                        opts[(i - (m << k)) % 27].append((m, m << k, r, s + q * r))
        # Translate the high input coordinate so that the suffix uses m*a.
        shift = (v * inv) % block
        y = (v - a * shift) >> h
        lo = b - (shift << k)
        arr = opts[lo % 27]
        left = bisect_left(arr, (shift,))
        right = bisect_left(arr, (shift + width,))
        count += right - left
        # The padding is shorter than the spacing between consecutive lifts.
        if left < right and arr[right - 1][1] + lo >= limit:
            padded += 1
        for _, x0, r, s in arr[left:right]:
            x = x0 + lo
            if x < base:
                continue
            tested += 1
            z = s + r * y
            if z >= x:
                fuel = 128
                while z >= x:
                    c, d = more[z & mask]
                    z = d + c * (z >> 14)
                    fuel -= 1
                    if not fuel:
                        raise RuntimeError('jump limit')

    chk.check('prefix triples', len(first) == 286581)
    chk.check('small survivors', count - tested == 135 and tested > 0)
    if not quick:
        chk.check('padded descent', (count, tested) == (901450212, 901450077))
        chk.check('starts beyond the cutoff', padded == 25450)


def arithmetic(chk):
    ln2_lo, ln2_hi = logs(3)
    a, b = logs(2)
    check(ln2_lo > F(693147, 10**6) and ln2_hi < F(693148, 10**6), 'log 2')
    check(
        176251 * ln2_hi < 111202 * a and 79335 * (b + F(1, 3 * M)) < 125743 * ln2_lo,
        'Farey bounds',
    )
    check(125743 * 111202 - 176251 * 79335 == 1, 'neighbors')
    chk.check('period floors', 111202 + 79335 == 190537 and 176251 + 125743 == 301994)


K = 5
R = 1 << K
END = 109
W = 10**7
RHO = 10**6


def backward():
    # Dyadic Bellman iteration for an incoming odd path.
    h = [0, 1, 1]
    for length in range(1, DEPTH + 1):
        m = len(h)
        f = [0] * (3 * m)
        for y in range(1, 3 * m):
            if y % 3 == 0:
                continue
            first = 1 if y % 3 == 2 else 2
            f[y] = (1 << (12 * length)) + 3 * max(
                h[(((y << g) - 1) // 3) % m] << (12 - g) for g in range(first, 13, 2)
            )
        if length == DEPTH:
            break
        h = f
    scale = 1 << (12 * DEPTH)
    check(2 * 3**DEPTH < 200 << DEPTH and 3 * 200 * 16 < 3 << 13, 'inverse tail')
    check(200 * W < 2 * M and len(f) == Q, 'inverse correction')
    scores = [
        ceil(W * (f[i] - (h[i % m] << 12)), scale) + 1 if i % 3 else 0 for i in range(Q)
    ]
    check(min(scores) >= 0 and max(scores) <= W * 87, 'weights')
    check(sum(scores) == 644704528736, 'score sum')
    check(len(set(scores)) == 39 and max(scores) == 864975587, 'score levels')
    return scores


def root(n):
    return isqrt(n - 1) + 1 if n else 0


def hist(points, b, D):
    # Secant price with denominator b*(b+D)*Q. At each new cut
    # only one point moves. Indices use unwrapped coordinates.
    A = (b + D) * Q
    c = [0] * R
    p = [0] * R
    for t in points:
        i = t & (R - 1)
        c[i] += 1
        p[i] += A - D * t
    size = len(points)
    total = sum(p)
    cc = sum(x * x for x in c)
    pp = sum(x * x for x in p)
    pc = sum(x * y for x, y in zip(c, p))
    mass = var = 0
    for t in points:
        offset = D * t
        price = total + size * offset
        if price > mass:
            mass = price
        err = R * (pp + offset * (2 * pc + offset * cc)) - price * price
        if err > var:
            var = err
        i = t & (R - 1)
        a = A - offset
        c[i] -= 1
        p[i] -= a
        cc -= 2 * c[i] + 1
        pp -= a * (2 * p[i] + a)
        pc -= p[i] + a * (c[i] + 1)
        i = (t + Q) & (R - 1)
        a -= D * Q
        cc += 2 * c[i] + 1
        pp += a * (2 * p[i] + a)
        pc += p[i] + a * (c[i] + 1)
        c[i] += 1
        p[i] += a
        total -= D * Q
    return mass, root(var)


def envelopes(n, d, scores):
    groups = {}
    slope = pow(2, n + d, Q)
    x = 0
    for t in range(Q):
        v = scores[x]
        if v:
            groups.setdefault(v, []).append(t)
        x += slope
        if x >= Q:
            x -= Q
    b, D = 3 + d, 1 << d
    return [(v, *hist(points, b, D)) for v, points in sorted(groups.items())]


def debit(n, j, d, u, w):
    return (w * RHO * (3**u + 2 * d) << n) // ((RHO + 1) * 3**j)


def continuation(d):
    opts = []
    for u in range(1 + d):
        for i in range(K - d + 1):
            opts.append((i + u, u, comb(K - d, i)))
    check(sum(m for i, u, m in opts) == R, 'lookahead cardinality')
    return opts


def rows(n, d, w):
    length = n + d
    early = length - 7
    states = {(1, 0): 1}
    for t in range(2, length + 1):
        nxt = {}
        threshold = 3 * RHO << t
        limit = (RHO + 1) * (4 + 2 * d) << (n - START)
        low = 0
        while limit < threshold:
            low += 1
            limit *= 3
        for (j, cost), count in states.items():
            for bit in (0, 1):
                a = j + bit
                if a < low:
                    continue
                z = cost
                if t == early:
                    z += debit(t - d, a, d, d * bit, w[0])
                if t == length:
                    z += debit(n, a, d, d * bit, w[1])
                if z <= W * 87:
                    nxt[a, z] = nxt.get((a, z), 0) + count
        states = nxt
    return states


def rewards(n, d, e, w):
    opts = continuation(d)
    b, D = 3 + d, 1 << d
    ans = 0
    for (j, cost), count in rows(n, d, w).items():
        extra = [(cost + debit(n + K, j + i, d, u, w[2]), m) for i, u, m in opts]
        least = min(v for v, m in extra)
        for score, mass, err in e:
            if score <= least:
                continue
            total = square = 0
            for v, m in extra:
                if v < score:
                    a = score - v
                    total += m * a
                    square += m * a * a
            z = mass * total + err * root(R * square - total * total)
            ans += count * min(z, mass * R * (score - least))
    return ceil(ans * 10**18, (R * b * (b + D) * Q * Q) << n)


def far(n, d, levels, w):
    b = 3 + d
    t = n + d - 7
    ans = 0
    for j in range(1, t + 1):
        for u in range(1 + d):
            if j <= u:
                continue
            m = comb(t - 1 - d, j - 1 - u)
            if not m:
                continue
            part = debit(n - 7, j, d, u, w[0])
            if part >= W * 87:
                continue
            for v in range(1 + d):
                for i in range(8 - d):
                    a = j + v + i
                    cost = part + debit(n, a, d, v, w[1])
                    if n >= END + K + 1:
                        cost += debit(n, a, d, v, w[2])
                    else:
                        s = END + K + 1
                        cost += debit(s, a + s - n - d, 0, 0, w[2])
                    if cost >= W * 87:
                        continue
                    gain = sum(c * (r - cost) for r, c in levels if r > cost)
                    ans += m * comb(7 - d, i) * gain
    return ceil(ans * 10**18, (b * Q) << n)


def certificate(chk, quick):
    w = (245000, 480000, 1530000)
    net = W - ceil(400001 * sum(w), 300000)
    check(net > 0 and w[1] * 45**2 > W * 87, 'net')
    check((3 * M + 1) ** 501 * RHO < (3 * M) ** 501 * (RHO + 1), 'drift')
    check(3 * (2 - F(2 * M, 3 * M + 1)) < F(400001, 100000), 'net ratio')
    check(1732052**2 * M > (3 * M + 1) * 10**12 and 1414213**2 < 2 * 10**12, 'roots')
    check(2732052 * 1000 < 966 * 2 * 1414213, 'tilt')
    chk.check('net charge', net == 6993325)
    scores = backward()
    levels = sorted(Counter(scores).items())
    vals = []
    for n in range(START, START + 1 if quick else END + 1):
        s = 0
        for d in (0, 1):
            e = envelopes(n, d, scores)
            if n == START:
                sample = ((778888351, 210770902), (1118919232, 316235720))
                chk.check(f'price at {n} for offset {d}', e[-4] == (108121950, *sample[d]))
            s += rewards(n, d, e, w)
        vals.append(s)
    for n in ((110, 115, 500) if quick else range(END + 1, 501)):
        vals.append(sum(far(n, d, levels, w) for d in (0, 1)))
    tail = ceil(10**18 * sum(scores) * 45 * 966**501, Q * 34 * 1000**500)
    chk.check('geometric tail', ceil(tail, 2079441 * net) == 3285106)
    if quick:
        chk.check('partial charges', 0 < sum(vals) < 148681124878 * 2079441 * net)
        return
    bins = [
        sum(vals[:20]),
        sum(vals[20 : END + 1 - START]),
        sum(vals[END + 1 - START :]),
        tail,
    ]
    rounded = [ceil(v, 2079441 * net) for v in bins]
    chk.check('charges in trillionths', rounded == [78231442594, 64756022787, 5690374391, 3285106])
    chk.check('total charge', sum(rounded) == 148681124878)
    supplement(chk, w, net, sum(scores), rounded)


def supplement(chk, w, net, total, rounded):
    ratio = F(3 * M + 1, 2 * M)
    check(1 + 2 * ratio * (F(3, 2)**11 - 1) < 260, 'incoming power')
    check(2**49 > F(1972, 1000)**50 and ratio**49 * F(672, 1000)**50 < 1, 'lap powers')
    check(1 + F(328, 972) < F(1338, 1000), 'all-site factor')
    check(260 * 894**50 < 1000**50, 'incoming discount')
    caps = (1178, 1162, 1136)
    for debit_weight, cap in zip(w, caps):
        check(87 * W * 1000**50 < debit_weight * cap**50, 'powered debit')
    debit_sum = sum(a * b for a, b in zip(w, caps))
    lower = F(894, 1000) - F(1338 * debit_sum, 10**6 * W)
    chk.check('powered net', lower == F(54820059, 10**8) > F(548, 1000))
    check(10 * net < 7 * W and 2079441 * 6 * Q < 10**6 << 23, 'octave conversion')
    check(1000 * total < 122 * Q * W, 'mean score')
    roots = (931, 658, 466, 329, 233, 165, 117)
    charges = (28, 100, 197, 267, 271, 199, 70)
    for g, (k, b) in enumerate(zip(roots, charges), 11):
        u = F(3**11, 1 << g) + F(2, W)
        check(k * k > 10000 * u, 'root cap')
        check(200 * comb(g - 1, 10) * u * (k - 100) <= Q * b, 'group excess')
    check(F(3**11, 1 << 18) + F(2, W) < 1, 'remaining scores')
    chk.check('score moment', 1220 + sum(charges) == 2352 < 2360)
    check(w[1] + w[2] == W * F(201, 1000), 'paired clocks')
    check(F(86, 100)**2 * 27 * F(201, 1000) > 4, 'power comparison')
    check(2 * ratio < F(635, 365)**2, 'first bit')
    factor = F(860 * 236 * 635 * W, 1000 * 2079441 * net)
    check(factor < F(89, 1000), 'weighted tail factor')
    rho, f = F(966, 1000), F(1014, 1000)
    extra = F(89, 1000) * rho**178 * (f - 1) * F(1, (1 - rho) * (1 - rho * f))
    check(f**50 > 2 and rho * f < 1 and extra < F(3791, 10**6), 'tail increments')
    groups = (rounded[0], rounded[1], sum(rounded[2:]))
    value = 0
    for charge, end, limit, price in zip(groups, (37, 109, 177), (78232, 64757, 5694),
                                         (2298, 6234, 16000)):
        check(charge < limit * 10**6 and F(price, 1000)**50 >= 1 << (end + 23), 'group')
        value += F(price * (limit + (3791 if end == 177 else 0)), 10**9)
    chk.check('power sum', value * F(700, 548) == F(2573312959, 2740000000) < F(94, 100))


def main() -> int:
    args = evidence_parser(__doc__ or 'Periodic site checks').parse_args()
    chk = Checker()
    controls(chk)
    arithmetic(chk)
    sieve(chk, args.quick)
    certificate(chk, args.quick)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
