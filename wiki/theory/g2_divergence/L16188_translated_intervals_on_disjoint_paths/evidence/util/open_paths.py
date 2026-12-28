"""Shortcut step, descent cutoff and rational logarithm enclosures."""

from fractions import Fraction as F

M = 3 << 33


def check(test, label):
    if not test:
        raise RuntimeError(label)


def step(x):
    return (3 * x + 1) >> 1 if x & 1 else x >> 1


def logs(q, p=1, stop=81):
    # Natural log of (q+p) over (q-p) via the odd power series.
    r = F(p, q)
    v = sum(2 * r**j * F(1, j) for j in range(1, stop, 2))
    return v, v + 2 * r**stop * F(q * q, stop * (q * q - p * p))


def lg_floor(a, b):
    k = a.bit_length() - b.bit_length()
    return k - ((a << max(0, -k)) < (b << max(0, k)))
