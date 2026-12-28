"""Check the finite word estimate and rank argument for all odd periods.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L15485_all_period_odd_spread_above_three/evidence/main.py
Both modes take about a second or less. Quick mode shortens the sampled
rational rotations. The checks do not repeat the finite cycle exclusion
or the logarithmic form certificate used as inputs.
"""

from fractions import Fraction
from itertools import product
from math import gcd

from flint import arb, ctx

from tools import Checker, evidence_parser


def log(x):
    return arb(x).log() / arb(2).log()


def entropy(x):
    return -x * log(x) - (1 - x) * log(1 - x)


def inequalities(check):
    """Enclose both slopes and the coefficient loss over the whole range."""
    theta = log(3)
    v = arb('.63790')
    B = 1 << 24
    beta = arb(1) / 65536
    ratio = arb('3.11212')
    check.check(
        'mean denominator one and height ceiling',
        4 ** (1 - beta) > ratio
        and 3**beta < 2
        and log(1 + 6 * ratio * (2**53) / 3) + theta < 59
        and (arb(98) / 19 + beta) * B + 59 < 4 * B * theta
        and 4 * beta + 59 < 60,
    )
    check.check(
        'preliminary count',
        4 * ratio * B * 2 ** (-(1 - beta) * B) / (3 * arb(2).log()) < arb(1) / 8
        and (1 - beta) * B * arb(2).log() > 1
        and ratio < 2 ** (arb(7) / 4)
        and 6 * ratio + 1 < 32
        and (theta - beta - arb(3) / 2) * B > 5 * theta + 5,
    )
    change = arb(2) ** (-B // 2) / (3 * arb(2).log())
    check.check(
        'height and rank errors',
        change < arb('1e-10')
        and arb(2) ** (-B) < arb('1e-10')
        and 2 * arb('1e-10') < arb('1e-7')
        and arb(2) ** (1 + v - arb('.0000011')) > arb('3.11212')
        and 2 * arb(2) ** (-arb('.0000011')) / arb('3.11212') > arb(1) / 2
        and 10**7 < 2**24,
    )
    lower = arb('.5849625')
    upper = arb('.584963')
    check.check(
        'rank partition',
        lower < theta - 1 < upper - arb('1e-10')
        and v > upper
        and 2 * lower - 1 - (v - lower) > arb('1e-7')
        and upper - 1 + v < 1 - upper,
    )
    size = 13_000_000
    cap = arb('.63790001')
    check.check(
        'word length',
        v + arb('1e-10') < cap < arb('.638')
        and 2 * lower - cap > arb('.53')
        and arb('.53') * (B - 24) / arb('.638') - 2 > size
        and (arb(98) / 19 * B + 60) / (theta - beta) + 1 < 4 * B,
    )
    rho = arb('.166')
    tau = arb('.018039')
    delta = arb('.19078')
    D = arb(1) / size
    x, y = tau - 130 * D, tau + 2 * D
    a_min = (rho - D - y) * (1 - rho - y) * (1 - y)
    a_min /= (1 - 2 * x + D) * (1 - 2 * x)
    a_max = (rho - x) * (1 - rho + D - x) * (1 - x + D)
    a_max /= (1 - 2 * y) ** 2
    c_min = a_min * x / (1 - x + 2 * D)
    c_max = a_max * y / (1 - y) * (1 + 2 * D / (1 - 2 * y))
    distance = 2 * (a_max + c_max)
    distance -= 4 * (a_min * c_min).sqrt() * (arb.pi() / 129).cos()
    check.check(
        'coefficient and entropy losses',
        0 < x < y < rho - D < rho < arb(1) / 2
        and log((1 - rho + D) / (rho - D)) < 3
        and distance < arb('.190767') < (1 - arb(2) ** -16) * delta
        and 6 * 32 + 57 < 32**2 // 2,
        f'distance bound {distance}',
    )
    e = 3 - theta
    gamma = 2 * e - log(arb(27) / 5)
    Z = entropy(rho) - entropy(tau) + (arb(3) / 2 - theta) * delta
    target = arb('.999994')
    for s, p, sign, divisor in [(-Z, lower, -1, 2), (theta * delta / 4, upper, 1, 3)]:
        first = e - gamma - s
        second = gamma + 2 * s
        C = first * cap + second * p
        slope = 98 * C / (19 * divisor * (theta - beta))
        check.check(
            f'slope with divisor {divisor}',
            first > 0
            and 0 < sign * second < 1
            and 0 < slope < target
            and (60 * C / (theta - beta) + 2) / divisor < 24,
            f'slope {slope}',
        )
    check.check(
        'contradiction at the cutoff and positive derivative',
        (1 - target) * B > 66 + log(4 * B) / 2
        and 1 - target > 1 / (2 * B * arb(2).log()),
    )


def costs(check):
    """Enumerate all integer paths from zero through the inactive step."""
    for steps in [(1, 2), (2, 1, 2), (2, 1, 2, 1, 2)]:
        solutions = set()
        for row in product(range(-3, 4), repeat=len(steps) - 1):
            u = 0
            for v, f in zip((*row, 0), steps, strict=True):
                u, rem = divmod(3 * u + v, 1 << f)
                if rem:
                    break
            else:
                solutions.add((row, u))
        expected = {((0,) * (len(steps) - 1), 0)}
        if len(steps) == 5:
            for sign in (1, -1):
                expected.add(((0, 2 * sign, sign, -3 * sign), 0))
                expected.add(((0, 2 * sign, -3 * sign, 0), 0))
        check.check(f'group {steps}', solutions == expected, str(solutions))


def rotation(num, den):
    """Check all starts and all lengths through a lap, using integer phases."""
    for start in range(den):
        phase = start
        active = pairs = 0
        for t in range(1, den + 1):
            active += 10000 * phase < 6379 * den
            if not -den < (active - pairs) * den - t * num < 2 * den:
                return False
            if 10000 * (phase + num) < 6379 * den:
                pairs += 1
            phase = (phase + num) % den
        if 10000 * start < 6379 * den:
            continue
        phase = (start + num) % den
        steps = []
        while True:
            steps.append(1 + (phase + num) // den)
            if 10000 * phase >= 6379 * den:
                break
            phase = (phase + num) % den
        if steps not in ([1, 2], [2, 1, 2], [2, 1, 2, 1, 2]):
            return False
    return True


def repeated_ranks(check):
    """Exercise the lifted ranks on one exact rational cycle with two indices each."""
    q = 6487
    x = 148813
    sites = []
    counts = [0]
    for _ in range(10):
        sites.append(x)
        z = 3 * x + q
        e = (z & -z).bit_length() - 1
        counts.append(counts[-1] + e)
        x = z >> e
    K = len(sites)
    A = counts[-1]
    a, u = A // gcd(A, K), K // gcd(A, K)
    check.check(
        'least lap and repeated ranks',
        x == sites[0]
        and len(set(sites)) == K
        and all(y % 2 and gcd(q, y) == 1 for y in sites)
        and (a, u) == (8, 5),
    )

    def normalized(i, j):
        i %= K
        H = Fraction(2) ** (1 + counts[i] - (i * a - j) // u)
        return H, H * sites[i]

    ranks = [{i for i in range(K) if i * a % u == j} for j in range(u)]
    for b in range(u):
        h = b * pow(a, -1, u) % u
        check.check(
            f'offset {b} bijection',
            all(
                {(i + h) % K for i in indices} == ranks[(j + b) % u]
                for j, indices in enumerate(ranks)
            ),
        )
    for i in range(K):
        j = i * a % u - u
        H, Y = normalized(i, j)
        check.check(
            f'normalized recurrence at {i}',
            normalized(i, j + u) == (2 * H, 2 * Y)
            and normalized(i + 1, j + a)[1] == 3 * Y + q * H,
        )


def main():
    args = evidence_parser(__doc__).parse_args()
    ctx.prec = 160
    check = Checker()
    inequalities(check)
    costs(check)
    repeated_ranks(check)
    # Approximate the rotation step on grids small enough for full enumeration.
    samples = [(7, 12), (24, 41), (31, 53), (55, 94), (179, 306)]
    for num, den in samples[:2] if args.quick else samples:
        check.check(f'phase grid {num}/{den}', rotation(num, den))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
