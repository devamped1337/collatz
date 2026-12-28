"""Exact gap polynomial, local charges, resultants, and phase support."""

from __future__ import annotations

from fractions import Fraction as F
from functools import lru_cache
from math import gcd, isqrt, prod


def check(condition, message):
    if not condition:
        raise RuntimeError(message)


def step(x):
    return (3 * x + 1 if x % 2 else x) >> 1


def ev(poly, z, mod):
    ans = 0
    for c in reversed(poly):
        ans = (ans * z + c) % mod
    return ans


def split(f, g):
    check(g[-1] == 1, 'monic division')
    w = list(f)
    out = [0] * max(0, len(w) - len(g) + 1)
    for i in reversed(range(len(out))):
        lead = w[i + len(g) - 1]
        out[i] = lead
        if lead:
            for j, c in enumerate(g):
                w[i + j] -= c * lead
    return tuple(out), not any(w)


@lru_cache(None)
def divisors(n):
    return tuple(i for i in range(1, n + 1) if n % i == 0)


@lru_cache(None)
def phi_poly(n):
    f = (-1,) + (0,) * (n - 1) + (1,)
    for k in divisors(n)[:-1]:
        f, exact = split(f, phi_poly(k))
        check(exact, 'cyclotomic division')
    return f


@lru_cache(None)
def factors(n):
    d = 2
    out = []
    while d * d <= n:
        if n % d == 0:
            k = 0
            while n % d == 0:
                n //= d
                k += 1
            out.append((d, k))
        d += 1
    if n > 1:
        out.append((n, 1))
    return tuple(out)


def phi(n):
    for q, _ in factors(n):
        n = n // q * (q - 1)
    return n


@lru_cache(None)
def strip(poly):
    """Remove all cyclotomic factors, including repeated copies."""
    w = len(poly) - 1
    orders = []
    limit = w * (2 + 2 * w.bit_length())
    for k in range(2, limit + 1):
        if phi(k) <= len(poly) - 1:
            pol = phi_poly(k)
            while len(pol) <= len(poly):
                quo, exact = split(poly, pol)
                if not exact:
                    break
                orders.append(k)
                poly = quo
    return tuple(orders), poly


def determinant(rows):
    """Eliminate by bordered minors, checking each pivot division."""
    mat = [list(row) for row in rows]
    n = len(mat)
    if n == 0:
        return 1
    sign = old = 1
    for i in range(n - 1):
        h = next((k for k in range(i, n) if mat[k][i]), None)
        if h is None:
            return 0
        if i != h:
            mat[i], mat[h] = mat[h], mat[i]
            sign = -sign
        pivot = mat[i][i]
        for j in range(i + 1, n):
            for k in range(i + 1, n):
                num = mat[j][k] * pivot - mat[j][i] * mat[i][k]
                mat[j][k], rem = divmod(num, old)
                check(rem == 0, 'fraction-free elimination')
            mat[j][i] = 0
        old = pivot
    return sign * mat[-1][-1]


def resultant(f, g):
    rows = []
    for pol, n in ((f, len(g) - 1), (g, len(f) - 1)):
        for i in range(n):
            rows.append((0,) * i + pol + (0,) * (n - i - 1))
    return abs(determinant(rows))


def data(gaps):
    """Build the normalized polynomial and check its modular evaluation."""
    A = []
    S = 0
    for g in gaps:
        check(g >= 1, 'gap positivity')
        A.append(S)
        S += g
    p = len(A)
    d = gcd(p, S)
    P, U = p // d, S // d
    E = [P * a - U * j for j, a in enumerate(A)]
    lo = min(E)
    B = [0] * (max(E) - lo + 1)
    for e in E:
        B[e - lo] += 1
    N = sum(3 ** (p - 1 - j) << a for j, a in enumerate(A))
    D = (1 << S) - 3**p
    D1 = abs((1 << U) - 3**P)
    u = pow(P, -1, U)
    v = (1 - u * P) // U
    t = pow(2, u, D1) * pow(3, v, D1) % D1
    check((pow(t, P, D1) - 2) % D1 == (pow(t, U, D1) - 3) % D1 == 0, 'two powers')
    check((N - 3 ** (p - 1) * pow(t, lo, D1) * ev(B, t, D1)) % D1 == 0, 'evaluation')
    check(split(B, (1,) * P)[1] and gcd(ev((1,) * P, t, D1), D1) == 1, 'forced sum')
    return p, S, P, U, E, tuple(B), D, N, D1, t


def lift_cost(m, q, e, t):
    order = next(j for j in range(1, q) if pow(t, j, q) == 1)
    if m == order:
        return gcd(q**e, pow(t, order, q**e) - 1)
    while m % q == 0:
        m //= q
    return q if m == order else 1


@lru_cache(None)
def jordan_upper(k):
    # Upper enclosure for the signed square-root sum, in units of 2^(-24).
    value = 0
    for b in divisors(k):
        fs = factors(k // b)
        if any(i > 1 for _, i in fs):
            continue
        low = isqrt(b << 48)
        value += -low if len(fs) % 2 else low + 1
    return value


@lru_cache(None)
def log_lower(n):
    k = n.bit_length() - 1
    z = F(n - (1 << k), n + (1 << k))
    return k * F(693147, 10**6) + 2 * sum(F(1, j) * z**j for j in range(1, 10, 2))


def analyze(gaps):
    """Use the coefficient norm in the two finite radial tests."""
    p, S, P, U, E, B, D, N, M, t = data(gaps)
    orders, R = strip(B)
    r = len(R) - 1
    lhs = sum(jordan_upper(k) for k in orders)
    rhs = log_lower(p * sum(map(abs, R))) * (len(B) - 1)
    check(
        2 * lhs**2 * rhs.denominator <= rhs.numerator << 48,
        'radial inequality with coefficient norm',
    )
    extra = list(orders)
    for k in divisors(P)[1:]:
        extra.remove(k)
    cost = sum(jordan_upper(k) for k in extra)
    width = len(B) - P - r
    check(width == sum(phi(k) for k in extra), 'extra degree')
    refined = log_lower(p * sum(map(abs, R))) * width
    check(
        2 * cost**2 * refined.denominator <= refined.numerator << 48,
        'extra radial bound',
    )
    C = 1
    for k in orders:
        g = gcd(M, ev(phi_poly(k), t, M))
        check(g < 6 ** isqrt(k), 'collision bound')
        check(g == prod(lift_cost(k, q, e, t) for q, e in factors(M)), 'prime lifts')
        C *= g
    gr = gcd(M, ev(R, t, M))
    check(gcd(C * gr, M) == gcd(N, M), 'combined saturation')
    if P > 1 and P < U < 2 * P:
        a = 1 if 2 * U < 3 * P else 2
        k = abs(a * P - U)
        X, Y = 2**a, 3
        if a * P < U:
            X, Y = Y, X
        res = resultant(R, (-X,) + (0,) * (k - 1) + (Y,))
        check(
            res > 0 and res % gr == 0 and res <= (X + Y) ** r * p**k,
            'residual resultant',
        )
    return D, N, abs(D) // gcd(D, N), M, gcd(C, M), gr, r


def phase_check(gaps):
    """Test vanishing by exact divisions of the block indicators."""
    p, S, P, U, E, B, D, N, _, _ = data(gaps)
    d = p // P
    active = []
    null = []
    mask = {}
    for j, e in enumerate(E):
        mask.setdefault(e, [0] * d)[j // P] = 1
    components = []
    for k in divisors(d):
        f = phi_poly(k)
        v = sum(
            c * (1 << (U * j)) * 3 ** (P * (len(f) - 1 - j)) for j, c in enumerate(f)
        )
        components.append(v)
        if all(split(row, f)[1] for row in mask.values()):
            check(N % v == 0, 'automatic cancellation')
            null.append(k)
        else:
            active.append(k)
    if len(factors(d)) == 1 and d in null:
        period = p // factors(d)[0][0]
        check(gaps[period:] + gaps[:period] == gaps, 'prime power repetition')
    L = sum(phi(k) for k in active)
    check(
        prod(components) == D and min(sum(row) for row in mask.values()) * L >= d,
        'phase uncertainty',
    )
    return active, null, components[-1]


def marked_words(limit):
    """The low bit is the marked odd date and the final gap ends at S."""
    for S in range(1, limit + 1):
        for bits in range(1, 1 << S, 2):
            dates = [j for j in range(S) if bits >> j & 1]
            yield S, [y - x for x, y in zip(dates, dates[1:] + [S])]
