"""Certify both height comparisons and the four finite block sums.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15926_long_blocks_and_odd_cycle_spread/evidence/main.py
from the repository root with the shared tools. Use exact rational and integer
bounds. Full checks take seconds. Use --quick to omit the four-return strings.
The checks do not test the asymptotic or imported theorems.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product

from tools import Checker, evidence_parser

GRID = 10**24
ROWS = (
    (147596, 6280, 177900, 413449, 507736, 95622194),
    (129785, 4898, 156283, 436461, 503690, 96155760),
    (121188, 4289, 145791, 448233, 501705, 96414570),
    (96152, 2735, 115055, 485323, 495806, 97172144),
    (120307, 4229, 144714, 449466, 501501, 96441131),
    (115950, 5024, 159590, 909191, 857826, 94311450),
)


def small_log(x):
    """Return a lower bound within 10^-19 on [1,2]."""
    y = (x - 1) / (x + 1)
    return Q(sum((2 * GRID * y ** i) // i for i in range(1, 41, 2)), GRID)


LN2 = small_log(Q(2))
ERR = Q(1, 10**19)


def ln(x, upper=True):
    """Enclose a natural logarithm after reducing by powers of two."""
    x = Q(x)
    k = x.numerator.bit_length() - x.denominator.bit_length()
    if x < Q(2) ** k:
        k -= 1
    value = small_log(x / Q(2) ** k) + k * LN2
    return value + (1 + max(k, 0) if upper else min(k, 0)) * ERR


def bits(x, upper=True):
    value = ln(x, upper)
    return value / (LN2 if upper == (value >= 0) else LN2 + ERR)


def entropy(x, upper=True):
    return -x * bits(x, not upper) - (1 - x) * bits(1 - x, not upper)


def root(x, power, upper=True):
    """Bracket a positive root below four."""
    low, high = 0, 4 * GRID
    while high - low > 1:
        m = (low + high) // 2
        if Q(m, GRID) ** power <= x:
            low = m
        else:
            high = m
    return Q(high if upper else low, GRID)


def role_costs(checker):
    c = (5 - root(13, 2)) / 12
    high = (5 - root(13, 2, False)) / 12
    for i, row in enumerate(ROWS):
        r, s, t, b, cost = (Q(v, 10**6) for v in row[:5])
        a = 2 if i < 5 else 3
        if a == 2:
            u = root(Q(16, 27), 4)
            lower = root(Q(16, 27), 4, False)
            second = second_low = Q(3, 4)
            weights = [u * 3 / 2, u / 2]
            ceilings = [131607402, 43869134]
        else:
            u = root(1 / (81 * (c + Q(1, 2)) ** 3 * c), 4)
            lower = root(1 / (81 * (high + Q(1, 2)) ** 3 * high), 4, False)
            second = (1 + 2 * u + Q(1, 3) + 2 * root(2, 2) / 3) / 6
            second_low = (1 + 2 * lower + Q(1, 3) + 2 * root(2, 2, False) / 3) / 6
            weights = [3 * u * x for x in (high + Q(1, 2), high, Q(1, 2) - 2 * c)]
            weights.extend([root(2, 2), root(2, 2) / 2])
            ceilings = [151748992, 28616899, 65898297, 141421357, 70710679]
        top = (1 - t) ** 2 + 2 * t * (1 - t) * u + t**2 * second
        bottom = (1 - t) ** 2 + 2 * t * (1 - t) * lower + t**2 * second_low
        checker.check(
            f'role ceilings and normalizer {i}',
            all(x * 10**8 < y for x, y in zip(weights, ceilings, strict=True))
            and bottom * 10**8 >= row[-1] and 5 * (1 - t) ** 2 > 3 * top,
        )
        z = Q(21, 16) if a == 2 else Q(45, 32)
        w = Q(4 * (a - 1), a * (2 * a - 1))
        value = (
            -bits(Q(2 * a - 1, a**3), False) - 2 * r * bits(w, False)
            - s * bits(z - 1, False) - 2 * r * entropy(s / r, False) + entropy(s)
        )
        size = entropy(r, False) + r * bits(a * (a - 1), False)
        divergence = r * bits(r / t) + (1 - r) * bits((1 - r) / (1 - t))
        checker.check(
            f'costs {i}',
            value - size < 2 * b and value + bits(top) + 2 * divergence < 3 * cost,
        )


def weight(v, digit):
    """Upper weight in units of 10^-8, for one fixed positive role."""
    if not any(v):
        return 10**8
    if 2 in v:
        return (141421357 if -1 in v else 10**8) if v[digit] == 2 else 0
    if -2 in v:
        return 70710679 if v[digit] == 1 else 0
    if len(v) == 2:
        return 131607402 if v[digit] == 1 else 43869134
    return {1: 151748992, -1: 28616899, 0: 65898297}[v[digit]]


def rounded(values, scale):
    return {j: (x + scale - 1) // scale for j, x in values.items() if x}


def local(row, symbol):
    """Compute the sixteen-fold convolution with alternating reflections."""
    a = 3 if row == 5 else 2
    projection = (0, 2, 5) if a == 3 else (0, 1)
    t, norm = ROWS[row][2], ROWS[row][-1]
    mult = a * (a - 1)
    draws = {(0,) * a: (10**6 - t) * mult}
    for i, j in permutations(range(a), 2):
        draws[tuple(int(k == i) - int(k == j) for k in range(a))] = t
    law = Counter()
    for (x, p), (y, q) in product(draws.items(), repeat=2):
        v = tuple(x[k] - y[k] for k in range(a))
        index = sum(v[k] * projection[k] for k in range(a))
        law[index] += p * q * weight(v, symbol)
    result = {0: GRID}
    for sign in (1, -1) * 8:
        out = Counter()
        for i, p in result.items():
            for j, q in law.items():
                out[i + sign * j] += p * q
        result = rounded(out, (mult * 10**6) ** 2 * norm)
    return result


def blocks(checker, quick):
    laws = {(i, k): local(i, k) for i in range(6) for k in range(3 if i == 5 else 1)}
    laws[-1, 0] = {0: GRID}
    steps = {'A': (0, -1), 'B': (2, 1, -1), 'C': (4, 5, 3, -1)}

    def extend(state, letters, symbol):
        for letter in letters:
            for i in steps[letter]:
                div = 8 if i == 5 else 2 if i in (0, 1, 3) else 4
                law = laws[i, symbol if i == 5 else 0]
                out = Counter()
                for j, p in state.items():
                    base = 3 * j if i == 5 else j
                    for v, q in law.items():
                        if (base + v) % div == 0:
                            out[3 * (base + v) // div] += div * p * q
                state = rounded(out, GRID)
        return state

    targets = {
        (3, 0): 196440614095775137053446180,
        (3, 1): 1443371197355985449189989452,
        (4, 0): 856636359828496703631629632,
        (4, 1): 6285651669748190061919665072,
    }
    states = [{0: GRID}]
    for count in range(1, 4 if quick else 5):
        states = [extend(c, 'CABA', digit) for c in states for digit in range(3)]
        if count < 3:
            continue
        for extra in (0, 1):
            tail = 'BA' + 'ABABA' * extra
            high = max(sum(extend(c, tail, 0).values()) for c in states)
            print(count, tail, len(states), high)
            checker.check(
                f'block {count} {tail}',
                len(states) == 3**count and high == targets[count, extra]
                and bits(Q(high, GRID)) < Q(7618 + 2125 * (count - 3) + 2878 * extra, 1000),
            )


def spread(checker):
    for cutoff, width, slope in ((315108, 65585, 290423), (315160, 65610, 290505)):
        w = Q(width, 100000)
        checker.check(f'offset margin {width}', bits(Q(cutoff, 100000)) + Q(1, 10**6) < 1 + w)
        for theta in (bits(3, False), bits(3)):
            b = 2 - theta
            a, d, e = 2 * b - w, 2 - 3 * b - w, w + b - 1
            z = 5 - 12 * b
            freq = (a, d, d, e, e, e)
            fourier = (7618 * z + 2125 * (e - 3 * z) + 2878 * (a - d - e)) / 1000
            upper = [sum(freq[i] * ROWS[i][j] for i in range(6)) for j in (3, 4)]
            rate = max(upper[0], upper[1] - 10**6 * (Q('1.5849') - fourier) / 48)
            checker.check(
                f'phase and height bounds {width}',
                Q('.41503749') < b < Q('.41503751') and 3 * z < e < 4 * z
                and rate < slope and theta - Q('1.5849') / 16
                > Q(slope, 10**6) * (Q('5.11635') if width == 65585 else Q('5.11490')),
            )


def integral(checker):
    polys = (
        (0, 1, -49), (0, 1, -25), (0, 1, 0), (0, 29, -245),
        (201, -7938, 60025), (0, 113, -1225), (3601, -178850, 1500625),
    )
    weights = (498796126, 500000000, 496564271, 1087528, 660110, 2115509, 58173)
    total = Counter()
    for (a, b, c), q in zip(polys, weights, strict=True):
        values = [1225**2 * a + 1225 * b + c, 58800 * (2450 * a + b), 58800**2 * a]
        for p in (2, 3, 5, 7):
            j = 0
            while all(v % p ** (j + 1) == 0 for v in values):
                j += 1
            total[p] += j * q
    for index, endpoints in ((4, (1019, 2930)), (6, (1069, 3897))):
        a, b, c = polys[index]
        for j in endpoints:
            left, right = Q(j, 100), Q(j + 1, 100)
            checker.check(
                f'quadratic root {j}',
                (a * left**2 + b * left + c) * (a * right**2 + b * right + c) < 0,
            )
    checker.check(
        'valuation totals',
        [total[p] for p in (2, 3, 5, 7)] == [3514888617, 10**9, 2 * 10**9, 2 * 10**9],
    )
    degree = sum(q * (1 + bool(row[0])) for row, q in zip(polys, weights, strict=True))
    checker.check('weighted degree', degree == 15 * 10**8)

    def evaluate(t, upper):
        y = 1225 - t
        g, derivative = -ln(abs(y), not upper), 1 / y
        for (a, b, c), q in zip(polys, weights, strict=True):
            u = a * t**2 + b * t + c
            g += Q(q, 10**9) * ln(abs(u), upper)
            derivative += Q(q, 10**9) * (2 * a * t + b) / u
        return g, derivative

    c, d, e, b = map(Q, ('1.33625360', '2.75891313', '2.75891317', '4.5175649'))
    for i in (8382010, 9960630, 10402809, 10696489, 11340236, 29294446, 38875687, 39049464):
        left, right = Q(i, 10**6), Q(i + 1, 10**6)
        g, slope = evaluate(left, True)
        checker.check(
            f'maximum {i}',
            slope > 0 > evaluate(right, False)[1] and g + slope / 10**6 < -d,
        )
        if i in (9960630, 38875687):
            checker.check(f'lower sample {i}', evaluate(left, False)[0] > -e)
    checker.check('circle', evaluate(Q('3625.442'), True)[0] < b)
    checker.check(
        'clearing and exponents',
        1 + Q('.485111383') * (LN2 + ERR) < c
        and max(1 + (c + b) / (d - c), (e + b) / (d - c)) < Q('5.114701'),
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    integral(checker)
    role_costs(checker)
    spread(checker)
    blocks(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
