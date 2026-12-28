"""Check descent, period floors and the first power budget.

Allow several minutes in full mode. The repository checker uses
integer arithmetic, exact fractions, ceiling square roots and the
shortcut and logarithm routines in L16188.

Below 65536 check odd starts by direct descent. Up to the exclusive
bound 25769803776 combine 22 prefix bits with 15 continuation bits,
retaining five possible classes modulo nine. Check the first drop
criterion and finish the surviving cases by 14-step jumps. Compare
the three census counts and verify the determinant and logarithmic
bounds for the two period floors.

For the open and cyclic charges enumerate all odd 20-bit inputs,
form 1460 pairs of window envelopes, and count the middle words
and nine-bit continuations. The program checks the four clocks,
the initial credit inequality and the five upward rounded charges
for octaves 33 to 52, 53 to 145, 146 to 154, 155 to 500 and the
remaining tail. Their sum in trillionths is 275038819861.
Strictness uses the analytic tail estimate. This computation gives
no numerical bound for raw component sums or fractional powers.

With '--quick' use 14 and 11 bits for descent below 1048576,
retain the period arithmetic conditional on the full cutoff, and
use only octave 50 in the envelope stage. Keep all later octaves
from 146 and the geometric tail. Allow a few seconds. Only full
mode checks the claimed census and total.

Run from the repository root with
uv run --no-sync python wiki/theory/g2_divergence/L16189_sum_over_initial_rays/evidence/main.py
"""

import sys
from bisect import bisect_left
from fractions import Fraction as F
from math import comb, isqrt
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(
    0,
    str(
        Path(__file__)
        .resolve()
        .parents[2]
        .joinpath('L16188_translated_intervals_on_disjoint_paths', 'evidence', 'util')
    ),
)
from open_paths import M, check, logs, step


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


def sieve(quick):
    base = 1 << 16
    k, h, limit = (14, 11, 1 << 20) if quick else (22, 15, M)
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
    return len(first), count, tested


def arithmetic():
    ln2_lo, ln2_hi = logs(3)
    a, b = logs(2)
    check(ln2_lo > F(693147, 10**6) and ln2_hi < 1, 'log 2')
    check(
        176251 * ln2_hi < 111202 * a and 79335 * (b + F(1, 3 * M)) < 125743 * ln2_lo,
        'Farey bounds',
    )
    check(125743 * 111202 - 176251 * 79335 == 1, 'neighbors')
    return 111202 + 79335, 176251 + 125743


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


def certificate(quick, chk):
    w = (3000, 3000, 6100, 14500)
    q = net(w)
    check((3 * M + 1) ** 501 * 1000000 < (3 * M) ** 501 * 1000001, 'drift')
    check(3 * (2 - F(2 * M, 3 * M + 1)) < F(400001, 100000), 'net')
    check(w[2] * 25 > 100000, 'last tilt')
    check(1732052**2 * M > (3 * M + 1) * 10**12 and 1414213**2 < 2 * 10**12, 'roots')
    check(2732052 * 1000 < 966 * 2 * 1414213, 'tilt')
    chk.check('net coefficient', q == 193599)
    octaves = (50,) if quick else range(START, END + 1)
    stats = statistics(octaves)
    chk.check(
        'octave 50 window envelopes',
        stats[50, 12, -3] == ((50608, 18444736), (5701, 2941271)),
    )
    if not quick:
        chk.check('window count', len(stats) == 1460)
        chk.check(
            'octaves 80 and 145, selected windows',
            stats[80, 13, 0] == ((33669, 14780864), (3838, 2020464))
            and stats[146, 15, 0] == ((7810, 3489087), (903, 502959)),
        )
    data = []
    for n in octaves:
        total = sum(row(n, d, stats, w) for d in (0, 1))
        data.append(ceil(total * 3 * 10**18, (2079441 * q * R * UNIT) << n))
    amounts = []
    for n in range(END + 1, 501):
        t = 4 * large(n, 0, w) + 3 * large(n, 1, w)
        amounts.append(ceil(t * 3 * 10**18, (12 * 2079441 * q) << n))
    final = ceil(10**18 * 1000000 * 966**501, 2079441 * q * 34 * 1000**500)
    bins = [sum(data[:20]), sum(data[20:]), sum(amounts[:K]), sum(amounts[K:]), final]
    chk.check('late octaves and tail', bins[2:] == [3474250145, 6051951361, 2173761])
    if quick:
        chk.check('octave 50 contribution', 0 < data[0] < 146244425910)
    else:
        chk.check('early octaves', bins[:2] == [146244425910, 119266018684])
        chk.check('total in trillionths', sum(bins) == 275038819861)
    rate = F(666, 1000)
    check((3 * M + 1) * rate < 2 * M, 'one step')
    chk.check(
        'entry credit ratio above 8/5',
        3 * sum(w) * (1 + sum(rate**i for i in range(20))) > q * F(8, 5),
    )


def main() -> int:
    args = evidence_parser(__doc__ or 'Check descent and charges.').parse_args()
    chk = Checker()
    first, count, tested = sieve(args.quick)
    if args.quick:
        chk.check('descent below 2^20', first > 0 and count > tested > 0)
    else:
        chk.check(
            'descent below 3 times 2^33',
            (first, count, tested) == (93222, 100770807, 100770563),
        )
    chk.check('period floors at the full cutoff', arithmetic() == (190537, 301994))
    certificate(args.quick, chk)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
