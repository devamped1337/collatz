"""Check the finite inequalities for odd ranges and cycle minima.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L16187_odd_range_and_cycle_minimum/evidence/main.py

Use the repository harness and the L16185 logarithm helper. Allow
seconds for exact integer and fraction checks of the integral mesh,
least common multiples through 10000, approximants at indices 17 to
4095 and both strips. With --quick stop at 256 and index 64. The
residue argument and range deduction require the proof.
"""

import sys
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path

from tools import Checker, evidence_parser

helpers = Path(__file__).resolve().parents[2].joinpath(
    'L16185_incoming_cost_of_periodic_sites', 'evidence'
).joinpath('util')
sys.path.insert(0, str(helpers))
from clock_arithmetic import M, check, logs


def height(chk, quick):
    H = 1806
    factors = [2, 3, 7, 43, H]
    C = 3
    check(sum(H // k for k in factors) == H, 'factorial fractions')
    for k in factors:
        C *= k ** (H // k)
    check(C * 101**H < 300**H and 10000**4 * 100**10000 < 101**10000, 'lcm rate')
    val = power = 1
    limit = 256 if quick else 10000
    for i in range(1, limit + 1):
        val = lcm(val, i)
        power *= 3
        check(val < power, 'finite lcm')
    ll, lh = logs(3)
    al, ah = logs(2)
    check(1584 * lh < 1000 * al and 1000 * ah < 1585 * ll, 'theta')
    check(70 * 27 < 1 << 11, 'integral clearing')
    mesh = [(0, 49, 1)]
    cells = 0
    while mesh:
        a, b, m = mesh.pop()
        num = b * max(abs(a - 25 * m), abs(b - 25 * m)) * (49 * m - a)
        den = m * (1225 * m - b) ** 2
        if (num**100 << 797) < den**100:
            cells += 1
        else:
            check(m < 1 << 18, 'integral mesh')
            mesh.extend([(2 * a, a + b, 2 * m), (a + b, 2 * b, 2 * m)])
    t = F(1225 * 126**2, 74**2)
    check(
        1225 < t < 3700 and t * (t - 25) * (t - 49) < (t - 1225) ** 2 * 8192,
        'residue bound',
    )
    check(3700 < 70 * 64 and 1717 * 5 < 452 * 19, 'large slope')
    check(
        18 + F(1717, 100) * (1 + F(80, 19)) < 110 < F(3, 100) * 4096, 'large intercept'
    )
    chk.check(f'least common multiples through {limit} and mesh', val < power and cells == 114)
    precision = 512 if quick else 10000
    scale = 1 << precision

    def scaled(q):
        total = sum(2 * scale // (j * q**j) for j in range(1, precision, 2))
        return total, total + (precision >> 1) + 1

    a, b = scaled(2)
    l, h = scaled(3)
    x, y = a, h
    u, v, r, s = 1, 0, 0, 1
    stop = 65 if quick else 4096
    for i in range(17, stop):
        while v < 1 << (i + 2):
            j, rem = divmod(x, y)
            u, v, r, s = u * j + r, v * j + s, u, v
            x, y = y, rem
        check(v < 1 << (2 * i - 1) and gcd(u, v) == 1, 'denominator')
        check(
            (abs(v * a - u * h) << (i + 2)) < h and (abs(v * b - u * l) << (i + 2)) < l,
            'approximation',
        )
    chk.check(f'coprime approximants through {stop - 1}', v >= 1 << (stop + 1))
    check(665 * al > 1054 * lh and 665 * ah * 10000 < 10540001 * ll, 'grid')
    check(gcd(665, 1054) == 1 and 665 * 2803 < 187 * 10000, 'grid occupancy')
    check(M > 1 << 38 and (38 + 5) * 10000 < M, 'strip errors')
    for t, h, bits in [(17, F(3), F(25, 4)), (4096, F(111, 20), F(15))]:
        n = (h * t + 4) * F(1000, 1584) + 2
        check((2 * n) ** bits.denominator < 2**bits.numerator, 'strip size')
        check(bits + n * F(187, 665) < t, 'strip inequality')
        chk.check(f'strip slope at {t}', F(10, 6 * t) + F(187000, 665 * 1584) * h < 1)


def main() -> int:
    args = evidence_parser(__doc__ or 'Periodic site checks').parse_args()
    chk = Checker()
    height(chk, args.quick)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
