"""Check L16163 with Python integers and rational enclosures.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L16163_period_and_odd_range/evidence/main.py

Uses the repository harness and the clock arithmetic module in L16161.
Allow a few seconds. Check approximants at indices 17 to 511, the lcm
bound through 4096, factorial weights, the integral mesh and both strip
bounds. Use --quick for indices through 40 and lcm through 256. The
induction and the passage from gaps to itineraries are analytic.
"""

import sys
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path

from tools import Checker, evidence_parser

helpers = Path(__file__).resolve().parents[2].joinpath(
    'L16161_periodic_excess_clock', 'evidence', 'util'
)
sys.path.insert(0, str(helpers))
from clock_arithmetic import check, logs


def ceil(a, b):
    return -(-a // b)


def rotation(chk, quick):
    ll, lh = logs(3)
    al, ah = logs(2)
    check(ll > F(693147, 10**6) and lh < F(694, 1000), 'log 2')
    check(1584 * lh < 1000 * al and 1000 * ah < 1585 * ll, 'theta')
    check(53 * al > 84 * lh and 53 * ah < 84004 * ll * F(1, 1000), 'phase')
    check(53 * 941 < 50000, 'arc')
    # Certify short rational approximants independently for each bit length.
    stop = 201 if quick else 1301
    ll, lh = logs(3, 1, stop)
    al, ah = logs(2, 1, stop)
    low = al * F(lh.denominator, lh.numerator)
    high = ah * F(ll.denominator, ll.numerator)
    x, y = low.numerator, low.denominator
    a, b, c, d = 1, 0, 0, 1
    trials = []
    last = 40 if quick else 511
    while c < 1 << (last + 4):
        k, r = divmod(x, y)
        a, b, c, d = k * a + b, a, k * c + d, c
        trials.append((a, c))
        x, y = y, r
    for i in range(17, last + 1):
        a, c = next((u, v) for u, v in trials if v >= 1 << (i + 2))
        check(c < 1 << (2 * i) and gcd(a, c) == 1, 'short approximant')
        chk.check(
            f'approximant at index {i}',
            max(abs(low * c - a), abs(high * c - a)) * (1 << (i + 2)) < 1,
        )
    check((2**15 * 3**10 * 5**6) ** 10 < 30**10 * 2**399, 'factorial coefficient')
    for r in range(30):
        value = r - r // 2 - r // 3 - r // 5 + r // 30
        check(value >= int(1 <= r < 6), 'factorial weights')
    g = 1
    for r in range(1, 257 if quick else 4097):
        g = lcm(g, r)
        check(g**50 <= 1 << (81 * r), 'lcm')
    check(5 * 12 * 50 < 4096, 'factorial error')
    for k in range(200, 400):

        def maximum(a, b):
            return max(abs(a * k - 100 * b), abs(a * (k + 1) - 100 * b))

        top = (
            maximum(1, 2) ** 2
            * maximum(1, 3) ** 3
            * maximum(1, 4) ** 2
            * maximum(5, 12)
        )
        check(top * 288 < (100 * k) ** 4, 'integral upper')
    check(160**2 * 60**3 * 39**2 * 600 * 512 > (100 * 361) ** 4, 'integral lower')
    check(5**2 * 6**3 * 7**2 * 27 < 3**4 * 2**17, 'coefficient height')
    check(288**75 > 2 ** (486 + 125), 'integral rate')
    check(26 * 6 + 14 < 512 * F(2, 5), 'large p')
    for t, h in ((17, 4), (512, 16)):
        N = F(h * t + 3, 1) * F(1000, 1584) + 2
        bits = (ceil(2 * N.numerator, N.denominator) - 1).bit_length()
        chk.check(f'strip count at {t}', bits + 5 + 5 * N * F(1, 53) < t)
        chk.check(
            f'strip derivative from {t}',
            F(10**6, 693147 * t) + F(5000 * h, 53 * 1584) < 1,
        )


def main() -> int:
    args = evidence_parser(__doc__ or 'Periodic site checks').parse_args()
    chk = Checker()
    rotation(chk, args.quick)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
