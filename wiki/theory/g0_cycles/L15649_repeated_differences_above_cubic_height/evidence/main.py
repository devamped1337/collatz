"""Check the root bounds and ranks of the weighted Taylor matrices.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15649_repeated_differences_above_cubic_height/evidence/main.py
The full mode checks all eight rows. Use --quick for the first three.
Both modes use integer and rational arithmetic and take a few seconds
or less. They cover the finite inequalities in the proof.
"""

from fractions import Fraction as Q
from math import comb, isqrt

from tools import Checker, evidence_parser


def root(x):
    return Q(isqrt(x * 10**26 // 1), 10**13)


def check_jets(degree, a, b, target):
    # Substitute v=exp(t)(1+u), preserving weighted order.
    # Divide the t^i v^j column by i!, then scale the row by k!.
    mod = 65521
    columns = [(i, j) for j in range(degree + 1) for i in range(degree - j + 1)]
    pivots = [None] * len(columns)
    rank = 0
    for h in range(degree + 1):
        for k in range(len(columns)):
            if a * k + b * h >= target:
                break
            coeff = [
                comb(j, h) * comb(k, i) * pow(j, k - i, mod) % mod if i <= k else 0
                for i, j in columns
            ]
            for p, row in enumerate(pivots):
                if not coeff[p]:
                    continue
                if row is None:
                    inv = pow(coeff[p], -1, mod)
                    pivots[p] = [u * inv % mod for u in coeff]
                    rank += 1
                    break
                x = coeff[p]
                for c in range(p, len(columns)):
                    coeff[c] = (coeff[c] - x * row[c]) % mod
            if rank == len(columns):
                return
    raise ValueError((degree, rank, len(columns)))


def check_strip(beta, a):
    s = root(a * (beta - 1))
    small = root(a * (beta - 2 + a))
    slope = 1 - a / small - (1 - a) / (2 * s) - a**2 / (72 * small**3)
    if not (s > 1 and a < small and slope > Q('.333') and 5 * a / 2 < 2 * small - 1):
        raise ValueError((beta, a, 'root bounds'))
    cutoff = Q('.10')
    end = root(a * (beta - 1 - cutoff))

    def err(degree):
        return a / (2 * degree) + a * a / (8 * degree * degree * small)

    if err(3) + Q('.00021854') >= s - 1 + cutoff * slope:
        raise ValueError((beta, a, 'positive z'))
    degree = 3
    while err(degree) >= s - 1:
        check_jets(degree, a, beta - 1, degree * (2 * end - 1))
        degree += 1
    return degree - 1


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    rows = [
        ('4.20', '.380'),
        ('4.80', '.298'),
        ('5', '.270'),
        ('5.05', '.260'),
        ('5.08', '.255'),
        ('5.10', '.250'),
        ('5.11', '.247'),
        ('5.15', '.244'),
    ]
    selected = rows[:3] if args.quick else rows
    for beta, exponent in selected:
        last = check_strip(Q(beta), Q(exponent))
        check.check(f'beta={beta}, a={exponent}, last jet degree {last}', last <= 19)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
