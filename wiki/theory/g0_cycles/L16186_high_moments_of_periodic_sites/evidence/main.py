"""Check the order-eleven vector and entropy bounds.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L16186_high_moments_of_periodic_sites/evidence/main.py

Use the repository harness and L16185 logarithm helper. Allow about
one minute for integer iteration and exact eleventh powers at 131072
rows. With --quick test 2048 rows at a weaker bound. Both modes use
rational enclosures for the exponent and barriers. The separation and
limit arguments require the proof.
"""

import sys
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

helpers = Path(__file__).resolve().parents[2].joinpath(
    'L16185_incoming_cost_of_periodic_sites', 'evidence'
).joinpath('util')
sys.path.insert(0, str(helpers))
from clock_arithmetic import check, logs


def arithmetic(chk):
    ln2_lo, ln2_hi = logs(3)
    a, b = logs(2)
    check(ln2_lo > F(693147, 10**6) and ln2_hi < F(693148, 10**6), 'log 2')
    check(
        63092975 * b < 10**8 * ln2_lo and 10**8 * ln2_hi < 63092976 * a,
        'entropy parameter',
    )
    for numerator, lower in ((63092976, True), (63092975, False)):
        v = 10**8 - numerator
        lo, hi = logs(10**8 + numerator, v)
        left, right = logs(10**8 + v, numerator)
        if lower:
            check(numerator * lo + v * left > 94995552 * ln2_hi, 'entropy lower')
        else:
            check(numerator * hi + v * right < 94995553 * ln2_lo, 'entropy upper')
    h = F(94995552, 10**8)
    chk.check('flat obstruction', h > F(904, 1000) * (2 - h))
    c, u, v = F(90805, 10**5), F(7287, 10000), F(62103, 10**5)
    for x, bound in ((u, 84332), (v, 95731)):
        entropy = 0
        for p in (x, 1 - x):
            a, b = p.numerator, p.denominator
            entropy += p * logs(b + a, b - a, 31)[0]
        check(10**5 * entropy > F(693148, 10**6) * bound, 'entropy of tilt')
    chk.check('tilt slope', (1 - c) * u + c * v > F(63092976, 10**8))
    margin = (1 - c) * 84332 + 2 * c * 95731 - 2 * c * 10**5
    chk.check('tilt intercept', margin == F(13965, 10000) > 0)


def pair_certificate(chk, quick):
    order = 11
    z = 167
    cap = 3797930
    unit = 1 << 28
    mesh = 1 << (12 if quick else 16)
    roots = []
    for i in range(mesh + 1):
        target = (mesh**order + i**order) * (unit // mesh) ** order
        lo, hi = unit, 2 * unit
        while hi > lo + 1:
            mid = (hi + lo) >> 1
            if mid**order <= target:
                lo = mid
            else:
                hi = mid
        check(lo**order <= target < (lo + 1)**order, 'integer root')
        roots.append(lo)
    X = []
    for bits in range(6, 7 if quick else 10):
        m = 1 << bits
        half = m >> 1
        powers = [pow(3, h, 2 * m) for h in range(half)]
        rows = []
        for h in range(half):
            for u in range(m):
                ids = []
                for e in (0, 1):
                    f = (u + e) % 2
                    k = (h + f - e) % half
                    a = (1 + 2 * f) * u + f - powers[k] * e
                    ids.append(k * m + ((a >> 1) % m))
                rows.append(
                    (*ids, (100 * z if u % 2 else 10000), (100 * z if u % 2 else z * z))
                )
        if not X:
            X = [unit] * len(rows)
        else:
            X = [
                X[(h % (half >> 1)) * half + i % half]
                for h in range(half)
                for i in range(m)
            ]
        for _ in range(135 if bits == 6 else 85):
            Y = []
            for i, j, a, b in rows:
                v = a * X[i] + b * X[j]
                t = a * X[i ^ half] + b * X[j ^ half]
                if v < t:
                    v, t = t, v
                Y.append(v * roots[(t * mesh) // v])
            peak = max(Y)
            X = [(y << 28) // peak for y in Y]
    check(min(X) > 0, 'positive vector')
    if quick:
        # A uniform vector gives a coarser bound on the six-bit table.
        chk.check('six-bit iteration', len(X) == 2048 and max(X) == unit)
        X = [unit] * len(rows)
        bound = 4200000
    else:
        chk.check('nine-bit rows', len(X) == len(rows) == 131072)
        chk.check('vector range', min(X) == 95139454 and max(X) == unit)
        chk.check('vector sum', sum(X) == 15520975633496)
        bound = cap
    for x, (i, j, a, b) in zip(X, rows):
        v = a * X[i] + b * X[j]
        t = a * X[i ^ half] + b * X[j ^ half]
        check((100 * v) ** order + (100 * t) ** order <= (bound * x) ** order, 'pair row')
    chk.check(f'pair inequalities at {bound}', len(rows) == len(X))
    ln2, _ = logs(3)
    low, _ = logs(z + 100, z - 100)
    _, high = logs(cap + 10**6, cap - 10**6, 121)
    check(
        11 * (high - 2 * F(63092975, 10**8) * low) < 12 * ln2 * F(9090, 10000),
        'pair exponent',
    )
    check(
        F(63092975, 10**8) * low > F(10, 22) * F(9090, 10000) * logs(3)[1],
        'gain absorption',
    )


def main() -> int:
    args = evidence_parser(__doc__ or 'Periodic site checks').parse_args()
    chk = Checker()
    arithmetic(chk)
    pair_certificate(chk, args.quick)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
