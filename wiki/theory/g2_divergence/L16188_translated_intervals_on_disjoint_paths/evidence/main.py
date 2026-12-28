"""Check variable parity weights, the packing exponent and entropy.

Allow a few seconds using the repository checker, integers and
exact fractions. For each length from one through seven, alternate
weights 83/50 and 5/4. Enumerate all binary residues, verify the
parity permutation and the affine lift, and square the correlation
at each cyclic shift after clearing denominators.

The logarithm series with a geometric remainder uses the first
omitted odd power 81, or 401 for the pressure. Check both endpoints
for the entropy, the derivative and curvature estimates, the
completed square, the summability power and the height comparison.
The other two evidence programs share the arithmetic in this folder.

With '--quick' the word lengths end at four. Both modes check all
constants. Finite words do not establish the asymptotic packing
bound or give a starting scale for separation.

Run from the repository root with
uv run --no-sync python wiki/theory/g2_divergence/L16188_translated_intervals_on_disjoint_paths/evidence/main.py
"""

import sys
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent.joinpath('util')))
from open_paths import check, logs, step


def arithmetic():
    ln2_lo, ln2_hi = logs(3)
    a, b = logs(2)
    check(ln2_lo > F(693147, 10**6) and ln2_hi < 1, 'log 2')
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
    return F(63092975, 10**8), F(63092976, 10**8)


def constants(k, upper_k):
    ll, lh = logs(3)
    al, ah = logs(2)
    check(1584 * lh < 1000 * al and 1000 * ah < 1585 * ll, 'theta')
    check(lh < F(694, 1000), 'ln2')
    z = F(83, 50)
    m = (1 + z * z) ** 2 + 4 * z * z
    _, upper = logs(m + 1, m - 1, 401)
    low, _ = logs(z + 1, z - 1)
    check(F(2, 3) * (upper * F(1, 2) - 2 * k * low) < F(93529, 100000) * ll, 'pressure')
    check(k * low > F(1, 8) * lh, 'terminal slope')
    s = z * z
    slope = F(6 * s + 2 * s * s, m)
    check(slope == F(198251642, 157043321) < F(127, 100), 'derivative')
    check(2 * k > F(126, 100) and upper_k < 2 * 2 * ll * F(9, 32), 'tilt ratios')
    check(2 * low > lh, 'base tilt')
    check(low > F(lh, 8 * k) + F(16, 9) * (slope - 2 * k), 'linear coefficient')
    check(k * k > F(101, 100) * 2 * lh * F(9, 32), 'dual curvature')
    check(F(93529, 100000) + F(100, 192 * 101) < F(94045, 100000), 'direct exponent')
    check(F(94045, 100000) < F(1881, 2000) < F(94995552, 10**8), 'power')
    return 2000 * 10000 > 10632 * 1881


def correlations(limit):
    pairs = 0
    for length in range(1, limit + 1):
        size = 1 << length
        weights = ((83, 50), (5, 4)) * length
        bounds = 1
        for a, b in weights[:length]:
            bounds *= (a * a + b * b) ** 2 + 4 * a * a * b * b
        values = []
        words = set()
        for x in range(size):
            y, z = x, x + size
            word = 0
            value = 1
            for a, b in weights[:length]:
                word = 2 * word + (y & 1)
                value *= a if y & 1 else b
                y, z = step(y), step(z)
            words.add(word)
            check(y < z - y == 3 ** word.bit_count(), 'endpoint and lift')
            values.append(value)
        check(len(words) == size, 'parity permutation')
        total = 0
        for shift in range(size):
            total += (
                sum(v * values[(x + shift) % size] for x, v in enumerate(values)) ** 2
            )
            pairs += size
        check(total <= bounds, 'weighted correlations')
    return pairs


def main() -> int:
    args = evidence_parser(__doc__ or 'Check parity correlations.').parse_args()
    chk = Checker()
    k, upper_k = arithmetic()
    chk.check('entropy, pressure, tilt, packing and height', constants(k, upper_k))
    limit = 4 if args.quick else 7
    chk.check(
        f'all cyclic pairs through length {limit}',
        correlations(limit) == (340 if args.quick else 21844),
    )
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
