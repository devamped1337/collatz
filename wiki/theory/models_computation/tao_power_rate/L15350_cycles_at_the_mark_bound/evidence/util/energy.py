"""Verify the 511-state bound for order-four energy and its exponent."""

from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import isqrt


def require(test):
    if not test:
        raise ArithmeticError('failed energy certificate')


A, B, D = 928, 43, 1000


def label(values):
    lo = min(v // 2 for v in values)
    return min(tuple(sorted((v - 2 * lo) ^ bit for v in values)) for bit in [0, 1])


states = sorted(
    set(label(v) for v in combinations_with_replacement(range(14), 4) if v[0] < 2)
)
require(len(states) == 511 and states[0] == (0, 0, 0, 0))
index = {v: i for i, v in enumerate(states)}


def terms(state):
    """Split from the least width and stop on a zero sum modulo eight."""

    def split(depth, left, right, delta, longs):
        if depth == 3 or depth and delta % 8 == 0:
            if delta % 8 == 0:
                size = len(left)
                u = label(left + state[size:])
                v = label(right + state[size:])
                yield index[u], index[v], A ** (2 * size - longs) * B**longs, D**size
            return
        if delta % (2**depth):
            return
        group = tuple(x for x in state if x // 2 == depth)
        for choices in product(range(2), repeat=2 * len(group)):
            a, b = choices[::2], choices[1::2]
            x = tuple(((v + 6 + 8 * s) ^ s) for v, s in zip(group, a, strict=True))
            y = tuple(((v + 6 + 8 * s) ^ s) for v, s in zip(group, b, strict=True))
            shift = (2**depth) * sum(
                (1 + 2 * (v % 2)) * (s - t) for v, s, t in zip(group, a, b, strict=True)
            )
            yield from split(
                depth + 1, left + x, right + y, delta + shift, longs + sum(choices)
            )

    return list(split(0, (), (), 0, 0))


def update(vec, rows):
    return [
        sum(
            (isqrt(vec[i] * vec[j] * weight) + denominator) // denominator
            for i, j, weight, denominator in row
        )
        for row in rows
    ]


def verify_rows():
    rows = list(map(terms, states))
    M = [10**10] * len(rows)
    for _ in range(640):
        M = update(M, rows)
    require(min(M) > 0 and max(M) == M[0])
    test = update(M, rows)
    require(all(s < t for s, t in zip(test, M, strict=True)))
    return (
        len(rows),
        sum(map(len, rows)),
        min(m - t for m, t in zip(M, test, strict=True)),
    )


def ln_bounds(x):
    require(1 < x <= 4)
    u = (x - 1) / (x + 1)
    res = sum(2 * u**i / i for i in range(1, 88, 2))
    return res, res + 2 * u**89 / 89 / (1 - u * u)


def log_bounds(x):
    k = 0
    while x > 4:
        x /= 2
        k += 1
    lo, hi = ln_bounds(x)
    low, high = ln_bounds(Fraction(2))
    return k + lo / high, k + hi / low


def verify_exponent():
    A0, A1 = log_bounds(Fraction(D, A))
    B0, B1 = log_bounds(Fraction(D, B))
    l0, l1 = log_bounds(Fraction(3))
    e0 = (3 * B0 - 7 * A1) / (5 * l1)
    e1 = (3 * B1 - 7 * A0) / (5 * l0)
    c0 = (A0 + e0 * (2 * l0 - 3)) / 3
    c1 = (A1 + e1 * (2 * l1 - 3)) / 3
    require(1 < e0 < e1 < 2)
    return Fraction(73073, 10**6) < 4 * c0 / 7 < 4 * c1 / 7 < Fraction(73074, 10**6)
