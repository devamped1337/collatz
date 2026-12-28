"""Check the height, slice, and rank constants of L15504.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/evidence/main.py
Allow several seconds. Use integer upper bounds at prime powers and
Arb balls at 160 bits elsewhere. The quick run stops the sieve at
16 million instead of 64 million. These checks do not rerun the
finite cycle exclusion or prove the assumed bound on primes.
No nontrivial positive integer cycle is known for an instance test.
"""

from itertools import product
from math import isqrt, lcm

from flint import arb, ctx

from tools import Checker, evidence_parser


def log(x):
    return arb(x).log() / arb(2).log()


def entropy(x):
    return -x * log(x) - (1 - x) * log(1 - x)


def slope(x):
    return log((1 - x) / x)


def jumps(limit):
    """Yield each prime power through limit with its underlying prime."""
    root = isqrt(limit)
    composite = bytearray(root + 1)
    primes = []
    powers = []
    for p in range(2, root + 1):
        if composite[p]:
            continue
        primes.append(p)
        for m in range(p * p, root + 1, p):
            composite[m] = 1
        power = p * p
        while power <= limit:
            powers.append((power, p))
            power *= p
    powers.sort(reverse=True)
    yield 2, 2

    # On each odd block, mark odd multiples starting no earlier than p^2.
    width = 1 << 19
    for left in range(3, limit + 1, width):
        right = min(left + width, limit + 1)
        size = (right - left + 1) // 2
        candidates = bytearray([1]) * size
        for p in primes[1:]:
            if p * p >= right:
                break
            start = max(p * p, (left + p - 1) // p * p)
            if start % 2 == 0:
                start += p
            index = (start - left) // 2
            if index < size:
                candidates[index::p] = bytes(1 + (size - 1 - index) // p)
        index = candidates.find(1)
        while index >= 0:
            p = left + 2 * index
            while powers and powers[-1][0] < p:
                yield powers.pop()
            yield p, p
            index = candidates.find(1, index + 1)
    yield from reversed(powers)


def sieve(check, limit):
    """Bound ln lcm(1,...,h) - 1.0001795 h on both required intervals."""
    exact = []
    current = 1
    for h in range(2, 1001):
        value = lcm(current, h)
        if value > current:
            exact.append((h, value // current))
        current = value
    check.check(
        'prime power jumps against exact least common multiples',
        list(jumps(1000)) == exact,
    )

    unit = 10**16
    rate = 10_001_795 * 10**9
    table = [0]
    for j in range(65536, 131072):
        num = unit * (6 * j * j - 3 * j + 2)
        den = 6 * j**3
        table.append(table[-1] + (num + den - 1) // den)

    threshold = 8_000_000
    previous = 1
    total = 0
    peak = (-rate, 1)
    large = (-rate * threshold, threshold)
    for h, p in jumps(limit):
        if not previous < h <= limit:
            raise ValueError('prime powers out of order or range')
        if previous < threshold < h:
            large = total - rate * threshold, threshold
        previous = h
        b = p.bit_length() - 1
        index = ((p * 65536 + (1 << b) - 1) >> b) - 65536
        total += b * table[-1] + table[index]
        excess = total - rate * h
        if excess > peak[0]:
            peak = excess, h
        if h >= threshold and excess > large[0]:
            large = excess, h

    check.check(
        f'upper excess through {limit}',
        peak == (6_366_670_565_496_275_148, 3_445_943) and peak[0] < 637 * unit,
        str(peak),
    )
    check.check(
        f'upper excess from {threshold} through {limit}',
        large == (596_829_568_545_514_646, 12_871_811) and large[0] < 60 * unit,
        str(large),
    )


def factors(s):
    v = 1225 - s
    p = s * (s - 25) * (s - 49)
    q = s * (s - 25) * (31 * s - 343)
    w = -872 * p - 17 * s * (s - 25) * v + 2 * v**2 + 2 * s * (s - 49) * v
    return p, q, w


def size_and_slope(s, u, w):
    """Return log base two of G and the derivative of its natural log."""
    v = 1225 - s
    p, q, r = factors(s)
    dp = 3 * s**2 - 148 * s + 1225
    dq = (2 * s - 25) * (31 * s - 343) + 31 * s * (s - 25)
    dr = -872 * dp - 17 * ((2 * s - 25) * v - s * (s - 25)) - 4 * v
    dr += 2 * ((2 * s - 49) * v - s * (s - 49))
    size = log(abs(p) / v**2) + u * log(abs(q / (2 * p))) + w * log(abs(r / (2 * p)))
    derivative = (1 - u - w) * dp / p + u * dq / q + w * dr / r + 2 / v
    return size, derivative


def cubics(check):
    scale = 70 * 840
    check.check(
        'scaled numerator and integral endpoints',
        2 * 1225 * 1200 * 1176 == scale**2
        and 1225 * 1200 == 25 * scale
        and 2 * 1225 * 1176 == 49 * scale
        and all(scale % a == 840**2 % a == 0 for a in (1225, 1200, 1176))
        and all(840 % a == 0 for a in (35, 40, 42, 30, 28)),
    )
    tests = list(
        map(
            arb,
            ('10.01175', '10.33448', '10.63128', '11.39965', '32.80224', '38.95962'),
        )
    )
    brackets = [('10.19', '10.20'), ('10.46', '10.47'), ('32.81', '32.82')]
    for i, (left, right) in zip((0, 1, 4), brackets, strict=True):
        lo, hi = arb(left), arb(right)
        check.check(
            f'root of W between {left} and {right}',
            tests[i] < lo < hi < tests[i + 1] and factors(lo)[2] * factors(hi)[2] < 0,
        )
    check.check(
        'remaining roots and curvature',
        0 < tests[0]
        and tests[2] < arb(343) / 31 < tests[3] < 25 < tests[4]
        and tests[-1] < 49
        and arb('.996') * 8 / 625 - arb(2) / 1176**2 > arb('.012')
        and arb('.00004') ** 2 / (arb('.024') * arb(2).log()) < arb('1e-7'),
    )
    us = [arb('.0030565'), arb('.003057')]
    ws = [arb('.0008285'), arb('.000829')]
    for corner, (u, w) in enumerate(product(us, ws), 1):
        values = [size_and_slope(s, u, w) for s in tests]
        check.check(
            f'six upper tangents and circle at corner {corner}',
            1 - u - w > arb('.996')
            and all(a < -arb('7.985285') and abs(b) < arb('.00004') for a, b in values)
            and size_and_slope(arb(3600), u, w)[0] < arb('13.003485'),
        )
    for x in ('38.164', '38.1645'):
        s = (arb(x) - 35) ** 2
        p, q, r = factors(s)
        check.check(
            f'lower integral at {x}',
            0 < s < arb('10.19')
            and all(
                size_and_slope(s, u, w)[0] > -arb('7.98529') for u, w in product(us, ws)
            )
            and abs(q / (2 * p)) > arb(1) / 4
            and abs(r / (2 * p)) > arb(1) / 8,
        )
    p, q, r = factors(arb(3600))
    check.check(
        'rounding up for arbitrary K',
        abs(q / (2 * p)) < 16
        and abs(r / (2 * p)) < 512
        and 1 - us[1] - ws[1] - arb(4) / 230 > arb('.97')
        and 2 + 5 * us[1] < arb('2.016')
        and 2 + 5 * ws[1] < arb('2.005')
        and 49 * 25 < 2 * 1176
        and arb(436) / 251 + arb(17 * 49 * 25) / (2 * 1176) + 1 + arb(49**2) / 1176 < 16
        and 5 * arb('7.98528') + 4 * arb('2.005') - arb('.979') * log(251) < 42,
    )


def height(check):
    h = arb(64_000_000)
    tail = sum(h ** (arb(1) / j - 1) for j in range(2, 10)) + log(h) * h ** (
        -arb(9) / 10
    )
    cost = arb('3.885909')
    check.check(
        'large prime powers and denominator conversion',
        h.log() > arb(10) / 9
        and tail < arb('.000137')
        and (1 + arb(1) / 36260) * (1 + tail) < arb('1.0001795')
        and 1 + 2 * arb('1.0001795') / arb(2).log() < cost
        and 637 / arb(2).log() < 920
        and 60 / arb(2).log() < 87,
    )
    gain = arb('4.099371')
    first, second = arb('13.003485') + cost, arb('13.003485') + arb('7.98529')
    check.check(
        'outer split, odd powers, and exponent ratios',
        arb(3).log() - 19 * arb(2).log() / 12 > arb(1) / 1500
        and 2 * arb(2).log() - arb(3).log() > arb(1) / 1500
        and gain * 4_000_000 < 2**24
        and gain * 230 < 962
        and first / gain < arb('4.12')
        and second / gain < arb('5.12')
        and 2 * first + log(arb(140) / 45) < 36
        and 2 * second + log(arb(6 * 2_450_000) / 45) < 61,
    )
    for d, e, c, loss, bits in [(920, 42, 26, 10, 5040), (87, 0, 0, 0, 512)]:
        check.check(
            f'loss below {bits} bits in both integer cases',
            36 + d + c + arb('4.12') * (d + e) < bits
            and 61 + c + loss + arb('5.12') * (d + e) < bits,
        )


def selection(check, y):
    t = y / (2 * (1 - y))
    n = arb(10_000_000)
    c = 2 - log(3)
    loss = log(3 * (1 - y))
    check.check(
        'pruning and positive degree surplus',
        2 * n * 2 ** (-arb('.001') * n) < arb(1) / 2
        and c < arb('.416')
        and loss < arb('.96')
        and loss + y * log(t) > 0
        and arb('.0003') * log(t) > -arb('.001'),
    )
    u, v = arb('.006'), arb('.01')
    check.check(
        'tilts and distance tails through P/n = 0.14',
        u.exp() < 2
        and t * v.exp() < 1
        and n * (u * (arb('.335') - arb(1) / 3) - u**2 / 8) > 54
        and n * (v * arb('.0003') - arb('.14') * v**2 / 8) > 12,
    )
    check.check(
        'shared endpoints and the first range of distances',
        c - arb('.335') > arb('.08')
        and 1 - entropy(arb(1) / 4) < arb('.189')
        and arb('.001') + arb('.189') * arb('.154') < arb('.031')
        and c + entropy(arb('.1')) + arb('.0003') * log(3) < arb('.885'),
    )


def projection(check, tau, scale):
    u = arb(1) / 160000
    lo, hi = tau - u, tau + 65 * u
    z = 1 - 2 * hi
    root = (hi * (1 - hi)).sqrt()
    q = arb('.109') + u
    bound = q * (1 - q) / z**2
    check.check(
        'block sizes and interior indices',
        arb('.016') / (1 - 2 * arb('.084')) * 10**7 - 1 > 160000
        and arb('.26') - arb('.109') > arb('.15')
        and arb('.00899') < lo < hi < arb('.00942')
        and hi < arb('.055') - u
        and z > arb('.981'),
    )
    check.check(
        'coefficient errors at a common index',
        (arb('.055') - u - hi) * (1 - q - hi) > arb('.04')
        and (lo * (1 - lo)).sqrt() > arb('.09')
        and arb('.04') * arb('.09') > u
        and bound < arb('.102')
        and root < arb('.097')
        and bound * root < arb('.010')
        and root / z + bound / (2 * (lo * (1 - lo)).sqrt()) < 1
        and 8 * u + arb('.2') / 65**2 < arb('.00010')
        and scale * (arb('.109') * arb('.891') - tau * (1 - tau)) + arb('.00012')
        < arb('.154')
        and arb('.00002') / arb('.154') > arb(2) ** -13
        and slope(tau) < 7
        and slope(arb('.055') - u) < 5,
    )


def costs(check, first, second):
    theta = log(3)
    c, gamma = 2 - theta, arb('1.5') - arb('.75') * theta
    tau = arb('.009')
    scale = 2 / (1 + 2 * (tau * (1 - tau)).sqrt())
    q0, y0, rho0 = arb('.332837'), arb('.352002'), arb('.107203')
    alpha, beta, cap = arb('.328066'), arb('.518303'), arb('.14')
    a2, b2 = first
    a3, b3 = second
    selection(check, y0)
    projection(check, tau, scale)

    def binary(q, rho):
        d = scale * (rho * (1 - rho) - tau * (1 - tau)) + arb('.00012')
        z = (q - d / 2) / (1 - d)
        f = c + entropy(q) - entropy(rho) + entropy(tau)
        g = 2 * c - q + 2 * entropy(q) + (gamma - 1) * d - (1 - d) * entropy(z)
        return f, g, d, z

    f, g, d, _ = binary(arb('.26'), arb('.084'))
    check.check(
        'positive cubic and both costs for the middle distances',
        arb('.1145') < d < arb('.1146')
        and 18 * arb('.26') + d - 8 < 0
        and all(
            (1 - q) ** 2 * (q - d / 2) > 2 * q**2 * (1 - q - d / 2)
            for q in (arb('.1'), arb('.26'))
        )
        and f + arb('.0003') * theta < arb('.901') < a2
        and g < arb('1.458')
        and log(9 * ((1 - y0) ** 2 + arb('1.5') * y0**2)) < arb('2.46')
        and arb('1.458') + cap * (arb('2.46') - b3) < a3,
    )
    check.check(
        'affine density range and first curvature bound',
        rho0 + alpha * (arb('.26') - q0) - beta * cap * y0 > arb('.055')
        and rho0 + alpha * (arb('.335') - q0) + beta * arb('.0003') < arb('.109')
        and (alpha**2 + cap * beta**2) / (arb('.055') * arb('.945')) < 3,
    )
    check.check(
        'second curvature bound',
        (arb('.26') - arb('.077')) / arb('.846') > arb('.216')
        and 1 / (arb('.846') * arb('.216') * arb('.784')) < 7
        and scale * arb('.89') < arb('1.5')
        and arb('.284') * arb('1.5') * beta * cap.sqrt() < arb('.084')
        and 2 / (arb('.335') * arb('.665')) > arb('8.9')
        and -arb('8.9') + 7 * (1 + arb('.084')) < -1
        and -4 + 7 * (arb('.084') ** 2 + arb('.084')) < -1,
    )
    f, g, d, z = binary(q0, rho0)
    gd = gamma - 1 - log(z * (1 - z)) / 2
    dr = scale * (1 - 2 * rho0)
    gradient = [
        slope(q0) - alpha * slope(rho0),
        theta - beta * slope(rho0),
        -1 + 2 * slope(q0) - slope(z) + gd * alpha * dr,
        theta - 1 - slope(y0) + gd * beta * dr,
    ]
    check.check(
        'joint tangent and four gradient components',
        all(abs(x) < arb('1e-5') for x in gradient)
        and f < a2 - arb('1e-8')
        and g < a3 - arb('1e-8')
        and theta * (1 + y0) < b2
        and 2 * theta - entropy(y0) + (theta - 1) * y0 < b3,
        f'binary costs {f}, {g}, gradients {gradient}',
    )


def rank(check, first, second):
    theta = log(3)
    low, high = theta - 1, theta - 1 + arb('1e-10')
    v, ratio = arb('.65302'), arb('3.14491')
    bound, cutoff = arb(2**24), arb(25_000_000)
    exponent = arb('5.12')
    rate = theta / exponent
    check.check(
        'logarithmic correction and length',
        2 * arb(10) ** (arb(20) / 19) * 2 ** (-bound / 19) / arb(2).log() < arb('1e-10')
        and 6 * ratio + 1 < 24
        and 3 + theta < 5
        and exponent * bound + 517 < 4 * theta * bound
        and 4 * bound < 2**bound
        and 23 + 517 / exponent < 124,
    )
    check.check(
        'rank normalization and visits',
        arb(2) ** -22 + 2 ** (-bound) + arb('1e-10') < arb('1e-6')
        and arb(2) ** -23 > arb('1e-10')
        and 2 ** (1 + v - arb('1e-6')) > ratio
        and 2 ** (1 - arb('1e-6')) / ratio > arb(1) / 2
        and arb('.5849625') < low < high < arb('.584963')
        and 0 < v - high < v - low < 2 * low - 1 - arb(2) ** -23
        and 2 * high - 1 + v - low < 1 - high,
    )
    singles = (2 * low - v) * cutoff - 3
    pairs = (v - low) * cutoff + 2
    check.check(
        'overlap with the word estimate',
        (bound - 24) / v > cutoff
        and singles > 10**7
        and pairs < arb('.131664') * singles
        and rate > arb('.30')
        and arb('.416') * high + arb('.544') * (v - low) < arb('.29')
        and arb('.01') * cutoff > 126 + 10 * log(cutoff + 1)
        and arb('.01') > 10 / ((cutoff + 1) * arb(2).log()),
    )
    for j, (a, b), fixed, cost, lower in [
        (2, first, 935, 4, arb('.000055')),
        (3, second, 28, 6, arb('.000025')),
    ]:
        gap = j * rate - a * (2 * high - v) - b * (v - low)
        check.check(
            f'contradiction at j = {j}',
            0 < b - a
            and b - a + 2 * abs(2 * a - b) < 5
            and gap > lower
            and lower * cutoff > j * 124 + 5 + fixed + cost * log(cutoff + 1)
            and lower > cost / ((cutoff + 1) * arb(2).log()),
            f'gap {gap}',
        )


def main():
    args = evidence_parser(__doc__).parse_args()
    ctx.prec = 160
    check = Checker()
    first = arb('.915505'), arb('2.142874')
    second = arb('1.475322'), arb('2.439991')
    cubics(check)
    height(check)
    costs(check, first, second)
    rank(check, first, second)
    sieve(check, 16_000_000 if args.quick else 64_000_000)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
