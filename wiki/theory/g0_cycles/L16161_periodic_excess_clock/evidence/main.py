"""Check L16161 with Python integers and rational enclosures.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L16161_periodic_excess_clock/evidence/main.py

Uses the repository harness and the clock arithmetic module in L16161.
Allow several minutes for descent below 3 times 2^33 and the complete
octave sums. Check seven control groups, edited growing chains, the
period floor, sliding histograms and the geometric tail. Use --quick
for descent below 2^22 and selected charges. The reduction to cycles
of arbitrary length is analytic.
"""

import sys
from bisect import bisect_left
from fractions import Fraction as F
from math import comb, isqrt
from pathlib import Path

from tools import Checker, evidence_parser

helpers = Path(__file__).resolve().parent.joinpath('util')
sys.path.insert(0, str(helpers))
from clock_arithmetic import check, logs


M = 3 << 33


def step(x):
    return (3 * x + 1) >> 1 if x & 1 else x >> 1


def controls(chk):
    # Read the odd-to-odd durations from left to right.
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
            chk.check(f'{title} return from {start}', x == start)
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
    x = 7
    seen = set()
    for _ in range(513):
        check(x not in seen, 'finite 5x+1 trace')
        seen.add(x)
        x = (5 * x + 1) >> 1 if x & 1 else x >> 1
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
                check(hits == 1, 'chain link')
                links += 1
        x = m * 1001 - 1
        if x % 3 == 0:
            x += 2 * m
        start_edits = edits
        for _ in range(128):
            check(x % 3 and (x + 1) % m == 0, 'chain readiness')
            z = step(x)
            y = z + q * (((x + 1) // m) & 1)
            check(y % 3 and (y + 1) % m == 0 and 3 * y >= 4 * x, 'chain growth')
            check((y - z) % q == 0 and 2 * y - 3 * x - 1 in (0, 2 * q), 'chain edits')
            edits += y != z
            x = y
        check(edits > start_edits, 'unchanged chain tail')
        chains += 1
    chk.check('edited links and segments', (links, chains, edits) == (216, 37, 2267))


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
    k, h = 22, 15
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
    allowed = [i for i in range(9) if (2 * i - 1) % 3 and (8 * i - 5) % 9]
    check(allowed == [0, 1, 3, 6, 7], 'inverse classes')
    limit = 1 << k if quick else M
    width = limit >> k
    block = 1 << h
    check(width <= block and width << k == limit, 'coverage')
    first = sorted(prefix(k))
    more = table(14)
    mask = (1 << 14) - 1
    count = 0
    tested = 0
    prev = 0
    for a, b, v in first:
        if a != prev:
            prev = a
            inv = pow(a, -1, block)
            rows = suffix(k, h, a)
            opts = [[] for _ in range(9)]
            for m in range(block + width):
                q, z = divmod(m * a, block)
                r, s, live = rows[z]
                if live:
                    for i in allowed:
                        opts[(i - (m << k)) % 9].append((m, m << k, r, s + q * r))
        # Translate the high input coordinate so that the suffix uses m*a.
        shift = (v * inv) % block
        y = (v - a * shift) >> h
        lo = b - (shift << k)
        arr = opts[lo % 9]
        left = bisect_left(arr, (shift,))
        right = bisect_left(arr, (shift + width,))
        count += right - left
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
    chk.check('surviving prefixes through date 22', len(first) == 93222)
    chk.check(f'descent below {limit}', tested > 0 and count - tested == 244)
    if not quick:
        chk.check('joint census', (count, tested) == (100770807, 100770563))


def arithmetic():
    ln2_lo, ln2_hi = logs(3)
    a, b = logs(2)
    check(ln2_lo > F(693147, 10**6) and ln2_hi < F(694, 1000), 'log 2')
    check(
        176251 * ln2_hi < 111202 * a and 79335 * (b + F(1, 3 * M)) < 125743 * ln2_lo,
        'Farey bounds',
    )
    check(125743 * 111202 - 176251 * 79335 == 1, 'neighbors')


L = 20
K = 9
R = 1 << K
START = 33
END = 145
UNIT = 10**8


def ceil(a, b):
    return -(-a // b)


def prefixes():
    grouped = [[] for _ in range(L + 1)]
    for u in range(1, 1 << L, 2):
        v = u
        p = 1
        a = 0
        num = den = 1
        for i in range(1, L + 1):
            if v & 1:
                p *= 3
                a += 1
            v = step(v)
            if den << i > num * p:
                num, den = 1 << i, p
        check(v < p, 'low endpoint')
        grouped[a].append((v - p * (u % 3), num, den))
    return grouped


def envelope(points, A, parts):
    width = A // parts
    h = [0] * R
    mask = R - 1
    count = sq = maxcount = err = 0
    points = [t - 3 * A for t in points[bisect_left(points, 3 * A - width) :]] + points
    i = 0
    for t in points:
        while points[i] <= t - width:
            r = points[i] & mask
            sq += 1 - 2 * h[r]
            h[r] -= 1
            count -= 1
            i += 1
        r = t & mask
        sq += 1 + 2 * h[r]
        h[r] += 1
        count += 1
        if t >= 0:
            if count > maxcount:
                maxcount = count
            q = R * sq - count * count
            if q > err:
                err = q
    return maxcount, err


def statistics(octaves):
    pre = prefixes()
    stats = {}
    for n in octaves:
        for d in (0, 1):
            s = n + d - L
            for a in range(10, L + 1):
                bound = (4 + 2 * d) << (n - START)
                key = n + d, a, min(0, n - START - L)
                if key in stats:
                    continue
                A = 3**a
                P = 3 * A
                inv = pow(1 << s, -1, P)
                points = []
                for v, num, den in pre[a]:
                    if 3 * num * 1000000 <= den * 1000001 * bound:
                        t = v * inv % P
                        points.append((t + A) % P)
                        points.append((t + 2 * A) % P)
                if points:
                    points.sort()
                    stats[key] = (envelope(points, A, 1), envelope(points, A, 9))
    return stats


def suffix_types(d):
    types = []
    for i in range(K + 1):
        for last in range(d + 1):
            count = comb(K - d, i - last) if i >= last else 0
            if count:
                types.append((i, last, count))
    check(sum(t[-1] for t in types) == R, 'total')
    return types


def ceilroot(n):
    return isqrt(n - 1) + 1 if n else 0


def price_bound(d, pair):
    b = 3 + d
    D = 1 << d
    low = ceil(9 * UNIT * 8192, (9 * b + 8 * D) * 8192 - 9)
    rest = sum(
        ceil(9 * UNIT * 8192, (9 * b + i * D) * 8192 - 9) - low for i in range(8)
    )
    (m, u), (p, v) = pair
    return low * m + rest * p, low * ceilroot(u) + rest * ceilroot(v)


def debit(t, j, d, v, w):
    return (w * 1000000 * (3**v + 2 * d) << t) // (1000001 * 3**j)


def middle_words(n, d, a, cost, w):
    base = 3 + d + (1 << d)
    stop = n + d
    at = stop - 9
    first = {(a, cost): 1}
    for t in range(L + 1, stop + 1):
        nxt = {}
        for (j, z), mult in first.items():
            for bit in (0, 1):
                k = j + bit
                if (3 * 1000000 << t) > ((1000001 * base * 3**k) << (n - START)):
                    continue
                r = z
                if t == at:
                    r += debit(t - d, k, d, d * bit, w[1])
                if t == stop:
                    r += debit(n, k, d, d * bit, w[2])
                if r < 100000:
                    nxt[k, r] = nxt.get((k, r), 0) + mult
        first = nxt
    return first


def row(n, d, stats, w):
    ans = 0
    types = suffix_types(d)
    for a in range(10, L + 1):
        key = n + d, a, min(0, n - START - L)
        if key not in stats:
            continue
        mass, err = price_bound(d, stats[key])
        init = debit(L, a, 0, 0, w[0])
        for (j, v), c in middle_words(n, d, a, init, w).items():
            total = moment = high = 0
            for i, u, m in types:
                val = 100000 - v - debit(n + K, j + i, d, u, w[3])
                if val > 0:
                    total += m * val
                    moment += m * val * val
                    high = max(high, val)
            if total:
                upper = mass * total + err * ceilroot(R * moment - total * total)
                ans += c * min(upper, R * mass * high)
    return ans


def net(w):
    q = 300000 - 400001 * sum(w) // 100000 - 1
    check(q > 0 and debit(L, 9, 0, 0, w[0]) >= 100000 and w[2] >= 2000, 'coefficients')
    return q


def large(n, d, w):
    # Use only the final two counts and the last bit of each part.
    at = n + d - K
    total = 0
    types = suffix_types(d)
    for j in range(1, at + 1):
        if debit(n - K, j, d, 0, w[1]) >= 100000:
            continue
        for u in range(d + 1):
            if j <= u:
                continue
            count = comb(at - 1 - d, j - 1 - u)
            if not count:
                continue
            part = debit(n - K, j, d, u, w[1])
            gain = 0
            for i, v, m in types:
                k = i + j
                cost = part + debit(n, k, d, v, w[2])
                if n < END + 1 + K:
                    e = END + 1 + K
                    cost += debit(e, k + e - n - d, 0, 0, w[3])
                else:
                    cost += debit(n, k, d, v, w[3])
                gain += m * max(0, 100000 - cost)
            total += count * gain
    return total


def certificate(chk, quick):
    w = (3000, 3000, 6100, 14500)
    q = net(w)
    check((3 * M + 1) ** 501 * 1000000 < (3 * M) ** 501 * 1000001, 'drift')
    check(3 * (2 - F(2 * M, 3 * M + 1)) < F(400001, 100000), 'net')
    check(w[2] * 25 > 100000, 'last tilt')
    check(1732052**2 * M > (3 * M + 1) * 10**12 and 1414213**2 < 2 * 10**12, 'roots')
    check(2732052 * 1000 < 966 * 2 * 1414213, 'tilt')
    chk.check('net charge', q == 193599)
    octaves = (50, 80, 145) if quick else range(START, END + 1)
    stats = statistics(octaves)
    for key, full, ninth in (
        ((50, 12, -3), (50608, 18444736), (5701, 2941271)),
        ((80, 13, 0), (33669, 14780864), (3838, 2020464)),
        ((146, 15, 0), (7810, 3489087), (903, 502959)),
    ):
        chk.check(f'window envelopes {key}', stats[key] == (full, ninth))
    if not quick:
        chk.check('nonempty pairs of windows', len(stats) == 1460)
    data = []
    for n in octaves:
        total = sum(row(n, d, stats, w) for d in (0, 1))
        data.append(ceil(total * 3 * 10**18, (2079441 * q * R * UNIT) << n))
    amounts = []
    for n in range(END + 1, 155 if quick else 501):
        t = 4 * large(n, 0, w) + 3 * large(n, 1, w)
        amounts.append(ceil(t * 3 * 10**18, (12 * 2079441 * q) << n))
    top = 10**18 * 1000000 * 966**501
    bottom = 2079441 * q * 34 * 1000**500
    final = ceil(top, bottom)
    chk.check('octaves 146 through 154', sum(amounts[:K]) == 3474250145)
    chk.check('tail from 501', final == 2173761)
    chk.check(
        'uniform strict saving with factor 41 over 10',
        41**2 * w[2] > 100000 * 100 and 41 * top < 50 * bottom * (final - 1),
    )
    if quick:
        chk.check('partial charges at 50, 80 and 145', 0 < sum(data) < 265510444594)
        return
    bins = [sum(data[:20]), sum(data[20:]), sum(amounts[:K]), sum(amounts[K:]), final]
    chk.check(
        'five upper charges in trillionths',
        bins == [146244425910, 119266018684, 3474250145, 6051951361, 2173761],
        str(bins),
    )
    chk.check('total in trillionths', sum(bins) == 275038819861, str(sum(bins)))


def main() -> int:
    args = evidence_parser(__doc__ or 'Periodic site checks').parse_args()
    chk = Checker()
    controls(chk)
    arithmetic()
    sieve(chk, args.quick)
    certificate(chk, args.quick)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
