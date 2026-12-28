"""Check the constants and finite slice identities in the three-word bound.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L15438_odd_cycle_visits_above_three/evidence/main.py
Both modes use 160-bit Arb balls and exact fractions, taking about a second
or less. The quick option reduces only the slice samples. No cycle, limit,
or published logarithm estimate is tested.
"""

from fractions import Fraction
from itertools import product
from math import comb

from flint import arb, ctx

from tools import Checker, evidence_parser

# Limiting ratio, rho, tau, delta, A, visit exponent, denominator exponent.
ROWS = [
    ('3', '.120', '.0107745', '.1573864', '.18175485', '.07008', '.3855'),
    ('3.05', '.138', '.0135600', '.1714920', '.18720675', '.04219', '.2253'),
    ('3.1034', '.162', '.0174898', '.1878855', '.19294187', '.01284', '.0665'),
    ('3.125', '.173', '.0192106', '.1949419', '.19523673', '.00110', '.00565'),
    ('3.127', '.174', '.0193494', '.1956082', '.19544850', '.000024', '.000125'),
    ('3.12704', '.174', '.0193442', '.1956216', '.19545273', '.000003', '.000015'),
    ('27/8', '.500', '.0417060', '.3000836', '.22083897', None, None),
]


def log(x):
    return arb(x).log() / arb(2).log()


def entropy(x):
    return -x * log(x) - (1 - x) * log(1 - x)


def bounds(check):
    """Check each branch of the local and full-period inequalities."""
    theta = log(3)
    p, c = theta - 1, 2 - theta
    e = 3 - theta
    gamma = 2 * e - log(arb(27) / 5)
    g = arb('5.11631')
    C = arb('3.86')
    check.check('source slack', arb('4.1163051') + arb('.000004') < g - 1)
    check.check(
        'forward phases',
        0 < c < p < 2 * c
        and 2 * p - c < 2 * c
        and 2 * p - c < arb('.79')
        and 3 * p - 2 * c < 1,
    )
    check.check('signed sum exponents', 3 - 2 * theta < 0 < 6 - 3 * theta)
    check.check('all table rows', len(ROWS) == 7)
    check.check('rational block cutoff', 1 / g + 3 * arb('.266') < 1)

    for row in ROWS:
        R, rho, tau, delta, A = map(arb, row[:5])
        name = row[0]
        D = log(R / 2)
        n = D / theta
        d = (D - p) / theta
        singles = n - 2 * d
        Q = singles + theta * d
        threshold = 2 * (rho - tau) * (1 - rho - tau)
        threshold /= 1 + 2 * (tau * (1 - tau)).sqrt()
        check.check(
            f'{name} slice and strict distance',
            0 < tau < rho <= arb(1) / 2 and delta - threshold > arb('1e-7'),
        )
        Z = entropy(rho) - entropy(tau) + (arb(3) / 2 - theta) * delta
        F = e * n - gamma * d - singles * Z
        B = singles * (Z + theta * delta / 4)
        T = 2 * n / 3
        check.check(
            f'{name} signed rates',
            singles > 0 and 0 < F < 2 * A and F + B < 3 * A and A < T,
            f'F/2={F / 2}, (F+B)/3={(F + B) / 3}',
        )
        check.check(
            f'{name} close pairs',
            A + 3 / C < 1
            and arb('.70') < C * A < arb('.86')
            and 1 > (3 - C * A) * arb('.40')
            and C * A > (T - A) * (3 - C * A) / (2 * A),
        )
        check.check(
            f'{name} separated intervals and single words',
            T < arb('.32')
            and T < arb('.40') * C * A
            and Q < arb('.432')
            and arb('.433') < arb('.63') * C * A,
        )
        if row[5] is None:
            check.check('moving endpoint', R == arb(27) / 8 and A * arb('4.5281') < 1)
            continue

        eta, b = map(arb, row[5:])
        check.check(
            f'{name} integer visits',
            D < 2 * p - c and C < g and 1 - g * A > eta > 0,
        )
        check.check(
            f'{name} rational visits',
            (2 * singles + d * log(10)) / 3 < arb('.265') * g * A
            and Q < arb('.40') * g * A,
        )
        r0 = 1 / g
        sc = Q / (1 - b * Q)
        alpha = 1 + b * sc
        check.check(
            f'{name} coarse denominator bounds',
            0 < b < 1
            and Q / (1 - b) < 1
            and sc < arb('.431')
            and alpha * A < arb('.213')
            and alpha * T < arb('.287'),
        )
        # Check both affine branches, avoiding an interval maximum.
        first = 3 * A * alpha - 2 * r0
        second = first + (2 * n - 3 * A) * (alpha - r0 / A)
        check.check(
            f'{name} denominator at the ceiling and the lower endpoint',
            first < arb('.263')
            and second < arb('.263')
            and 2 * n * b < arb('.29')
            and (g + b) * A < 1,
            f'first={first}, second={second}, margin={1 - (g + b) * A}',
        )


def slice(n, h):
    """Recover the three-term coefficients by exact orthogonalization."""
    levels = range(h + 1)
    weights = [Fraction(comb(h, z) * comb(n - h, h - z), comb(n, h)) for z in levels]

    def inner(x, y):
        return sum(weights[z] * x[z] * y[z] for z in levels)

    basis = []
    ranks = [comb(n, i) - (comb(n, i - 1) if i else 0) for i in levels]
    for i in levels:
        vector = [Fraction(z**i) for z in levels]
        for p in basis:
            scale = inner(p, vector) / inner(p, p)
            vector = [vector[z] - scale * p[z] for z in levels]
        vector = [a / vector[h] for a in vector]
        if inner(vector, vector) * ranks[i] != 1:
            return False
        basis.append(vector)

    prior = 0
    for i, p in enumerate(basis):
        upper = (
            0
            if i == h
            else Fraction(
                (h - i) * (n - h - i) * (n - i + 1), (n - 2 * i + 1) * (n - 2 * i)
            )
        )
        lower = prior * ranks[i - 1] / ranks[i] if i else 0
        for z in levels:
            value = (upper + lower) * p[z]
            if i:
                value -= lower * basis[i - 1][z]
            if i < h:
                value -= upper * basis[i + 1][z]
            if value != (h - z) * p[z]:
                return False
        prior = upper
    return True


def symbols(check):
    """Enumerate the local tests in the signed Fourier and entropy bounds."""
    pairs = [(0, 0), (0, 1), (1, 1)]
    sums = {
        (x[0] + y[0] + z[0], x[1] + y[1] + z[1]) for x, y, z in product(pairs, repeat=3)
    }
    check.check('paired three-term sums', len(sums) == 10)
    passed = 0
    for x, y, z, w in product(pairs, repeat=4):
        zero = all(x[i] + y[i] == z[i] + w[i] for i in range(2))
        if zero != (sorted((x, y)) == sorted((z, w))):
            check.check(
                'paired symbols identify the multiset', False, str((x, y, z, w))
            )
        passed += zero
    check.check('paired probability', passed == 15)
    counts = [0, 0, 0]
    locations = [0] * 4
    for bits in product(range(2), repeat=4):
        x, y, z, w = bits
        D = x + y - z - w
        counts[abs(D)] += 1
        if abs(D) == 1:
            i = bits.index(int(sum(bits) == 1))
            locations[i] += 1
            check.check(
                f'minority sign {bits}', D == (2 * w - 1 if i == 2 else 1 - 2 * w)
            )
    check.check(
        'single-bit probabilities', counts == [6, 8, 2] and locations == [2] * 4
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    ctx.prec = 160
    check = Checker()
    bounds(check)
    symbols(check)
    for n in range(2, 9 if args.quick else 17):
        for h in range(1, n // 2 + 1):
            check.check(f'slice n={n} h={h}', slice(n, h))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
