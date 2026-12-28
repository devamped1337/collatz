"""Check the finite dislocation, clearing, spacing and descent certificates.

uv run --no-sync python wiki/theory/g0_cycles/L16004_dislocation_and_clearing/evidence/main.py

Run from the repository root with the shared tools and standard library.
No external data. All arithmetic is integral or rational with outward bounds.
Allow about ten seconds for all three witnesses and descent through 285825386.
Quick mode stops the census at three odd steps and omits the large witnesses
and descent. These tests do not verify the asymptotic arguments.
"""

from collections import Counter
from functools import lru_cache
from fractions import Fraction as F
from itertools import product, combinations
from math import gcd, isqrt

from tools import Checker, evidence_parser


def step(x, a=3, c=1):
    y = a * x + c
    h = v2(y)
    return y >> h, h


def shortcut(x):
    return (3 * x + 1) >> 1 if x % 2 else x >> 1


def check(ok, message):
    if not ok:
        raise RuntimeError(message)


def prefix(g):
    a = [0]
    for h in g:
        a.append(a[-1] + h)
    return a


def block(g, c, a=3):
    n = s = 0
    check(len(g) == len(c), 'offset count')
    for h, t in zip(g, c):
        n = a * n + (t << s)
        s += h
    return n


def solve(g, c=None, a=3):
    if c is None:
        c = (1,) * len(g)
    d = (1 << sum(g)) - a ** len(g)
    x = F(block(g, c, a), d)
    z = [x.numerator]
    q = x.denominator
    for h, t in zip(g, c):
        y = a * z[-1] + t * q
        check(y % (2 << h) == 1 << h, 'exact clock')
        z.append(y >> h)
    check(z.pop() == z[0] and gcd(q, 2 * a) == 1, 'closed')
    return d, q, z


def rot(x, i):
    return x[i:] + x[:i]


def windows(g, c, a=3):
    d, q, z = solve(g, c, a)
    for i, y in enumerate(z):
        v, t = rot(g, i), rot(c, i)
        n = block(v, t, a)
        check(y * d == q * n and gcd(y, q) == 1, 'rotated return')
        for b in (2, a):
            r, m = 0, 1
            for _ in range(12):
                digit = ((n - d * r) // m) * pow(d, -1, b) % b
                r += digit * m
                m *= b
                check((q * r - y) % m == 0 and (d * r - n) % m == 0, 'simple lift')
        for j in range(1, len(g) + 1):
            v2, va = 1 << (sum(v[:j]) + 1), a**j
            left = block(v[:j], t[:j], a)
            right = block(v[-j:], t[-j:], a)
            check((a**j * y + left * q) % v2 == v2 // 2, 'outgoing bits')
            check(((y << sum(v[-j:])) - right * q) % va == 0, 'incoming digits')
    return d, q, z


def gate(start, g, c, a, expect):
    p = len(g)
    _, q0, z0 = windows(g, c, a)
    d, q, _ = windows(g, [1] * p)
    check(F(z0[0], q0) == start and len(set(z0)) == p, 'control return')
    check(q == expect, 'native denominator')
    defects = [(a - 3) * v + (t - 1) * q0 for v, t in zip(z0, c)]
    for i, y in enumerate(z0):
        r = rot(g, i)
        check((z0[(i + 1) % p] << g[i]) - 3 * y - q0 == defects[i], 'edge')
        check(d * y - q0 * block(r, [1] * p) == block(r, rot(defects, i)), 'winding')
    check((not any(defects)) == (a == 3 and all(t == 1 for t in c)), 'edge source')
    accepted = min(z0) > 0 and d > 0 and q == q0 == 1 and not any(defects)
    if d > 0 and sum(g) <= 2 * p:
        for clearing in sorted({1, q0, q, abs(c[0])}):
            code_gate(bits(g), clearing)
    return accepted


def paths():
    paths_seen = links = edits = 0
    for s, w, start in product(range(9), (3, 9, 15, 75), (5, 7, 11, 13, 17, 23)):
        mod, ready = w << s, 2 << s
        x = start
        if (x + 1) % ready:
            good = []
            for k in range(ready):
                y = shortcut(x) + k * mod
                for _ in range(s):
                    y = shortcut(y)
                if (y + 1) % ready == 0:
                    good.append(y)
            check(len(good) == 1 and good[0] % 3, 'ready link')
            x = good[0]
            links += 1
        anchor, cs = x, []
        for _ in range(32):
            y = shortcut(x)
            if (y + 1) % ready:
                y += mod
            c = 2 * y - 3 * x
            check(
                c in (1, 1 + 2 * mod)
                and (y + 1) % ready == 0
                and y % 3
                and 2 * y >= 3 * x,
                'congruent chain',
            )
            edits += int(c != 1)
            cs.append(c)
            x = y
        check(
            (x << 32) - 3**32 * anchor
            == block([1] * 32, cs)
            > block([1] * 32, [1] * 32),
            'congruent open defect',
        )
        open_gate(anchor, x, [1] * 32, cs, 3)
        paths_seen += 1
    x, cs = 5, []
    for _ in range(128):
        y = shortcut(x)
        if y % 2 == 0:
            y -= 1
        cs.append(2 * y - 3 * x)
        check(y % 3 and y % 2 and 3 * y >= 4 * x, 'signed chain')
        x = y
    check(
        set(cs) == {-1, 1}
        and (x << 128) - 3**128 * 5
        == block([1] * 128, cs)
        < block([1] * 128, [1] * 128)
        and paths_seen == 216,
        'signed open defect',
    )
    check((links, edits, cs.count(-1)) == (172, 3261, 62), 'open path totals')
    open_gate(5, x, [1] * 128, cs, 3)
    return paths_seen, links, edits, cs.count(-1)


def open_gate(start, end, g, offsets, a):
    check(
        (end << sum(g)) - a ** len(g) * start == block(g, offsets, a), 'open edge law'
    )
    x, defects = start, []
    for h, t in zip(g, offsets):
        defects.append((a - 3) * x + t - 1)
        check((a * x + t) % (2 << h) == 1 << h, 'open clock')
        x = (a * x + t) >> h
    check(x == end != start and any(defects), 'open exclusion')
    check(
        (end << sum(g)) - 3 ** len(g) * start - block(g, [1] * len(g))
        == block(g, defects),
        'open native defect',
    )


def controls(checker):
    # Compare the actual orbit and its native word, including the input gaps.
    rows = [
        (3, 1, 1, (2,), 1),
        (3, -1, 1, (1,), 1),
        (3, -1, 5, (1, 2), 1),
        (3, -1, 17, (1, 1, 1, 2, 1, 1, 4), 1),
        (3, 5, 1, (3,), 5),
        (3, 5, 19, (1, 1, 3), 5),
        (3, 5, 23, (1, 2, 2), 5),
        (3, 7, 5, (1, 3), 7),
        (3, 7, 7, (2,), 1),
        (5, 1, 1, (1, 4), 23),
        (5, 1, 13, (1, 1, 5), 101),
        (5, 1, 17, (1, 3, 3), 101),
    ]
    for start in (187, 347):
        x, g = start, []
        for _ in range(17):
            x, h = step(x, 3, 5)
            g.append(h)
        check(x == start and sum(g) == 27, 'long control')
        rows.append((3, 5, start, g, 5))
    for a, c, start, g, q in rows:
        x = start
        for h in g:
            x, actual = step(x, a, c)
            check(actual == h, 'gap')
        check(x == start, 'orbit')
        label = 'native' if (a, c) == (3, 1) else f'{a}x{c:+d} at {start}'
        accepted = gate(start, g, [c] * len(g), a, q)
        checker.check(
            f'{label} has native denominator {q} and the expected edge test',
            accepted == (label == 'native'),
        )
    for x, g in ((F(1, 17), [2, 5]), (F(19, 5), [1, 1, 3])):
        accepted = gate(x, g, [1] * len(g), 3, x.denominator)
        checker.check(f'{x} returns with nontrivial denominator', not accepted)
    x, g = 7, []
    for _ in range(512):
        x, h = step(x, 5)
        g.append(h)
    open_gate(7, x, g, [1] * 512, 5)
    checker.check(
        'The 512 odd steps of 5x+1 from seven end at a 161-bit site',
        x.bit_length() == 161,
    )
    check(step(445) == (167, 3), 'native successor')
    for h, x in enumerate((167, 83, 41), 3):
        g, c = [h], [(x << h) - 3 * 445]
        for _ in range(16):
            y, v = (125, 2) if x == 167 else step(x)
            g.append(v)
            c.append((y << v) - 3 * x)
            x = y
        check(x == 445 and len(g) == 17 and sum(g) == 27, 'relaxed loop')
        accepted = gate(445, g, c, 3, 5077565)
        checker.check(
            f'The loop at 445 with gap {h} has one changed edge',
            not accepted and sum(t != 1 for t in c) == 1,
        )
    m = 10**12 + 3

    def trap(x):
        return m if x == m else shortcut(x)

    check(trap(m) == m != shortcut(m) and trap(27) == shortcut(27) == 41, 'trap')
    checker.check(
        'Redirecting a single site changes its edge',
        not gate(m, [1], [-m], 3, 1),
    )
    checker.check(
        '216 chains with 172 bridges and 3261 edits, plus 62 signed edits',
        paths() == (216, 172, 3261, 62),
    )


def log_gap(checker):
    # Positive-side logarithm separation.
    m = 1806
    divisors = (2, 3, 7, 43, m)
    check(sum(m // d for d in divisors) == m, 'Egyptian identity')
    c = 3
    for d in divisors:
        c *= d ** (m // d)
    check(c * 101**m < 300**m and 10000**4 * 100**10000 < 101**10000, 'lcm tail')
    acc = bound = 1
    for n in range(1, 10001):
        acc = acc * n // gcd(acc, n)
        bound *= 3
        check(acc < bound, 'lcm')
    b = 10000
    m0 = 144 * 10**37
    for j in range(2 * b, 4 * b):
        num = m0
        for scale, root, power in (
            (1, 2, 30),
            (1, 3, 47),
            (1, 4, 32),
            (5, 12, 12),
            (11, 24, 2),
        ):
            a = scale * j - root * b
            num *= max(abs(a), abs(a + scale)) ** power
        check(num < j**61 * b**62, 'integral mesh')
    r = F(14, 5)
    f = (
        (r + 2) ** 30
        * (r + 3) ** 47
        * (r + 4) ** 32
        * (5 * r + 12) ** 12
        * (11 * r + 24) ** 2
        * F(1, r**61)
    )
    u = F(m0, 3**62)
    checker.check(
        'Logarithm separation after 10000 lcm tests and 20000 mesh cells',
        u > 1 and (3**62 * f) ** 4 < u**45 and 17**4 * (12 * u**2) ** 45 < 2**3200,
    )
    check(2**1584 < 3**1000 < 2**1585 and 32 * 37**4 < 100**4, 'slope')


def constants(checker):
    check(2**158496 < 3**100000 < 2**158497, 'lambda')
    check(2**5851 * 6665**10000 < 10000**10000, 'geometric ratio')
    check(sum(F(6665, 10000) ** j for j in range(20)) > F(299, 100), 'weight floor')
    for t, cap, err in ((2, 901, 51), (3, 2701, 191)):
        check(100**10000 << (15851 * t) < cap**10000, 'short power')
        for J in range(t + 1):
            check(
                (F(1) if J == 0 else F(cap, 100) * F(2, 3) ** (t - J))
                * sum(F(2, 3) ** i for i in range(J))
                < F(299 * err, 1000),
                'jump forcing',
            )
    check(
        F(3003, 1000) * F(1680, 1629) < F(3098, 1000)
        and F(16800, 12 * 901) > F(1553, 1000)
        and F(3003 * 12 * 2701, 100000) + F(191, 10) < 1008,
        'digit restrictions',
    )
    for a in (158496, 158498):
        h = 99 * (a - 100000)
        check(5791000 < h < 5792000, 'triple height')
        check(
            h * 9324 // 10**9 == 53
            and h * 676 // 10**9 == 3
            and (h + 2 * (a - 100000)) * 676 // 10**9 == 3,
            'triple split',
        )
    check(
        2**491 > 30**100
        and 2**482 > 28**100
        and 1003**1000 > 8 * 1000**1000
        and 1005**200 > 2 * 1000**200,
        'jump constants',
    )
    check(3**630 < 2**1000 < 3**631, 'bias')
    for a in (630, 631):
        base = a**a * (1000 - a) ** (1000 - a)
        check((base << 940) < 1000**1000 < (base << 960), 'entropy')
    check(631**631 < 369**631 << 520 and 48**32 < 2 * 47**32, 'packing')
    check(256**400 < 8 * 255**400 and 2**47 * 53**50 > 100**50, 'shell sums')
    check(
        10001**100000 > 2**3 * 10000**100000
        and F(14 * 10001 * 1000000, 9 * 10000 * (1000000 - 18)) < F(1556, 1000),
        'eighteen tilt',
    )
    for m in range(2, 19):
        check(
            F(1556 * (m - 1), 1000 * m) < 1 + F(m - 1, 2 * m) - F(1, 999982),
            'eighteen real margin',
        )
    checker.check(
        'Positive real margins for multiplicities two through eighteen',
        all(F(1556 * 10001, 1000 * 10000 * m) < 1 for m in range(2, 19)),
    )


def trits(n):
    lo, hi = 0, n + 1
    while hi - lo > 1:
        t = (lo + hi) // 2
        if 3**t <= 1 << n:
            lo = t
        else:
            hi = t
    return lo


def bits(g):
    return tuple(b for h in g for b in (1,) + (0,) * (h - 1))


def gaps(w):
    ones = [i for i, b in enumerate(w) if b]
    return tuple(b - a for a, b in zip(ones, ones[1:] + [len(w) + ones[0]]))


def numerator(w):
    n = 0
    for i, b in enumerate(w):
        n = (1 + 2 * b) * n + (b << i)
    return n


def need_div(n, d):
    z, r = divmod(n, d)
    check(r == 0, 'exact divisibility')
    return z


def v2(n):
    check(n > 0, 'valuation')
    return (n & -n).bit_length() - 1


def raw_heights(w):
    S, p = len(w), sum(w)
    h = [j * S - i * p for i, j in enumerate(prefix(w)[:-1])]
    minimum = min(h)
    return [u - minimum for u in h]


def kernel(A, S):
    marks = set(A)
    check(A == sorted(marks) and 0 <= A[0] and A[-1] < S, 'positions')
    return tuple(int(i in marks) for i in range(S))


def pow_table():
    size = 1 << 14
    unit = 1 << 56
    low = high = unit // 2
    for _ in range(14):
        low = isqrt(unit * low)
        high = isqrt(unit * high) + 1
    L, U = [unit], [unit]
    for _ in range(size):
        L.append(L[-1] * low // unit)
        U.append(U[-1] * high // unit + 1)
    return unit, L, U


UNIT, LOW, HIGH = pow_table()


def weight(h, p):
    check(h >= 0, 'nonnegative height')
    a, b = divmod((h << 14) // p, 1 << 14)
    return LOW[b + 1] >> a, (HIGH[b] >> a) + 1


def geom(w):
    p = sum(w)
    js = prefix(w)
    h = raw_heights(w)
    check(h[0] == 0, 'low start')
    wt = [weight(r, p) if bit else (0, 0) for r, bit in zip(h, w)]
    lo, hi = zip(*wt)
    zl, zh = sum(lo), sum(hi)
    ml = sum(j * x for j, x in zip(js, lo))
    mh = sum(j * x for j, x in zip(js, hi))
    mus = []
    for i, b in enumerate(w):
        mus.append((ml, mh))
        ml += p * lo[i] - b * zl
        mh += p * hi[i] - b * zh
    check(mus[0] == (ml, mh), 'cyclic means')
    return js, h, zl, zh, mus


def principal(checker):
    p, S = 15601, 24727
    T = 3**p
    D = (1 << S) - T
    j, i = 14924, 19653
    A = [
        S * z // p - min(6, max(0, S * z // p - z - (S * 135 // p - 135)))
        for z in range(6552)
    ]
    A.extend(range(A[-1] + 1, A[-1] + 1 + j - len(A)))
    A.extend(range(i, i + 665))
    A.extend(range(i + 1054, i + 1054 + p - j - 665))
    w = kernel(A, S)
    js, _, zl, zh, _ = geom(w)
    N = numerator(w)
    check(
        gcd(N, D) == 1 and 0 < 54000 * D < T and S * 665 - 1054 * p == 1,
        'principal data',
    )
    check((3**665 > (1 << 1054)) and (3 ** (p + 665) > (1 << (S + 1054))), 'neighbor')
    # Check the entire forbidden factor-five interval with a slightly wider threshold.
    x, y = 3, 10
    for _ in range(1, p):
        while y <= x:
            y *= 2
        check(54000 * (y - x) >= x, 'factor five')
        x *= 3
    print('principal coprime neighbor and factor five exclusions', p - 1)
    charges = [(i, i + 3, 1), (i + 1054, i + 1057, -1)]
    check(js[i] == j and js[i + 1054] == j + 665, 'designated ranks')
    sig = (3 ** (p - j - 3 + 11) << (i + 3980)) - (
        3 ** (p - j - 668 + 11) << (i + 1054 + 3980)
    )
    M, t = 6, 1
    while M * UNIT < 200000 * D * zh:
        t += 1
        M *= 6
    low = M * UNIT // (56 * zl)
    a = -M * sig * pow(N, -1, D) % D
    if a % 2 == 0:
        a += D
    c = low - 1 - (low - 1 - a) % (2 * D)
    check(c > 0 and c < 1 << S, 'principal cap')
    checker.check(
        'The principal witness misses four cuts',
        witness(w, t, c, 995005, 1000000, charges, 4, sig)
        == [19654, 19655, 20708, 20709],
    )


def twelve(checker):
    n, k, t, m = 24727, 15601, 9566, 12
    S, p = m * n, m * k
    B = 3**k
    c = (1 << n) - B
    D = (1 << S) - B**m
    i, alpha, beta, tail = 5161, 2998, 11, 187
    J = i + 1 - beta + k - t
    r = i + alpha + t
    A = list(range(J)) + list(range(r + 1, r + 1 + k - J - tail))
    A.extend(n * z // k for z in range(k - tail, k))
    w = kernel(A, n)
    h = raw_heights(w)
    check(
        h[0] == 0 and i + 2 < J and w[r : r + 2] == (0, 1) and (J, r) == (11186, 17725),
        'twelve template',
    )
    for v in (i, i + 2):
        f = h[v] * 6622 // (k * 1000000)
        check(trits(f) == beta, 'twelve trits')
    check(h[i] * (1000000 - 6622) // (k * 1000000) == alpha, 'twelve bits')
    lo, hi = map(sum, zip(*(weight(h[x], k) for x in A)))
    x, y = weight(h[r], k)
    zl, zh = lo * m - y, hi * m - x
    M = 6**t
    check(
        1651 * UNIT < zl < zh < 1652 * UNIT and 56 * c * zh < M * UNIT <= 336 * c * zl,
        'twelve depth',
    )
    jump = F(3 * M * 3**beta * weight(h[i] + 2 * n - alpha * k, k)[1], c * zl)
    theta = F(1 << n, B)
    delta = theta**m - 1
    check(0 < delta < F(1, 4000) and jump < F(1586655, 1000000), 'twelve amplitude')
    ratio = F(1, sum(theta**u for u in range(m)))
    check(
        jump * (1 - ratio) < 1 + (F(m - 1, 2 * m) - F(1, 1651)) * F(1, 1 + delta)
        and jump * theta ** (m - 1) * ratio < 1,
        'twelve real margins',
    )
    diff = 3 ** (p - J - 1) << r
    # The two jumps of length two straddle one failed cut each.
    sig = (3 ** (p - i - 2 + beta - k) << (i + n + alpha)) - (
        3 ** (p - i - 2 + beta) << (i + alpha)
    )
    N = numerator(w) * need_div(D, c) - diff
    q = D // gcd(D, N)
    checker.check(
        'The twelvefold witness clears the inverse congruence but not the word',
        q.bit_length() == 296712
        and M * sig == c * diff
        and (M * sig + c * N) % D == 0
        and c * N % D
        and q > 1 << (S // 2)
        and c**m < 1 << S,
    )
    print(
        'twelvefold S p c-bits q-bits t jump upper millionths',
        S,
        p,
        c.bit_length(),
        q.bit_length(),
        t,
        ceil_f(1000000 * jump),
    )


def triple(checker):
    n, k, t = 24727, 15601, 9565
    S, p = 3 * n, 3 * k
    c = (1 << n) - 3**k
    j, i, tail = 99 + k - t, 152 + t, 123
    A = list(range(j)) + list(range(i + 1, i + 1 + k - tail - j))
    A.extend(n * z // k for z in range(k - tail, k))
    w = kernel(A, n)
    check(w[i : i + 2] == (0, 1) and i == 9717 and j == 6135, 'triple flip')
    word = w[:i] + (1, 0) + w[i + 2 :] + w + w
    D = (1 << S) - 3**p
    N = numerator(word)
    check(
        N == numerator(w) * need_div(D, c) - (3 ** (p - j - 1) << i), 'flip difference'
    )
    check(gcd(c * N, D) == gcd(c, D) and c**3 < 1 << S, 'triple cap')
    check(0 < 10000 * D < 3**p, 'triple excess')
    charges = [(99, 101, -1), (99 + n, 101 + n, 1)]
    sig = (3 ** (p - 100 - k) << (152 + n)) - (3 ** (p - 100) << 152)
    check(c * (3 ** (p - j - 1) << i) == 6**t * sig, 'triple cancellation')
    checker.check(
        'The triple witness misses two cuts',
        witness(word, t, c, 9324, 10000, charges, 2, sig) == [100, 24827],
    )


def witness(w, t, c, a, b, charges, target, sig):
    S, p = len(w), sum(w)
    T = 3**p
    N, D = numerator(w), (1 << S) - T
    M = 6**t
    js, h, zl, zh, mus = geom(w)
    check(c % 2 and M * UNIT > 56 * c * zh and M * UNIT <= 336 * c * zl, 'least depth')
    check((c * N + M * sig) % D == 0 and c * N % D, 'witness congruence')
    alpha = [r * a // (p * b) for r in h] + [0]
    beta = [trits(r * (b - a) // (p * b)) for r in h] + [0]
    by_start = {i: (j, d) for i, j, d in charges}
    for i, j, d in charges:
        check(abs(d) == 1 and all(w[i:j]), 'unit jump')
        for u in range(i + 1, j):
            check(
                u + alpha[u] > i + alpha[i] and js[j] - beta[j] > js[u] - beta[u],
                'indivisible jump',
            )
    arc_starts = {0}.union(j for i, j, d in charges)
    r = sig
    i = recon = 0
    skipped = []
    starts = []
    while i < S:
        if i in arc_starts:
            # At most three arc starts. Enclose the scaled error here.
            lo, hi = weight(h[i] % p, p)
            base = 3 * M * r * (3 ** beta[i] << alpha[i])
            den = D * (T + D) << (h[i] // p)
            sides = [
                (1000000 * base * lo * T) // (den * zh * c),
                (1000000 * base * hi) // (D * zl * c << (h[i] // p)),
            ]
            lower, upper = min(sides), max(sides) + 1
            starts.append((lower, upper))
        ml, mh = mus[i]
        check(
            (lower + 1000000) * p * zh * (T + D) + 1000000 * ml * T >= 0
            and (upper - 2000000) * p * zl + 1000000 * mh <= 0,
            f'real window {i}',
        )
        j, d = by_start.get(i, (i + 1, 0))
        K, L = j + alpha[j] - i - alpha[i], js[j] - beta[j] - js[i] + beta[i]
        check(K >= 0 and L >= 0, 'jump monotonicity')
        if d:
            recon += d * (3 ** (p - js[j] + beta[j]) << (i + alpha[i]))
        r = need_div(3**L * r + D * d, 1 << K)
        skipped.extend(range(i + 1, j))
        i = j
    q = D // gcd(N, D)
    check(
        recon == r == sig and len(skipped) == target and q > 1 << ((S + 1) // 2),
        'cyclic charges',
    )
    expected = {
        24727: (24725, 24712, 9570, 171899, 171907),
        74181: (24712, 74167, 9565, 274454, 274467),
    }
    check(
        (c.bit_length(), q.bit_length(), t, 1000 * zl // UNIT, 1000 * zh // UNIT + 1)
        == expected[S],
        'witness size',
    )
    print(
        'sharp example S p c-bits q-bits t Z milli bounds',
        S,
        p,
        c.bit_length(),
        q.bit_length(),
        t,
        1000 * zl // UNIT,
        1000 * zh // UNIT + 1,
    )
    print(
        'arc error bounds in millionths',
        starts,
        'exact failures',
        target,
        'charges',
        len(charges),
    )
    return skipped


def ceil_f(x):
    return -((-x.numerator) // x.denominator)


def floor_r(x):
    return x.numerator // x.denominator


@lru_cache(None)
def bracket(h, depth):
    scale = 1 << depth
    p, n = h.denominator, h.numerator
    target = 1 << (depth * p + n)
    lo = scale << (n // p)
    hi = lo << 1
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if mid**p <= target:
            lo = mid
        else:
            hi = mid
    hi = lo if lo**p == target else lo + 1
    return F(lo, scale), F(hi, scale)


def boxes(weights, c, d, T):
    # weights counts ones at rational heights, plus zero counts at other heights.
    for dep in (48, 96, 192, 384):
        bounds = {h: bracket(h, dep) for h in weights}
        lo = sum(F(k, b) for h, (a, b) in bounds.items() if (k := weights[h]))
        hi = sum(F(k, a) for h, (a, b) in bounds.items() if (k := weights[h]))
        e = v2(c)
        m = 6 << e
        t = 1
        while m <= 56 * c * lo:
            m *= 6
            t += 1
        if m <= 56 * c * hi:
            continue
        out = {}
        for h, (a, b) in bounds.items():
            L, U = c * lo * a * F(1, 3), c * hi * b * F(1, 3)
            ends = []
            for enlarge in (0, 1):
                low, high = F(T, d) - enlarge, F(T, d) + 1 + enlarge
                # Integer bounds for the union over placements of the extra width.
                bottom = sorted((low * L, low * U))
                if ceil_f(bottom[0]) != ceil_f(bottom[1]) or floor_r(
                    high * L
                ) != floor_r(high * U):
                    break
                ends.append((ceil_f(bottom[1]), floor_r(high * L)))
            if len(ends) != 2:
                break
            out[h] = tuple(ends)
        if len(out) == len(bounds):
            return e + t, t, m, out
    raise RuntimeError('ambiguous interval')


@lru_cache(None)
def depths(h, a):
    return floor_r(h * a), trits(floor_r(h * (1 - a)))


def tables(levels, all_splits):
    candidates = {F(0), F(1, 2), F(1)}
    if all_splits:
        for h in levels:
            if h:
                for i in range(1, floor_r(h) + 1):
                    candidates.update((F(i, h), 1 - F(i, h)))
        end = sorted(candidates)
        candidates.update((x + y) * F(1, 2) for x, y in zip(end, end[1:]))
    seen = set()
    for a in sorted(candidates):
        key = tuple(depths(h, a) for h in levels)
        if key not in seen:
            seen.add(key)
            yield dict(zip(levels, key))


def fit(residue, modulus, endpoints):
    low, high = endpoints
    y = low + (residue - low) % modulus
    check(high - low < modulus, 'interval uniqueness')
    return y if y <= high else None


def code_gate(w, c, full=False):
    p, S = sum(w), len(w)
    w = rot(w, raw_heights(w).index(0))
    N, D = numerator(w), (1 << S) - 3**p
    q = D // gcd(D, N)
    h = [F(u, p) for u in raw_heights(w)]
    X = [N]
    for bit in w:
        X.append(need_div((1 + 2 * bit) * X[-1] + bit * D, 2))
    check(X.pop() == N and 3 * N <= p << S, 'cyclic word')
    weights = Counter()
    for bit, u in zip(w, h):
        weights[u] += bit
    _, _, M, ends = boxes(weights, c, D, 3**p)
    js = prefix(w)
    for tab in tables(sorted(weights), full):
        mp = [(M << tab[u][0]) * 3 ** tab[u][1] for u in h]
        for rule in (0, 1):
            y = [
                fit(c * x * pow(D, -1, m), m, ends[u][rule])
                for x, m, u in zip(X, mp, h)
            ]
            good = [i for i, a in enumerate(y) if a is not None]
            check((len(good) == S) == (c % q == 0), 'empty charge criterion')
            if not good:
                continue
            charges = signal = 0
            for i, j in zip(good, good[1:] + [good[0] + S]):
                v = j % S
                J = js[v] + p * (j // S) - js[i]
                ai, bi = tab[h[i]]
                aj, bj = tab[h[v]]
                K, L = j - i + aj - ai, J + bi - bj
                ri = need_div(y[i] * D - c * X[i], mp[i])
                rj = need_div(y[v] * D - c * X[v], mp[v])
                d = need_div((rj << K) - ri * 3**L, D)
                check(7 * abs(ri) < D and K >= 0 and L >= 0, 'local residual')
                if d:
                    check(j > i + 1 and abs(d) < min(1 << K, 3**L), 'two supports')
                    signal += (d << (i + ai)) * pow(3, p - js[i] - J + bj, D)
                    charges += 1
            check(
                (c * N + M * signal) % D == 0 and bool(charges) == bool(c % q),
                'inverse',
            )
    return q


def distance(u, v):
    row = list(range(len(v) + 1))
    for i, x in enumerate(u):
        nxt = [i + 1]
        for j, y in enumerate(v):
            nxt.append(min(row[j] + int(x != y), row[j + 1] + 1, nxt[-1] + 1))
        row = nxt
    return row[-1]


def fixed_cores(S, p, c):
    D = (1 << S) - 3**p
    bound = (c * p << S) // (3 * D)
    out = set()
    for x in range(1, bound + 1):
        y = x
        w = []
        for _ in range(S):
            b = y % 2
            w.append(b)
            y = ((1 + 2 * b) * y + b * c) // 2
        if y == x and sum(w) == p:
            check(D * x == c * numerator(w), 'grid enumeration')
            out.add(max(tuple(rot(w, i)) for i in range(S)))
    return sorted(out)


def small(checker, quick):
    cases = exact = 0
    for p in range(1, 4 if quick else 8):
        S = (3**p).bit_length()
        for tail in combinations(range(1, S), p - 1):
            w = kernel([0] + list(tail), S)
            if max(rot(w, i) for i in range(S)) != w:
                continue
            D = (1 << S) - 3**p
            q = D // gcd(numerator(w), D)
            check((q == 1) == (w == (1, 0) * p), 'small price')
            for c in sorted({1, 5, 12, q}):
                check(code_gate(w, c, True) == q, 'all split tests')
                cases += 1
                exact += int(c % q == 0)
    checker.check(
        f'All splits on {cases} necklace-clearing pairs, {exact} exact',
        (cases, exact) == ((16, 9) if quick else (414, 109)),
    )
    S, p, c = 27, 17, 5
    core = fixed_cores(S, p, c)
    check(len(core) == 2 and not fixed_cores(S, p, 1), 'control core size')
    minima = []
    for w in core:
        check(code_gate(w, c) == c, 'control price')
        minima.append(min(solve(gaps(w))[2]))
    check(sorted(minima) == [187, 347], 'control minima')
    X = 1 << ((c * p * (1 << S) // (3 * ((1 << S) - 3**p)) + c).bit_length())
    cap = X.bit_length() - 1
    comparisons = 0
    for u, v in product(core, repeat=2):
        for i in range(S):
            a, b = u, rot(v, i)
            if a == b:
                continue
            d = sum(x != y for x, y in zip(a, b))
            check(
                (S + 1) * 3 * 5 ** (d + 1)
                <= (cap + d + 1) * 5 * (8 ** (d + 1) - 5 ** (d + 1)),
                'distance bound',
            )
            x, y = solve(gaps(a))[2][0], need_div(c * numerator(b), (1 << S) - 3**p)
            for j in range(S):
                A, B = a[j], b[j]
                check(x != y and x % 2 == A and y % 2 == B, 'distinct labels')
                if A != B:
                    t = 0
                    while a[(j + t + 1) % S] == b[(j + t + 1) % S]:
                        t += 1
                    xx, yy = (
                        ((1 + 2 * A) * x + A * c) // 2,
                        ((1 + 2 * B) * y + B * c) // 2,
                    )
                    J = sum((a + a)[j + 1 : j + 1 + t])
                    check(v2(abs(xx - yy)) == t, 'binary spacing')
                    diff = xx - yy
                    for bit in (a + a)[j + 1 : j + 1 + t]:
                        xx = ((1 + 2 * bit) * xx + c * bit) // 2
                        yy = ((1 + 2 * bit) * yy + c * bit) // 2
                    check(
                        (xx - yy) % 3**J == 0 and (xx - yy) << t == 3**J * diff,
                        'ternary spacing',
                    )
                x, y = ((1 + 2 * A) * x + A * c) // 2, ((1 + 2 * B) * y + B * c) // 2
            comparisons += 1
    u, v = core
    hd = min(sum(x != y for x, y in zip(u, rot(v, i))) for i in range(S))
    ed = min(distance(rot(u, i), rot(v, j)) for i in range(S) for j in range(S))
    checker.check(
        '106 comparisons give Hamming and edit distances six',
        (comparisons, hd, ed) == (106, 6, 6),
    )
    print(
        'exact clearing five at 27 17, necklaces comparisons min Hamming edit',
        len(core),
        comparisons,
        hd,
        ed,
    )


def descent(checker):
    T, cap, at = 1, 0, 0
    for p in range(1, 46804):
        T *= 3
        S = T.bit_length()
        bound = (p << S) // (3 * ((1 << S) - T))
        if bound > cap:
            at, cap = p, bound
    check((cap, at) == (285825386, 46803), 'integer range')
    # Each tuple parametrizes all lifts by a nonnegative integer.
    rows = [(0, 0, 1)]
    for i in range(17):
        nxt = []
        for r, y, m in rows:
            for x, z in ((r, y), (r + (1 << i), y + m)):
                v, c = (z >> 1, m) if z % 2 == 0 else ((3 * z + 1) >> 1, 3 * m)
                if v >= x or c >= 2 << i:
                    nxt.append((x, v, c))
        rows = nxt
    width = 12
    mask = (1 << width) - 1
    values, slopes = [], []
    for a in range(mask + 1):
        z, m = a, 1
        for _ in range(width):
            if z % 2:
                m *= 3
            z = shortcut(z)
        values.append(z)
        slopes.append(m)
    lifts = longest = 0
    for r, y, m in rows:
        for x in range(r, cap + 1, 1 << 17):
            if x >= 2:
                lifts += 1
                z = y
                used = 0
                while z >= x:
                    a = z & mask
                    z = values[a] + slopes[a] * (z >> width)
                    used += 1
                    if used > 128:
                        raise RuntimeError('descent limit')
                longest = max(longest, used)
            y += m
    checker.check(
        'Descent through 285825386 in at most 32 blocks after 17 steps',
        (len(rows), lifts, longest) == (6006, 13097137, 32),
    )
    print(
        'integer core through odd period, maximum starter, rows lifts max blocks',
        at,
        cap,
        len(rows),
        lifts,
        longest,
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    if args.quick:
        print(
            'Quick mode uses p through three and skips the three large witnesses and descent.'
        )
    controls(checker)
    log_gap(checker)
    constants(checker)
    small(checker, args.quick)
    if not args.quick:
        principal(checker)
        triple(checker)
        twelve(checker)
        descent(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
