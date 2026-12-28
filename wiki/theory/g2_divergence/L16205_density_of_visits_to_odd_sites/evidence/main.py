"""Check the finite constants for visitor density on positive odd units.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16205_density_of_visits_to_odd_sites/evidence/main.py

Allow a minute for 56 inverse iterations modulo 3^11. Use --quick for
three iterations modulo 3^5 in seconds. Both modes verify the cut,
overlap, real guard, translations, all 2708 blocks and initial lifts.
The shorter flow only tests the recursion. The infinite comparison
and the density conclusion require the proof.
Use Python integers and fractions, the repository harness, odd_paths.py and
scripts/collatz_controls.py. No external data files are required.
"""

from __future__ import annotations

import sys
from fractions import Fraction as Q
from itertools import combinations
from math import factorial, isqrt
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(
    0,
    str(
        Path(__file__).resolve().parents[2].joinpath(
            'L16203_visibility_of_reflected_phases', 'evidence', 'util'
        )
    ),
)
from odd_paths import check


def ceildiv(x, y):
    return -((-x) // y)


def exp_poly(x, n):
    val = 1
    for k in range(n, 0, -1):
        val = 1 + Q(val * x, k)
    return val


def beta_bound(T, L):
    t, l = Q(T, 100), Q(L, 100)
    scale = 10**16
    s = isqrt(3 * scale * scale)
    u = sum((t * Q(1, 2)) ** i * Q(1, i) for i in range(1, 41)) * scale // 1

    def poly(z):
        return sum((Q(44, 9) - j) * z**j * Q(1, factorial(j)) for j in range(5))

    x, y = Q(5 * (u + 2), scale), Q(s * l + 2 * u, scale)
    value = (
        t
        * (2 - t)
        * Q(scale, (s + 1) * l)
        * (exp_poly(-x, 33) * poly(x) - Q(poly(y), exp_poly(y, 60)))
    )
    return value * 100000 // 1


def fixed_beta():
    scale = 10**12
    a, b = 107 * scale // 20, 87 * scale // 20
    v = [0] * 3
    result = {}
    for k in range(1, 61):
        new = [0]
        for i in range(1, 3):
            d = v[i] - v[i - 1]
            check(0 <= d <= a, 'capacity domain')
            target = b**87 * d**107
            lo, hi = 0, b + 1
            while hi - lo > 1:
                mid = (lo + hi) // 2
                if mid**87 * a**107 <= target:
                    lo = mid
                else:
                    hi = mid
            new.append(scale + v[i - 1] + lo)
        v = new
        result[k] = v[2] * 100000 // ((k + 1) * scale)
    return result


def schedule():
    S = 10**8
    n, d = 241501, 11 * S
    total = 0
    count = 0
    for up in (True, False):
        if not up:
            d = 678 * S // 1000
        while 1000 * d > 678 * S if up else 1000 * d < 177 * n * S:
            N = ceildiv(1585 * n + 20000, 18000)
            z = (99 * d // 100 if up else d) - 10000
            b = d + isqrt((d + 16 * S) * S) + 1 + 7 * S // 10
            u = isqrt((N - 1) * b * S) + 1
            v = isqrt(d * S // (3 * (N - 1)))
            w = isqrt((z + 16 * S) * S)
            T, L, beta = params(n, d, up)
            if T:
                k = 1 + ceildiv(100 * T * u, L * (100 * S + (50 - T) * v))
                G = beta * z * (2 * w - S) // (100000 * 2 * w)
                check(
                    4 * ((k - 1) * L) ** 2 <= 3 * (T * (N - 1)) ** 2 and L >= 100,
                    'adaptive capacity',
                )
                check(d <= z + w, 'budget')
            else:
                k = 2 + ceildiv(N, L + 1)
                G = beta * z // 100000
            r = k + 4 + ceildiv(1585 * k, 34415)
            gain = max((G - 39 * S) // 36, (G - 2100) // 51)
            check(
                k > 3 and gain > 0 and z > 0 and (not up or 100 * gain < d), 'progress'
            )
            total += 18 * N + 4441 + 4 * r
            n += r
            d += -gain if up else gain
            count += 1
            if count > 5000:
                raise RuntimeError('schedule')
        expected = (
            (460, 266601, 188077104, 67732162)
            if up
            else (2708, 4802918, 2910778002, 85326542952000)
        )
        check((count, n, total, d) == expected, 'routing boundary')
    return n, total


ADAPT = (
    (34, 320),
    (38, 300),
    (34, 320),
    (26, 360),
    (24, 360),
    (22, 400),
    (18, 400),
    (18, 420),
)


def params(n, d, up):
    if up:
        return 34, 320, 35113
    for lim, T, L, B in (
        (6, 38, 300, 38351),
        (40, 34, 320, 35113),
        (400, 26, 360, 27782),
        (3000, 24, 360, 26293),
    ):
        if d < lim * 10**8:
            return T, L, B
    for lim, T, L, B in (
        (7, 22, 400, 22937),
        (22, 18, 400, 19682),
        (35, 18, 420, 18962),
        (55, 0, 29, 26650),
        (90, 0, 24, 30498),
        (125, 0, 19, 35643),
        (177, 0, 15, 41185),
    ):
        if 1000 * d < lim * n * 10**8:
            return T, L, B
    raise RuntimeError('schedule limit')


def overlap():
    # Majorize x_i from both sides by geometric progressions.
    u, v = Q(25, 24), Q(104168, 10**5)
    check(
        1 + Q(1, 24) + Q(1, 207000) < v and (1 + Q(2249, 100000)) ** 20 < u**11,
        'lower growth',
    )
    check(2249**2 * 24 > 11000**2, 'drift costs')
    check(Q(10228, 10000) ** 20 > v**11, 'upper growth')
    # Use c_i for the first 100 indices, then a geometric bound.
    vals = []
    for i in range(101):
        c2 = (
            Q(14, 10000) ** 2
            * Q(20, 23) ** 8
            * 344
            * (100 * Q(10228, 10000) ** i - 91)
            * u ** (-8 * i)
        )
        vals.append(Q(1 + isqrt(c2 * 10**18 // 1), 10**9))
    check(sum(v * v for v in vals[:4]) < Q(8, 100) * Q(30, 100) ** 2, 'early payments')
    tail = sum(vals[4:100]) + 2 * vals[100] * 8
    check(
        Q(10228, 10000) * u ** (-8) < Q(49, 64) and Q(10228, 10000) ** 100 > 2,
        'geometric remainder',
    )
    late = ceildiv(tail.numerator * 10**6, tail.denominator)
    check(tail < Q(30, 100), 'late payments')
    return late, sum(v * v for v in vals[:4]) * 10**8 // 1


def routing_certificate():
    beta = [beta_bound(*p) for p in ADAPT]
    check(
        beta == [35113, 38351, 35113, 27782, 26293, 22937, 19682, 18962],
        'adaptive gains',
    )
    fixed = fixed_beta()
    check(
        [fixed[i] for i in (29, 24, 19, 15)] == [26650, 30498, 35643, 41185],
        'fixed gains',
    )
    n, total = schedule()
    check((n, total) == (4802918, 2910778002), 'schedule result')
    check(
        87550 * 98**1701 * 1000 < 100**1701 and 9916**250 * 8 < 10000**250, 'flow tail'
    )
    M = (n - 1) * 158496250072 // 10**11
    check(M == (n - 1) * 158496250073 // 10**11 and 9 * M < 2**27, 'path scale')
    check(840 * (M - 1088) - 39000 > 1000 * (M + 1) - 255 * n, 'top density')
    check(255 * 694 < 177000, 'conversion to bits')
    check(total + M + 13122 + 50 < 2920000000, 'visitor exponent')
    U = set()
    for a, b, c, d, e in combinations(range(31), 5):
        q, r = divmod(
            (81 << a) + (27 << b) + (9 << c) + (3 << d) + (1 << e) - 1822, 2187
        )
        if not r:
            U.add(q)
    check(
        (len(U), min(U), max(U), sum(U)) == (160, 0, 615654, 39309347),
        'translation set',
    )
    mask = 1
    sizes = []
    for _ in range(5):
        new = 0
        for u in sorted(U):
            new |= mask << u
        mask = new
        sizes.append(mask.bit_count())
    check((mask >> 239707) % (1 << 2323628) == (1 << 2323628) - 1, 'carry cover')
    check(sizes == [160, 12266, 447347, 2028729, 2842386], 'translation sizes')
    return total + M + 13122 + 37 + 9


def inverse_flow(quick):
    weight = [
        14057777,
        7853286,
        4387188,
        2450874,
        1369165,
        764875,
        427292,
        238704,
        133350,
        74495,
        41616,
        23248,
        12987,
        7255,
        4053,
        2264,
        1264,
        706,
        394,
        220,
    ]
    C, P = 10**7, 3 ** (5 if quick else 11)
    for a, w in enumerate(weight, 1):
        check(
            w**25 << (21 * a) <= C**25 * 3**21 < (w + 1) ** 25 << (21 * a),
            'power floor',
        )
    # The first predecessor parameter j indexes a row y,4y+1,... modulo P.
    units = [x for x in range(P) if x % 3]
    f = [C if x % 3 else 0 for x in range(P)]
    last = 2 if quick else 55
    for t in range(last + 1):
        data = [[], []]
        for i in (0, 1):
            a, b, c, d, e, h, k, l, m, r = weight[i::2]
            vals = data[i]
            for y in range(P):
                v = (
                    a * f[y],
                    b * f[(4 * y + 1) % P],
                    c * f[(16 * y + 5) % P],
                    d * f[(64 * y + 21) % P],
                    e * f[(256 * y + 85) % P],
                    h * f[(1024 * y + 341) % P],
                    k * f[(4096 * y + 1365) % P],
                    l * f[(16384 * y + 5461) % P],
                    m * f[(65536 * y + 21845) % P],
                    r * f[(262144 * y + 87381) % P],
                )
                s = sum(v)
                vals.append(min(s, 50 * (s - max(v))) // C)
        g = [0] * P
        for x in units:
            i = 2 - x % 3
            v = data[i]
            y = ((x << (i + 1)) - 1) // 3
            g[x] = min(v[y % P], v[(y + P // 3) % P], v[(y + 2 * (P // 3)) % P])
            if quick:
                direct = []
                for lift in (x, x + P, x + 2 * P):
                    terms = [
                        weight[a - 1] * f[(((lift << a) - 1) // 3) % P]
                        for a in range(1, 21)
                        if (lift << a) % 3 == 1
                    ]
                    direct.append(min(sum(terms), 50 * (sum(terms) - max(terms))) // C)
                check(g[x] == min(direct), 'lifted inverse row')
        if t == last:
            break
        high = max(g)
        f = [v * C // high for v in g]
    results = sum(f), sum(g), min(f[x] for x in units), min(g[x] - f[x] for x in units)
    if quick:
        return len(units)
    check(results == (160268025773, 161242329213, 148050, 901), 'unit flow')
    return len(units)


def prefix_mass():
    def binary(t, a, b):
        if a <= 0:
            return 0
        if not t:
            return max(0, 4096 * (a - 2 * b) // (a + 2 * b))
        return binary(t - 1, 2 * a, b) + binary(t - 1, 2 * a - b, 3 * b)

    def gaps(r, v, a, b, L):
        if a <= 0 or (r and not v % 3):
            return 0
        if not r:
            return binary(8, a, b) << L
        return 3 * sum(
            gaps(
                r - 1, (((v << g) - 1) // 3) % 3 ** (r - 1), (a << g) - b, 3 * b, L - g
            )
            for g in range(3 - v % 3, L + 1, 2)
        )

    value = gaps(8, 6275, 3, 4, 28)
    check(value == 215098752666375 and 1000 * value > 764 << 48, 'real guard')
    check(11 * 11 * 16 < 8625 and Q(11, 93) < Q(1, 8), 'block tolerance')
    check(2 * exp_poly(Q(-24), 200) < Q(1, 10**10), 'gap tail')
    check(2 * exp_poly(Q(-81, 5), 120) < Q(2, 10**7), 'initial tail')
    check(
        Q(68, 100) * Q(762, 1000) - Q(40, 100) > 3096 * Q(1, 59000)
        and exp_poly(11, 60) > 59000,
        'marked fraction',
    )
    check((100 * Q(91, 45) - 91) ** 11 < 31**11 * Q(91, 45) ** 20, 'peak drift')
    check(Q(31**2, 207000) < Q(69, 1000) ** 2 and 1585 * 1216 < 1931 * 1000, 'spacing')
    check(
        Q(25, 24) ** 4 > Q(7, 6) + Q(1, 207000)
        and Q(104168, 100000) ** 4 < Q(1216, 1000),
        'lag four',
    )
    check(Q(104168, 10**5) * Q(7, 6) + Q(1, 207000) < Q(1216, 1000), 'overlap range')
    check(Q(13, 10**10) * 34400 * 16 < Q(1, 1000), 'summed offset errors')
    check(
        Q(30, 100) * Q(1, 2) * Q(100, 63) + Q(30, 100) * Q(142, 63) + Q(1, 400)
        < Q(94, 100),
        'positive balance',
    )
    check(Q(3, 2) ** 8 > 24 and Q(3, 2) ** 8 > 9 * Q(5, 2), 'discarded totals')
    check(
        (Q(14, 10**4 * 4**4) * 23000 + Q(112, 10**11) * 50000) < Q(1, 4),
        'gap upper sum',
    )
    return value


SCALE = 10**18


def small(x):
    return Q(x * SCALE // 1, SCALE)


def log_range(x):
    k = 0
    while x > 2:
        x *= Q(1, 2)
        k += 1
    check(1 <= x <= 2, 'log range')

    def core(y):
        z = Q(y - 1, y + 1)
        return sum(2 * z**j * Q(1, j) for j in range(1, 80, 2))

    low = small(core(x) + k * core(2))
    return low, low + Q(2, SCALE)


def K_range(t):
    if t <= 240:
        v = Q(13, 1000) * max(0, t - 50)
        return v, v
    return tuple(
        Q(247, 100) + Q(312, 100) * l + Q(23, 100) * l * l for l in log_range(Q(t, 240))
    )


def root_up(q, n=2):
    val = isqrt(q * SCALE**n // 1)
    if n == 4:
        val = isqrt(val)
    return Q(val + 1, SCALE)


def exp_upper(q):
    check(0 <= q < 20, 'exponential domain')
    return small(exp_poly(small(q) + Q(1, SCALE), 100)) + Q(2, SCALE)


def cancellation():
    def point(m):
        k = min(ceildiv(7 * m, 10), ceildiv(m, 10) + 300)
        L = m + 13 - k
        X = max(Q(200 * m, 317), 50 + Q(m + 13, 2))
        return k, L, X, X - Q(m + 13, 2)

    peaks = [0] * 5
    for a in range(300, 3000, 30):
        k, L, _, Y = point(a)
        _, B, X, _ = point(a + 30)
        R = exp_upper(K_range(X)[1] - K_range(Y)[0])
        val = R * (
            Q(9, 2) * root_up(B) * Q(968, 1000) ** k
            + Q(66, 100) * root_up(Q(1, L**3), 4) * Q(1, 1 - root_up(Q(39, 2 * L - 27)))
        )
        idx = sum(a >= edge for edge in (600, 1200, 1800, 2400))
        peaks[idx] = max(peaks[idx], val * 10000 // 1 + 1)
    check(max(peaks) < 9800, 'binary cut')
    check(peaks == [8344, 9141, 9609, 9375, 8438], 'grouped cut bounds')
    check(exp_poly(small(K_range(4700)[0]), 70) * 103 > 10**8, 'long frequency')
    check((1 - Q(1000, 1029) ** 8) * 140000**2 > 103**2 * 366000, 'orthogonal cost')
    l2, h2 = log_range(2)
    l3, h3 = log_range(3)
    check(
        l3 * 10**11 > h2 * 158496250072 and h3 * 10**11 < l2 * 158496250073, 'log slope'
    )
    check(
        (98**11 * 10**50 < 97803**10 * 100**11) and 2**11 * 10**50 < 1353**10 * 100**11,
        'stopping moment',
    )
    return max(peaks)


def initial_pairs():
    count = 0
    for z in range(1, 54, 2):
        if not z % 3:
            continue
        pairs = []
        for a in range(1, 37):
            if ((z << 37) - (1 << a) - 12) % 27:
                continue
            y, r = divmod((z << (37 - a)) - 1, 3)
            x, s = divmod((y << a) - 1, 3)
            check(r == s == 0 and x % 6 == 1 and y % 2 == 1, 'initial inverse gaps')
            pairs.append((a, y))
        check(
            len(pairs) == 2
            and pairs[1][0] - pairs[0][0] == 18
            and pairs[0][1] != pairs[1][1],
            'two predecessors',
        )
        count += 1
    return count


def main() -> int:
    """Check both inverse counting and routing certificates."""
    args = evidence_parser(__doc__ or 'Check visitor bounds.').parse_args()
    chk = Checker()
    chk.check('Largest binary cut ceiling per ten thousand', cancellation() == 9609)
    chk.check('Overlapping cuts, late and early charges', overlap() == (292508, 666223))
    chk.check(
        'Real guard numerator and gap row costs', prefix_mass() == 215098752666375
    )
    chk.check('Initial inverse choices for odd units modulo 54', initial_pairs() == 18)
    chk.check(
        'Routing gains, translations and final exponent cost',
        routing_certificate() == 2918403613,
    )
    power, rounds = (5, 3) if args.quick else (11, 56)
    chk.check(
        f'{rounds} inverse iterations on units modulo 3^{power}',
        inverse_flow(args.quick) == 2 * 3 ** (power - 1),
    )
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
