"""Check L16162 with Python integers and rational enclosures.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L16162_periodic_site_exponent/evidence/main.py

Uses the repository harness and the clock arithmetic module in L16161.
Allow a few seconds. Check the entropy interval, the cut inequalities,
the conditional exponent and the cyclic shift norm through length 9
(5 with --quick). These checks do not establish separation, the
limiting argument or a numerical bound on the sub-entropy sum.
"""

import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

helpers = Path(__file__).resolve().parents[2].joinpath(
    'L16161_periodic_excess_clock', 'evidence', 'util'
)
sys.path.insert(0, str(helpers))
from clock_arithmetic import check, logs


def arithmetic(chk):
    ln2_lo, ln2_hi = logs(3)
    a, b = logs(2)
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
    check(ln2_lo > F(693147, 10**6) and ln2_hi < F(694, 1000), 'log 2')
    check(1584 * ln2_hi < 1000 * a and 1000 * b < 1585 * ln2_lo, 'theta')
    check(F(2 * 10**9, 694 * 1585**2) > F(114, 100), 'curvature value')
    check(63092975**25 > 3**12 * 36907025**25, 'slope')
    diff = F(656, 10**6)
    drift = diff * F(100, 48)
    check(drift + F(59 * 14, 100000) < F(14, 1000), 'third cut')
    check((F(14, 1000) - drift) ** 2 * 4 * 114 > 100 * diff, 'first cuts')
    z = F(83, 50)
    m = (1 + z * z) ** 2 + 4 * z * z
    _, upper = logs(m + 1, m - 1, 401)
    low, _ = logs(z + 1, z - 1)
    chk.check(
        'conditional exponent below 9484 over 10000',
        676 * (upper * F(1, 2) - 2 * F(63092975, 10**8) * low) < F(9484, 10) * ln2_lo,
    )


def shift_norm(chk, quick):
    # Group the residues by odd count and keep the integer block correction.
    z = F(83, 50)
    square = (1 + z * z) ** 2 + 4 * z * z
    for length in range(1, 6 if quick else 10):
        size = 1 << length
        groups = [[] for _ in range(length + 1)]
        for x in range(size):
            y = x
            j = 0
            for _ in range(length):
                if y & 1:
                    j += 1
                    y = 3 * y + 1
                y >>= 1
            groups[j].append((x, size * y - 3**j * x))
        for j, group in enumerate(groups):
            shifts = Counter()
            refined = Counter()
            for x, a in group:
                for y, b in group:
                    v = (x - y) % size
                    shifts[v] += 1
                    refined[v, a - b] += 1
            energy = sum(c * c for c in shifts.values())
            split = sum(c * c for c in refined.values())
            chk.check(
                f'length {length}, count {j}, cyclic and augmented shifts',
                0 < split <= energy and energy * z ** (4 * j) <= square**length,
            )


def main() -> int:
    args = evidence_parser(__doc__ or 'Periodic site checks').parse_args()
    chk = Checker()
    arithmetic(chk)
    shift_norm(chk, args.quick)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
