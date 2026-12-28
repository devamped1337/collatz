"""Check the strict margins and the progressions in the proof of (P)."""

from fractions import Fraction as F
from math import gcd

from tools import Checker


def log_bounds(x):
    """Enclose ln(x), rounding outward to avoid nested large denominators."""
    x = F(x)
    u = (x - 1) / (x + 1)
    partial = 2 * sum(u**k / k for k in range(1, 65, 2))
    error = 2 * abs(u) ** 65 / (65 * (1 - u * u))
    scale = 10**16
    return F((partial - error) * scale // 1, scale), -F(
        -(partial + error) * scale // 1, scale
    )


def entropy_gap(lo, hi):
    """One minus binary entropy increases for p above 1/2."""
    if not F(1, 2) < lo <= hi < 1:
        raise ArithmeticError('Invalid entropy arguments')

    def numerator(p, side):
        return p * log_bounds(p)[side] + (1 - p) * log_bounds(1 - p)[side]

    a, b = log_bounds(2)
    return 1 + numerator(lo, 0) / a, 1 + numerator(hi, 1) / b


def constants(checker: Checker):
    a, b = log_bounds(2)
    c, d = log_bounds(3)
    t0, t1 = c / b, d / a
    e0, e1 = entropy_gap(1 / t1, 1 / t0)
    s0, s1 = entropy_gap(31 / (32 * t1), 31 / (32 * t0))
    checker.check(
        'The exact threshold lies between the claimed decimals',
        F(9874888817, 10**10) < 1 - e1 / 4 < 1 - e0 / 4 < F(9874888818, 10**10)
        and F(500, 10000) < e0 < e1 < F(501, 10000),
    )
    checker.check(
        'All other upper estimates have a strict margin',
        F(359, 10000) < s0 < s1 < F(361, 10000) and min(F(1, 64), s0 / 2) > e1 / 4,
    )
    checker.check(
        'The progression and crossing estimates have room',
        F(51, 200) * F(99, 100) > F(1, 4)
        and F(51, 200) * (1 / (1 - t1 / 2) - 1) < F(975, 1000)
        and F(149, 400) > 1 - 1 / t1
        and F(149, 200) < F(3, 4)
        and F(24, 25) < 1 - e1 / 4,
    )
    ratios = []
    z = F(1)
    for _ in range(8):
        ratios.append(z)
        z *= 2
        if z >= 3:
            z /= 3
    ratios.sort()
    ratios.append(F(3))
    checker.check(
        'The eight possible shifts leave a short multiplicative gap',
        max(y / x for x, y in zip(ratios[:-1], ratios[1:], strict=True))
        == F(32, 27)
        < F(4, 3),
    )


def suffix(checker: Checker):
    """Find legal parents, then replay the fixed suffix in both directions."""
    base = 223
    x = base
    gaps = []
    for _ in range(19):
        g = next(h for h in range(1, 7) if (2**h * x) % 9 in (4, 7))
        gaps.append(g)
        x = (2**g * x - 1) // 3
    start = x
    valid = start == 105361 and sum(gaps) == 39
    for u in (0, 1, 7, 11, 10**12):
        v = start + u * 2 ** (sum(gaps) + 1)
        # A lift can be divisible by three at its initial site.
        valid &= v % 2 == 1 and (gcd(v, 6) == 3) == (u == 11)
        for g in reversed(gaps):
            v, r = divmod(3 * v + 1, 2**g)
            valid &= r == 0 and gcd(v, 6) == 1
        valid &= v == base + 2 * u * 3**19
    checker.check('The nineteen-parent suffix reaches the equality class', valid)


def check_tails(checker: Checker):
    constants(checker)
    suffix(checker)
