"""Exact labels, phase comparisons and delay products on shortcut words."""

from fractions import Fraction as F
from itertools import combinations
from math import gcd


def check(ok, message):
    if not ok:
        raise RuntimeError(message)


def rot(x, i):
    return x[i:] + x[:i]


def ceil(a, b):
    return -((-a) // b)


def digit_sum(a, n):
    digits = []
    while n:
        d, r = divmod(a, n)
        digits.append(d)
        a, n = n, r
    return sum(digits)


def hamming(w, t):
    return sum(a != b for a, b in zip(w, rot(w, t)))


def ceil_log_ratio(a, b):
    k = max(0, a.bit_length() - b.bit_length())
    return k + (a > b << k)


def green_products(w, z, q):
    S = len(w)
    R = F(3 ** sum(w), 1 << S)
    delays = [F(4 * v + 2 * q, q) for v in z]
    for i, v in enumerate(z):
        check(
            2 * (4 * z[(i + 1) % S] + 2 * q) == 2 * q + 3 ** w[i] * (4 * v + 2 * q),
            'delay',
        )
    total = [F(0)] * S
    columns = [F(0)] * S
    for j in range(S):
        value = F(1)
        for t in range(S):
            i = (j + t) % S
            total[i] += value
            columns[j] += value
            check(R * delays[i] <= value * delays[j] <= delays[i], 'Green arc')
            value *= F(3 ** w[i], 2)
        check(value == R, 'lap product')
    check(total == [(1 - R) * x for x in delays], 'Green rows')
    inverse = sum(x**-1 for x in delays)
    for j, value in enumerate(columns):
        ratio = value * inverse * delays[j]
        check(R * sum(total) <= ratio and R * ratio <= sum(total), 'Green columns')


def phase_growth(w, y, d):
    S, p = len(w), sum(w)
    a, b = p, S
    previous, Q = 1, 0
    while b:
        digit, rem = divmod(a, b)
        a, b = b, rem
        N = digit * Q + previous
        if Q:
            for start in range(S):
                errors = sum(
                    w[(start + i) % S] != w[(start + i + Q) % S] for i in range(N)
                )
                check(errors <= 3 * d, 'local mismatches')
            U = y + 1 + F(S * (d + Q), p)
            V = F(S * d, Q * p)
            check(U + N * V <= U * (1 + V) ** (3 * d + 1), 'phase growth inequality')
        previous, Q = Q, N
    check(Q == S, 'phase denominators')


def labels(w):
    S, p = len(w), sum(w)
    D = (1 << S) - 3**p
    check(D > 0 and p > 0, 'formal strip')
    h = [0]
    N = 0
    for i, bit in enumerate(w):
        h.append(h[-1] + S * bit - p)
        if bit:
            N = 3 * N + (1 << i)
    q = D // gcd(D, N)
    low = min(h)
    z = [N * q // D]
    for i, bit in enumerate(w):
        v = z[-1]
        check(v % 2 == bit and gcd(v, q * 3) == 1, 'label parity and unit')
        check(
            (3 * D * v) ** p <= (q * p) ** p << (S * p + h[i] - low), 'height envelope'
        )
        z.append(((3 * v + q) if bit else v) >> 1)
    check(z.pop() == z[0] and h.pop() == 0, 'closure')
    primitive = len(set(z)) == S
    check(primitive == all(w != rot(w, i) for i in range(1, S)), 'period')
    dates = [i + v.bit_length() - 1 for i, v in enumerate(z)]
    check(len({dates[i] % S for i in range(S) if w[i]}) == p, 'date injection')
    return D, q, z, h, primitive


def phase_checks(w, D, q, z, h):
    S, p = len(w), sum(w)
    width = max(h) - min(h)
    b = max(1, ceil_log_ratio(q * p << S, 3 * D) + ceil(width, p))
    check(
        max(z) <= (1 << b)
        and len({(rot(w, i) * (1 + b // S))[:b] for i in range(S)}) == S,
        'factor visibility',
    )
    m = gcd(S, p)
    a, n = S // m, p // m
    t = pow(n, -1, a)
    T = min(hamming(w, t), hamming(w, a - t))
    base = hamming(w, a) if m > 1 else 0
    B = digit_sum(a, n)
    check(8 * m * width <= S * (8 * T * B + m * m * base), 'Ostrowski variation')
    check(S <= T * b, 'neighbor distance')
    if m == 1:
        phase_growth(w, ceil_log_ratio(q * p << S, 3 * D), T)
    odd_dates = [i for i in range(S) if w[i]]
    g = tuple((odd_dates[(j + 1) % p] - i) % S or S for j, i in enumerate(odd_dates))
    for r in range(1, p + 1):
        seen = set()
        for j, i in enumerate(odd_dates):
            if z[i] <= 3**r:
                past = rot(g, j)[-r:]
                check(past not in seen, 'ternary identification')
                seen.add(past)
    if D < 3**p:
        Q = 1 << (q - 1).bit_length()
        lengths = [(v * Q * Q // q).bit_length() - 1 for v in z]
        check(len({(i + lengths[i]) % S for i in range(S) if w[i]}) == p, 'joint dates')
        cost = sum(F(1, v) for v in z if v % 2)
        pos = F(0)
        for i, v in enumerate(z):
            if v % 2:
                length = lengths[i]
                pos += max(
                    F(0),
                    F(1, v)
                    - sum(
                        (F(1, z[(i + k) % S]) + F(1, z[(i + length - k) % S]))
                        * F(1, 16 * (1 + k) ** 2)
                        for k in range(length + 1)
                    ),
                )
        check(2 * pos >= cost, 'weighted partition')


def necklaces(limit):
    for p in range(1, limit + 1):
        S = (3**p).bit_length()
        for positions in combinations(range(S), p):
            word = tuple(int(i in positions) for i in range(S))
            if all(word <= rot(word, i) for i in range(1, S)):
                yield word
