"""Compare every marked crossing with its expansion by the first input trit.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15897_moving_cutoffs_for_the_terminal_loss/evidence/main.py
Add --quick for smaller dates and sites. Both modes take a few seconds or
less. This uses tools and exact arithmetic. No finite test establishes
the limiting distribution or the uniform bound on distant sites.
"""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import comb

from tools import Checker, evidence_parser


@cache
def endpoints(n, last):
    """List all starts with an odd terminal site through last."""
    sites = []
    for x in range(1, (last << n) + 1):
        y, j = x, 0
        for _ in range(n):
            if y % 2:
                j += 1
                y = 3 * y + 1
            y //= 2
        if y <= last and y % 2:
            sites.append((x, y, j))
    return sites


def crossings(n, last, scale):
    """Record an exact boundary from the site interval [y,y+1/3)."""
    for x, y, j in endpoints(n, last):
        unit = Q(1 << n, 3**j)
        b = scale
        while b / 2 >= y * unit:
            b /= 2
        while b < y * unit:
            b *= 2
        if 3 * b < (3 * y + 1) * unit:
            yield x, y, j, b


def expanded(n, last, scale):
    """Keep the level, endpoint, and total count including the odd shift."""
    mass = Counter()
    for j in range(n + 1):
        for _, y, _, b in crossings(0, last, scale * 3**j):
            level = b * Q(1 << n, 3**j)
            mass[y, j, level] += Q(comb(n, j), 1 << n) / b
    for r in range(n):
        i = n - 1 - r
        for j in range(i + 1):
            for x, y, count, b in crossings(r, last, scale * 3 ** (j + 1)):
                chi = 3 * (x % 3 == 2) - 1
                level = b * Q(1 << (i + 1), 3 ** (j + 1))
                mass[y, count + j + 1, level] += Q(chi * comb(i, j), 1 << (i + 1)) / b
    return mass


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    depth, last = (4, 7) if args.quick else (8, 17)
    for n in range(depth + 1):
        for scale in (Q(1), Q(4, 3), Q(3, 2), Q(7, 4)):
            direct = Counter()
            for _, y, j, b in crossings(n, last, scale):
                direct[y, j, b] += 1 / b
            grouped = expanded(n, last, scale)
            for y in range(1, last + 1, 2):
                left = {k: w for k, w in direct.items() if k[0] == y}
                right = {k: w for k, w in grouped.items() if k[0] == y and w}
                check.check(f'marked crossings at {n}, {scale}, {y}', left == right)
            if scale == 1:
                check.check('all-even arrival', direct[1, 0, 1 << n] == Q(1, 1 << n))
            if scale == Q(4, 3):
                check.check('open right endpoint', direct[1, 0, scale * 2**n] == 0)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
