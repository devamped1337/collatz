"""Check polynomial energy estimates on distinct shortcut sites.

uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15808_equal_sums_on_many_polynomial_orbit_segments/evidence/main.py
Use the repository root and the shared tools. No data files are needed.
Both modes use exact arithmetic. Full mode checks more polynomial
coefficients, orbit segments and slope ranges. Both take seconds.
These examples and margins do not prove the asymptotic estimates.
"""

from tools import Checker, evidence_parser

from collections import Counter
from fractions import Fraction as F
from math import comb, lcm


def require(condition, context):
    if not condition:
        raise ArithmeticError(context)


def arithmetic(quick):
    def factorial_weight(j):
        return j - j // 2 - j // 3 - j // 5 + j // 30

    require(
        all(factorial_weight(j) >= (1 <= j <= 5) for j in range(30)),
        'factorial coefficients',
    )
    require(2**30 * 3**20 * 5**12 < 30**2 * 70000**5, 'lcm denominator')
    require(3**6309 < 2**10000, 'occupation logarithm')
    require(10000**10000 < 2**9500 * 6309**6309 * 3691**3691, 'entropy')
    require(2**3 < 3**2 and 3**3 < 2**5, 'logarithm endpoints')
    constant = (4**6 * 5**7 * 6**4) // 2**7
    require(
        constant == 3240000000 and constant * 2**7 == 4**6 * 5**7 * 6**4,
        'Laurent coefficient bound',
    )
    require(
        constant * 70000 < 8**16 and constant * 600000 < 8**17, 'irrationality exponent'
    )

    def numerator(x):
        return (
            6 * x * (x - 3) * (x - 4)
            + 7 * x * (x - 2) * (x - 4)
            + 4 * x * (x - 2) * (x - 3)
            - 7 * (x - 2) * (x - 3) * (x - 4)
        )

    for a in (2365, 3670):
        b = a + 1
        x, y = F(a, 1000), F(b, 1000)
        sign = 1 if x < 3 else -1
        require(sign * numerator(x) > 0 > sign * numerator(y), 'peak locations')
        require(
            560000
            * (b - 2000) ** 6
            * max(abs(a - 3000), abs(b - 3000)) ** 7
            * (4000 - a) ** 4
            < 1000**10 * a**7,
            'upper peak',
        )
        if a == 2365:
            require(
                600000 * (a - 2000) ** 6 * (3000 - b) ** 7 * (4000 - b) ** 4
                > 1000**10 * b**7,
                'lower peak',
            )

    for n in (1, 3) if quick else (1, 3, 5, 7):
        coeff = [1]
        for root, count in [(2, 6 * n), (3, 7 * n), (4, 4 * n)]:
            arr = [comb(count, i) * (-root) ** (count - i) for i in range(count + 1)]
            out = [0] * (len(coeff) + count)
            for i, v in enumerate(coeff):
                for j, w in enumerate(arr):
                    out[i + j] += v * w
            coeff = out
        require(0 < abs(coeff[7 * n]) <= constant**n, 'actual Laurent coefficient')
        for j in range(1, 7 * n + 1):
            require(coeff[7 * n - j] % 12**j == 0, 'Laurent divisibility')
        denominator = lcm(*range(1, 10 * n + 1))
        for a in (2, 3):
            endpoint = sum(
                F(value, p - 7 * n) * (F(a + 1) ** (p - 7 * n) - F(a) ** (p - 7 * n))
                for p, value in enumerate(coeff)
                if p != 7 * n
            )
            require(denominator % endpoint.denominator == 0, 'endpoint integral')
    return True


def logarithm(x):
    """Enclose log x with a geometric upper bound for the remainder."""
    z = (x - 1) / (x + 1)
    t = z
    value = 0
    for i in range(120):
        value += 2 * t / (2 * i + 1)
        t *= z * z
    return value, value + 2 * t / 241 / (1 - z * z)


def exponents(checker):
    b = F(1, 10000)
    s = F(19, 20)
    a = 1 + 400 * b
    low = 1 - s * a - 3 * b
    u = low / F('16.1')
    t = F('0.000101')
    cap = F(1, 2)
    checker.check(
        'First deletion, spacing and precision margins',
        a == F('1.04')
        and low == F('0.0117')
        and u > 4 * b
        and cap + F('0.49') < 1 - 2 * b
        and cap + s * (F('0.51') + b) < 1 - 2 * b
        and 1 - 3 * b + s * b < 1 - 2 * b,
    )
    # Compare the constant and linear coefficients after clearing denominators.
    checker.check(
        'Uniform degree margin and first sign-change threshold',
        F('16.1') < F('0.0497') * 330
        and 2 * F('16.1') + 380 < F('0.0497') * 330 * 26
        and 330 * (4 + 26) <= 10000 < 330 * (5 + 26),
    )
    checker.check(
        'Increment, jump and range of the iteration potential',
        s * (1 - t / u) > F(4, 5)
        and F('16.1') + s < 18
        and logarithm(F(18))[0] > F(13, 5)
        and F(18) - F(1, 18) < 7 * F(13, 5)
        and logarithm(cap / low)[1] < 4
        and logarithm(F(7))[1] < 2
        and F('16.1') - 7 * logarithm(F('16.1'))[0] < 1,
    )
    checker.check(
        'First iteration count and closing margin',
        45 * F(4, 5) == 36
        and 17 * (cap / F('16.1') - t) > (1 - 3 * b - cap) / s
        and 44 + 1 + 17 == 62
        and 6 * 62 + 2 < 400,
    )
    tau = F(1, 40)
    checker.check(
        'Second deletion and root separation margins',
        F('0.004') > F(1, 3000)
        and F('0.996') * tau + s * (F('1.02') + b) == F('0.993995') < 1 - tau / 3000
        and F('0.996') / F('16.1') > F(4, 65) > F(1, 1500)
        and tau / 6000 == F(1, 240000)
        and 4 * tau / 65 == F(1, 650),
    )
    checker.check(
        'Second iteration count and closing margin',
        F(1, 6000) < F('0.00017')
        and F('0.996') / F('16.1') - F('0.00017') > F('0.061')
        and 17 * F('0.061') > F('1.02')
        and F(17 * 6, 6000) + tau / 3000 < F('0.02'),
    )


def spacing(quick):
    """Check the rotation spacing by comparing powers of two and three."""
    count = 0
    for p, q in [(8, 5), (19, 12), (65, 41), (84, 53), (485, 306)]:
        if quick and q > 53:
            continue
        require(
            F(1, 2) * 2 ** (p * q) <= 3 ** (q * q) <= 2 ** (p * q + 1), 'approximation'
        )
        for j in range(1, q // 2 + 1):
            k = (3**j).bit_length() - 1
            # Both 2*q times the distances to the adjacent integers are >= 1.
            require((3**j) ** (2 * q) >= 2 ** (2 * q * k + 1), 'lower neighbor')
            require((3**j) ** (2 * q) <= 2 ** (2 * q * (k + 1) - 1), 'upper neighbor')
            count += 1
    return count


def orbit(x, n):
    sites = []
    while x not in sites and len(sites) < n:
        sites.append(x)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return sites


def energy(values):
    return sum(c * c for c in Counter(x - y for x in values for y in values).values())


def mixed(quick):
    count = 0
    seeds = (1, 3, 7, 27, 54, 703, 2**30, 2**41 - 1)
    for seed in seeds[: 4 if quick else 8]:
        x = orbit(seed, 22)
        y = orbit(2 * seed + 17, 21)
        a = [z * z - (x[0] + x[-1]) * z for z in x]
        b = [z**3 - y[0] * z**2 + 17 for z in y]
        c = [3 * z - 2 for z in x]
        d = [(z - y[-1]) ** 4 for z in y]
        first = Counter(u + v for u in a for v in b)
        second = Counter(u + v for u in c for v in d)
        require(
            sum(t * t for t in first.values()) ** 2 <= energy(a) * energy(b),
            'sum counts',
        )
        for delta in (0, -13, next(iter(first)) - next(iter(second))):
            n = sum(w * second[t - delta] for t, w in first.items())
            require(
                n**4 <= energy(a) * energy(b) * energy(c) * energy(d), 'mixed count'
            )
            count += 1
    for degree in range(1, 14):
        for u in (F(1), F(9, 8), F(3, 2), F(31, 16)):
            rprime = sum((1 - u) ** (j - 1) for j in range(1, degree + 1))
            require(u * rprime == 1 - (1 - u) ** degree, 'log Taylor derivative')
            for slope in (F(1001, 1000), F(10, 11)):
                deriv = (
                    slope
                    * sum((1 - slope * u) ** (j - 1) for j in range(1, degree + 1))
                    - rprime
                )
                jdiff = (1 - u) ** degree - (1 - slope * u) ** degree
                require(deriv == jdiff / u, 'dilation derivative identity')
    return count


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    checker.check(
        'Occupancy, peak brackets and Laurent denominators', arithmetic(args.quick)
    )
    exponents(checker)
    n = spacing(args.quick)
    checker.check(f'Rotation spacing on {n} positive offsets', n > 0)
    m = mixed(args.quick)
    checker.check(
        f'Mixed counts on {m} targets and the dilation derivative through degree 13',
        m == (12 if args.quick else 24),
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
