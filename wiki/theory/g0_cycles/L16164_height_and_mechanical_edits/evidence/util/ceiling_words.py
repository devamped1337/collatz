"""Exact arithmetic for cyclic words and logarithm intervals."""

from __future__ import annotations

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


def necklaces(limit):
    """Yield one lexicographically least rotation, including powers."""
    for p in range(1, limit + 1):
        S = (3**p).bit_length()
        for positions in combinations(range(S), p):
            w = tuple(int(i in positions) for i in range(S))
            if all(w <= rot(w, i) for i in range(1, S)):
                yield w


def labels(w):
    """Solve the native shortcut equation on the common reduced grid."""
    S, p = len(w), sum(w)
    D = (1 << S) - 3**p
    check(D > 0 and p > 0, 'positive return')
    N = 0
    for i, bit in enumerate(w):
        if bit:
            N = 3 * N + (1 << i)
    q = D // gcd(D, N)
    z = [N * q // D]
    for bit in w:
        v = z[-1]
        check(v > 0 and v % 2 == bit and gcd(v, 3 * q) == 1, 'label parity and unit')
        z.append(((3 * v + q) if bit else v) >> 1)
    check(z.pop() == z[0], 'closure')
    return D, q, z


def logs(q, bits):
    unit = 1 << bits
    # Unit-scaled lower and upper bounds for ln((q+1)/(q-1)).
    power = q
    lo = 0
    for j in range(1, bits, 2):
        lo += (unit << 1) // (j * power)
        power *= q * q
    check(2 * unit * q * q < (bits + 1) * (q * q - 1) * power, 'series tail')
    return lo, lo + bits // 2 + 1


def cf_table(bits, target):
    unit = 1 << bits
    two, three = logs(3, bits), logs(2, bits)
    u, U = two
    v, V = three
    check(693147 * unit < u * 10**6 < U * 10**6 < 693148 * unit, 'ln two')
    check(158496 * U < 100000 * v and 100000 * V < 158497 * u, 'slope')
    check(
        1054 * U < 665 * v
        and 4296 * ((1 << 21) * 3 * V + unit) < 6809 * u * 3 * (1 << 21)
        and 6809 * 665 - 1054 * 4296 == 1,
        'reduced direction',
    )
    left, right = (v, U), (V, u)
    a, b, c, d = 0, 1, 1, 0
    cf = []
    while d < 1 << target:
        lo, lr = divmod(*left)
        hi, hr = divmod(*right)
        check(lo == hi and lr and hr, 'common continued fraction')
        left, right = (right[1], hr), (left[1], lr)
        a, b, c, d = c, d, a + lo * c, b + lo * d
        check(abs(a * d - b * c) == 1, 'unimodularity')
        gap = max(c * u - d * V, d * v - c * U)
        check(gap > 0, 'error enclosure')
        cf.append((c, d, gap, lo))
    return cf, two, three
