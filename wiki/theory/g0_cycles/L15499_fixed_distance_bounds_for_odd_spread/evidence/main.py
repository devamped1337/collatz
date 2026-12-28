"""Check the height, code, and rank inequalities in L15499.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15499_fixed_distance_bounds_for_odd_spread/evidence/main.py
Allow a few seconds for either mode. Use rational arithmetic for the cubic,
Arb balls for logarithms and tangents, and integers for the sign tests.
No nontrivial positive integer cycle is known. The checks concern the
steps of the proof, taking the quoted inputs at their recorded standing.
"""

from fractions import Fraction
from itertools import product
from math import comb

from flint import arb, ctx

from tools import Checker, evidence_parser


def log(x):
    return arb(x).log() / arb(2).log()


def entropy(x):
    return -x * log(x) - (1 - x) * log(1 - x)


def height(check):
    """Separate the prime-power, cubic, and logarithm bounds."""
    h = arb(8_000_000)
    tail = sum(h ** (arb(1) / j - 1) for j in range(2, 10))
    tail += log(h) * h ** (-arb(9) / 10)
    cost = arb('3.88681')
    check.check(
        'cost of the denominator at the lower endpoint',
        h.log() > arb(10) / 9
        and arb('1.000081') * (1 + tail) < arb('1.00049')
        and 1 + 2 * arb('1.00049') / arb(2).log() < cost
        and 1 + arb(1) / 36260 < arb('1.000081'),
    )

    def cubic(a, s):
        return (1225 - s) ** 2 - a * s * (s - 25) * (s - 49)

    def slope(a, s):
        return 2 * (s - 1225) - a * (3 * s**2 - 148 * s + 1225)

    def curvature(a, s):
        return 2 - a * (6 * s - 148)

    lo, hi = Fraction('10.63'), Fraction('10.64')
    a, b = Fraction('251.60'), Fraction('251.61')
    check.check(
        'minimum on the first interval',
        -111 < slope(a, lo) < 0 < slope(a, hi) < 111
        and slope(a, 25) > 0
        and curvature(a, hi) > 0
        and cubic(a, lo) > 32 > 111 * (hi - lo),
    )
    check.check(
        'lower tangent on the second interval',
        curvature(-a, 25) > 0
        and all(cubic(-a, 39) + slope(-a, 39) * (s - 39) > 0 for s in (25, 49)),
    )
    check.check(
        'positive subinterval and length',
        curvature(b, hi) > 0
        and max(cubic(b, lo), cubic(b, hi)) < 0
        and lo < Fraction('3.261') ** 2 < Fraction('3.2615') ** 2 < hi
        and Fraction('3.2615') - Fraction('3.261') == Fraction(1, 2000)
        and 2000 * 1225 == 2_450_000
        and 70 * 7 * 12 == 1176 * 5,
    )
    residue = arb('8102.182')
    growth = log(arb('251.60')) - cost
    check.check(
        'outer slopes and choice of odd exponent',
        arb(3).log() - 19 * arb(2).log() / 12 > arb(1) / 1500
        and arb(4).log() - arb(3).log() > arb(1) / 1500
        and arb(73122192) / 9025 < residue
        and arb('4.088') < growth < arb('4.089')
        and 4_000_000 * growth < 2**24,
    )
    nonzero = cost + log(residue)
    zero = log(arb('251.61') * residue)
    check.check(
        'exponents and cost of the last two powers',
        nonzero / growth < arb('4.126754')
        and zero / growth < arb('5.126768')
        and 2 * nonzero + log(arb(140) / 45) < 36
        and 2 * zero + log(arb(6 * 2_450_000) / 45) < 61,
    )


def distances(check):
    """Bound pruning, both tails, and both three-letter entropy costs."""
    theta = log(3)
    y = arb('.378')
    t = y / (2 * (1 - y))
    loss = log(3 * (1 - y))
    n = arb(10_000_000)
    check.check(
        'pruning and positive degree surplus',
        2 * n * 2 ** (-arb('.001') * n) < arb(1) / 2
        and log(arb(4) / 3) < arb('.416')
        and loss < arb('.91')
        and loss + y * log(t) > 0
        and arb('.0003') * log(t) > -arb('.001'),
    )
    u, v = arb('.006'), arb('.01')
    check.check(
        'tilts without negative eigenvalues and upper tails',
        u.exp() < 2
        and t * v.exp() < 1
        and n * (u * (arb('.335') - arb(1) / 3) - u**2 / 8) > 54
        and n * (v * arb('.0003') - arb('.13') * v**2 / 8) > 13,
    )
    check.check(
        'costs of the three-letter positions',
        (1 + y) * theta < arb('2.18408')
        and arb('.0003') * theta < arb('.00048')
        and log(9 * (1 + 6 * t**2) / (1 + 2 * t) ** 2) < arb('2.43587'),
    )
    check.check(
        'excess for a shared endpoint',
        1 - entropy(arb(1) / 4) < arb('.189')
        and arb('.001') + arb('.189') * arb('.155') < arb('.031')
        and log(arb(4) / 3) - arb('.335') > arb('.08'),
    )


def slice_bounds(check, tau, q0, coefficient, point, cap):
    """Check the ends of the interval and the tangent near the maximum."""
    theta = log(3)
    first = 2 - theta
    gamma = arb(3) / 2 - 3 * theta / 4
    scale = 1 + 2 * (tau * (1 - tau)).sqrt()

    def radius(q):
        return 2 * (q * (1 - q) - tau * (1 - tau)) / scale + arb('.0002')

    check.check(
        f'first alternative at {q0}',
        first + entropy(q0) + arb('.00048') < coefficient
        and q0 - tau > arb(130) / 10**7
        and radius(arb('.335')) < arb('.155')
        and 2 * (1 - 2 * tau) < scale
        and log((1 - tau) / tau) < arb('3.1')
        and 128 * arb('3.1') + 7 < 512,
    )
    check.check(
        f'adjacent coefficients at {tau}',
        tau - arb(1) / 10**7 > arb('.109')
        and tau + arb(129) / 10**7 < arb('.112')
        and 1 - 2 * arb('.112') > arb('.77')
        and (arb('.109') * (1 - arb('.109'))).sqrt() > arb('.31')
        and (arb('.112') * (1 - arb('.112'))).sqrt() < arb('.32')
        and arb('.32') / arb('.77') + arb(1) / (8 * arb('.31')) < 1
        and arb(6) / 10**7 + 20 * arb('.08') / 129**2 < arb('.0001')
        and arb('.0001') / arb('.155') > arb(2) ** -14,
    )
    q = point
    d = radius(q)
    a, e, w = q - d / 2, 1 - q - d / 2, 1 - d
    g = 2 * first - q + 2 * entropy(q) + (gamma - 1) * d - w * entropy(a / w)
    slope = -1 + 2 * log((1 - q) / q) + log(a / e)
    slope += (gamma - 1 + log(w / (a * e).sqrt())) * 2 * (1 - 2 * q) / scale
    check.check(
        f'concave tangent at {point}',
        q0 < point < arb('.335')
        and g + slope * (q0 - q) < cap
        and g + slope * (arb('.335') - q) < cap,
        f'value {g}, slope {slope}',
    )


def rank(check, ratio, phase, exponent, bits, first, second):
    """Use the full period in the denominator test and the reduced one in height."""
    theta = log(3)
    beta = arb(1) / 65536
    B = arb(2**24)
    t = arb(25_700_000)
    low, high = arb('.5849625'), arb('.584963')
    cap = phase + arb('1e-8')
    check.check(
        f'preliminary count at {ratio}',
        4 ** (1 - beta) > ratio
        and 3**beta < 2
        and log(1 + 6 * ratio * (arb(2) ** bits) / 3) + theta < 66
        and (exponent + beta) * B + 66 < 4 * B * theta
        and 4 * beta + 66 < 67
        and 4 * ratio * B * 2 ** (-(1 - beta) * B) / (3 * arb(2).log()) < arb(1) / 8
        and (1 - beta) * B * arb(2).log() > 1
        and ratio < 2 ** (arb(7) / 4)
        and 6 * ratio + 1 < 32
        and (theta - beta - arb(3) / 2) * B > 5 * theta + 5,
    )
    check.check(
        f'phase conditions at {ratio}',
        2 ** (-B / 2) / (3 * arb(2).log()) < arb('1e-10')
        and 2 ** (-B) < arb('1e-10')
        and 2 ** (1 + phase - arb('.0000011')) > ratio
        and 2 * 2 ** (-arb('.0000011')) / ratio > arb(1) / 2
        and low < theta - 1 < high - arb('1e-10')
        and phase > high
        and 2 * low - 1 - (phase - low) > arb('1e-7')
        and high - 1 + phase < 1 - high,
    )
    rate = (theta - beta) / exponent
    check.check(
        f'size assumptions at {ratio}',
        (B - 24) / cap > t
        and (2 * low - cap) * t - 2 > 10**7
        and cap - low + 1 / t < arb('.13') * (2 * low - cap - 2 / t)
        and 24 + 67 / exponent < 38
        and arb('.416') * high + arb('.494') * (cap - low) < arb('.28')
        and rate > arb('.30')
        and arb('.02') * t > 40 + 10 * log(t + 1),
    )
    for k, a, b in [(2, first, arb('2.18408')), (3, second, arb('2.43587'))]:
        slope = 2 * a - b
        p = low if slope < 0 else high
        gap = k * rate - (b - a) * cap - slope * p
        check.check(
            f'coefficient {k} at {ratio}',
            a < b and abs(slope) < 1 and gap > arb('.00004'),
            f'gap {gap}',
        )
    check.check(
        'contradiction at the cutoff',
        arb('.00004') * t > 720 + 6 * log(t + 1)
        and arb('.00004') > 6 / ((t + 1) * arb(2).log()),
    )


def sign_tests(check, bound):
    """Check minority decoding and the cancellation of sign multiplicities."""
    letters = [(0, 0), (0, 1), (1, 1)]
    differences = {(a - x, b - y) for (a, b), (x, y) in product(letters, repeat=2)}
    check.check('six nonzero differences', len(differences - {(0, 0)}) == 6)
    counts = [0] * 4
    for bits in product((0, 1), repeat=4):
        x, z, w, y = bits
        if abs(x - z) == abs(w - y):
            continue
        minority = bits.index(int(sum(bits) == 1))
        counts[minority] += 1
        sign = 2 * w - 1 if minority == 1 else 1 - 2 * w
        check.check(f'minority at {bits}', x + y - z - w == sign)
    check.check('equal role counts', counts == [2] * 4)
    for n in range(2, bound + 1):
        for h in range(1, n // 2 + 1):
            # Fix the first h positions with all signs positive.
            by_distance = [0] * (h + 1)
            for y in product((-1, 0, 1), repeat=n):
                if sum(map(abs, y)) == h and -1 not in y[:h]:
                    by_distance[sum(map(abs, y[h:]))] += 1
            check.check(
                f'compatible signs at n={n}, h={h}',
                by_distance
                == [2**i * comb(h, i) * comb(n - h, i) for i in range(h + 1)],
            )


def main():
    args = evidence_parser(__doc__).parse_args()
    ctx.prec = 160
    check = Checker()
    height(check)
    distances(check)
    for tau, q0, first, point, second, ratio, phase, exponent, bits in [
        (
            '.1117',
            '.1118',
            '.92085',
            '.33045',
            '1.47757',
            '3.12725',
            '.64490',
            arb(98) / 19,
            53,
        ),
        (
            '.1098',
            '.1099',
            '.91514',
            '.33006',
            '1.47845',
            '3.139',
            '.65031',
            arb('5.1268'),
            61,
        ),
    ]:
        slice_bounds(check, arb(tau), arb(q0), arb(first), arb(point), arb(second))
        rank(check, arb(ratio), arb(phase), exponent, bits, arb(first), arb(second))
    sign_tests(check, 5 if args.quick else 10)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
