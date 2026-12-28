"""Exact guards and natural logarithm enclosures."""

from fractions import Fraction as F



def check(test, label):
    if not test:
        raise RuntimeError(label)

def logs(q, p=1, stop=81):
    # Natural log of (q+p) over (q-p) via the odd power series.
    r = F(p, q)
    v = sum(2 * r**j * F(1, j) for j in range(1, stop, 2))
    return v, v + 2 * r**stop * F(q * q, stop * (q * q - p * p))
