"""Certify eleven bounds for the multiplicity of signed records.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15650_signed_records_with_unequal_letter_weights/evidence/main.py
The full mode checks eleven rows. Use --quick for the two upper endpoints.
The checks take a few seconds with integer and rational arithmetic.
They verify the finite parameters and leave the kernel argument to the proof.
"""

from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt

from tools import Checker, evidence_parser


@lru_cache(None)
def log_bounds(x):
    """Enclose log2 of a positive rational using a geometric tail bound."""

    def series(y):
        if not 1 <= y <= 2:
            raise ValueError(y)
        z = (y - 1) / (y + 1)
        low = sum(z**k / k for k in range(1, 48, 2))
        return low, low + z**49 / (49 * (1 - z**2))

    x = Q(x)
    exponent = x.numerator.bit_length() - x.denominator.bit_length()
    if x < Q(2) ** exponent:
        exponent -= 1
    a, b = series(x / Q(2) ** exponent)
    c, d = series(Q(2))
    return exponent + a / d, exponent + b / c


def entropy_bounds(x):
    low, high = log_bounds(1 / x)
    other_low, other_high = log_bounds(1 / (1 - x))
    return x * low + (1 - x) * other_low, x * high + (1 - x) * other_high


def root(x):
    return Q(isqrt(x * 10**26 // 1), 10**13)


SCALE = 10**12
C_SCALE = 10**7
theta, upper = log_bounds(3)


def ceil(x):
    return -((-x) // 1)


def upper_power(x):
    """Bound 2**x using the positive series for exp, rounding every term up."""
    k = x // 1
    arg = ceil((x - k) * 693147180560)
    if arg > SCALE:
        raise ValueError(f'exponential argument too large at {x}')
    term = total = SCALE
    for h in range(1, 16):
        term = (term * arg + h * SCALE - 1) // (h * SCALE)
        total += term
    # exp(t) with 0 <= t <= 1 has tail from 16 at most 2/16! < 1/SCALE.
    return Q(total + 1, SCALE) * Q(2) ** k


def check_negative_type(c):
    """Bareiss pivots are the leading principal minors on the contrast basis."""
    n = len(c) - 1
    a = [[c[i][n] + c[n][j] - c[i][j] for j in range(n)] for i in range(n)]
    previous = 1
    for k in range(n):
        pivot = a[k][k]
        if pivot <= 0:
            raise ValueError(f'nonpositive leading minor {k + 1}')
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j], rem = divmod(a[i][j] * pivot - a[i][k] * a[k][j], previous)
                if rem:
                    raise ValueError(f'inexact division at pivot {k + 1}')
        previous = pivot


@lru_cache(None)
def data(q):
    letters = [(2,), (4,)]
    for _ in range(1 if q == 8 else 2):
        letters = [
            (*x, u, v)
            for x in letters
            for u in (1, 2, 4)
            for v in (2, 4)
            if x[-1] <= 2 * u and u <= v
        ]
    weights = (9, 12, 8) if q == 8 else (81, 108, 72, 96, 64)
    labels = [sum(a * b for a, b in zip(x, weights, strict=True)) for x in letters]
    diff = [[x - y for y in labels] for x in labels]
    multiplicity = {}
    for row in diff:
        for t in row:
            multiplicity[t] = multiplicity.get(t, 0) + 1
    if not (len(labels) == len(set(labels)) == q):
        raise ValueError(f'alphabet size mismatch at q={q}')
    if len(multiplicity) - 1 != (40 if q == 8 else 428):
        raise ValueError(f'difference count mismatch at q={q}')
    base = Q('1.3')
    gamma = Q('.4') if q == 8 else Q('.55')
    cost = {
        h: (base + gamma * log_bounds(Q(q, h))[0]) * C_SCALE // 1
        for h in set(multiplicity.values())
    }
    c = [[cost[multiplicity[t]] if t else 0 for t in row] for row in diff]
    check_negative_type(c)
    weights = [[multiplicity[t] ** 2 if t else 0 for t in row] for row in diff]
    return labels, c, weights


@lru_cache(None)
def conditional_entropy(counts):
    total = sum(counts)
    lower = log_bounds(total)[0]
    for weight in set(counts) - {0}:
        lower -= Q(weight * counts.count(weight), total) * log_bounds(weight)[1]
    return lower


def trial_weight(h, cond, total):
    """Find a trial numerator by bisection. Exact entropy is checked separately."""
    grid = 1 << 64

    def estimate(p):
        # Estimate -log2(p/SCALE) by binary squaring for the parameter search.
        k = SCALE.bit_length() - p.bit_length()
        if p << k > SCALE:
            k -= 1
        u = SCALE * grid // (p << k)
        value = k * grid
        for bit in range(63, -1, -1):
            u = u * u // grid
            if u >= 2 * grid:
                value += 1 << bit
                u //= 2
        return value

    low, high = 0, SCALE // (2 * total)
    target = ceil((h + Q(1, 10**8)) * grid * SCALE)
    entropy = cond * grid // 1
    while high - low > 1:
        mid = (low + high) // 2
        p = mid * total
        rest = SCALE - p
        if p * (estimate(p) + entropy) + rest * estimate(rest) < target:
            low = mid
        else:
            high = mid
    return high


def weighted_rates(q, radius):
    labels, c, weights = data(q)
    index = range(q)
    target = entropy_bounds(radius)[1] + radius * log_bounds(q - 1)[1]
    p = []
    min_entropy = Q(10)
    for i, row in enumerate(weights):
        cond = conditional_entropy(tuple(sorted(row)))
        total = sum(row)
        w = trial_weight(target, cond, total)
        change = Q(w * total, SCALE)
        if not (0 < change < Q(1, 2)):
            raise ValueError('0 < change < Q(1, 2)')
        entropy = entropy_bounds(change)[0] + change * cond
        min_entropy = min(min_entropy, entropy)
        p.append([w * value for value in row])
        p[i][i] = SCALE - total * w
    if min_entropy < target:
        raise ValueError(f'row entropy too small at q={q}, radius={radius}')
    r = []
    for z in index:
        norm = sum(p[i][z] for i in index)
        r.append([p[i][z] * SCALE // norm for i in index])
        r[z][z] += SCALE - sum(r[z])
    cr = [[sum(c[i][j] * r[z][j] for j in index) for z in index] for i in index]
    rcr = [sum(cr[i][z] * r[z][i] for i in index) for z in index]
    a = [sum(p[i][z] * (2 * SCALE * cr[i][z] - rcr[z]) for z in index) for i in index]
    top = {}
    for i in index:
        for j in index:
            b = Q(sum(p[i][z] * p[j][z] for z in index), SCALE**2)
            exponent = Q(a[i] + a[j] - 2 * c[i][j] * SCALE**3, 2 * C_SCALE * SCALE**3)
            key = labels[i] - labels[j]
            top[key] = max(top.get(key, 0), b * upper_power(exponent))
    bits = log_bounds(q)[1]
    return bits - min_entropy, bits + log_bounds(sum(top.values()))[1]


def rates(cap, beta, params):
    dl, dh = log_bounds(cap / 4)
    dl -= upper / 2
    dh -= theta / 2
    sl, sh = 2 * theta - 3, 2 * upper - 3
    if not (sh < dl < dh < 2 * sl < 2 * sh < 2 - upper):
        raise ValueError('sh < dl < dh < 2 * sl < 2 * sh < 2 - upper')
    x, y, z = map(Q, params.split())
    if not (0 < x < Q(2, 3)):
        raise ValueError('0 < x < Q(2, 3)')
    R = 2 * theta / beta
    D = (2 - theta - dl) * (entropy_bounds(x)[1] + x)
    ell = (2 - x - 2 * root(2 * x * (1 - x))) / 3
    E = (2 - theta - dl) * upper * (1 + ell)
    for q, u, frequency in ((8, y, 2 * sh - dl), (30, z, dh - sl)):
        d, e = weighted_rates(q, u)
        if min(d, e) <= 0:
            raise ValueError(f'nonpositive rate bound at q={q}')
        D += frequency * d
        E += frequency * e
    return R - D, 2 - E / R


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    ternary = [3 * x + 2 * y for x, y in [(2, 2), (2, 4), (4, 4)]]
    check.check(
        'three-letter differences',
        {x - y for x in ternary for y in ternary if x > y} == {4, 6, 10},
    )
    log_2 = 2 * sum(Q(1, k * 3**k) for k in range(1, 46, 2))
    check.check(
        'logarithm ceiling', log_2 + 2 * Q(9, 8 * 47 * 3**47) < Q(693147180560, SCALE)
    )
    rows = [
        ('4.2', '.669039', '.19936 .03065 .02090'),
        ('4.8', '.396647', '.09824 .05433 .03959'),
        ('5', '.304166', '.08160 .06543 .04883'),
        ('5.05', '.280929', '.07822 .06839 .05133'),
        ('5.08', '.266965', '.07632 .07020 .05286'),
        ('5.10', '.257639', '.07510 .07142 .05390'),
        ('5.11', '.252983', '.07451 .07203 .05442'),
        ('5.12', '.248307', '.07392 .07265 .05495'),
        ('5.14', '.253277', '.08328 .06406 .04768'),
        ('5.15', '.248666', '.08262 .06459 .04812'),
        (Q(98, 19), '.245027', '.08211 .06501 .04847'),
    ]
    for end, power, params in [rows[7], rows[-1]] if args.quick else rows:
        cap = Q('8.16') if Q(end) <= Q('5.12') else Q('8.08')
        margin, exponent = rates(cap, Q(end), params)
        check.check(f'beta={end}, rate slack > .0000055', margin > Q('.0000055'))
        check.check(f'beta={end}, exponent > {power}', exponent > Q(power))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
