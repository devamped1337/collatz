"""Rational bounds for the angular inequality at a first peak.

Run at the repository root with
uv run --no-sync python wiki/theory/g2_divergence/L15340_rank_at_a_first_peak/evidence/main.py
The repository tools are required. Both modes certify every interval.
The quick option shortens only the extra determinant controls.
"""

from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import comb

from tools import Checker, evidence_parser

# w in twentieths, subintervals in z, then 1000 times p,u,v,kappa
ROWS = [
    (35, 8, 140, 80, 210, 0),
    (50, 8, 155, 84, 175, 0),
    (60, 16, 159, 88, 156, 0),
    (68, 32, 147, 103, 148, 153),
    (76, 8, 134, 120, 142, 178),
    (90, 4, 113, 146, 140, 200),
    (120, 2, 85, 179, 140, 225),
    (200, 1, 0, 147, 0, 260),
]


def series(x):
    """Enclose the natural logarithm on [1,2]."""
    if not 1 <= x <= 2:
        raise ValueError('unreduced logarithm')
    t = (x - 1) / (x + 1)
    total = 2 * sum(t**j / j for j in range(1, 26, 2))
    return total, total + 2 * t**27 / (27 * (1 - t * t))


L2, U2 = series(Q(2))
L3 = L2 + series(Q(3, 2))[0]
U3 = U2 + series(Q(3, 2))[1]


@cache
def log_upper(x):
    if x <= 0 or not isinstance(x, Q):
        raise ValueError('expected a positive rational logarithm argument')
    k = x.numerator.bit_length() - x.denominator.bit_length()
    t = x / Q(2) ** k
    if t < 1:
        k -= 1
        t *= 2
    return series(t)[1] + k * (U2 if k >= 0 else L2)


def angular(b, p, u, v):
    """Majorize each concave piece by one tangent."""
    c = 2 * b / 3
    linear = p

    def slope(x):
        return c / (1 + c * c + 2 * c * x) - linear - u / (2 - 2 * x) - v / (1 - 2 * x)

    def value(x):
        return (
            log_upper(2 / (1 + b))
            + log_upper(1 + c * c + 2 * c * x) / 2
            - linear * x
            + u * log_upper(2 - 2 * x) / 2
            + v * log_upper(abs(1 - 2 * x)) / 2
        )

    bounds = [Q(0)]
    for start, end in ((Q(-1), Q(1, 2)), (Q(1, 2), Q(1))):
        left, right = start, end
        # Bisection only chooses a point. Every interior tangent is valid.
        for _ in range(24):
            x = (left + right) / 2
            if slope(x) > 0:
                left = x
            else:
                right = x
        y = (left + right) / 2
        bounds.append(value(y) + max(slope(y) * (z - y) for z in (start, end)))
    return max(bounds)


LG, UG = series(Q(3, 2))
RECIPROCAL = Q(2, 3)
M_MIN = 250_000
EPSILON = log_upper(Q(500 * M_MIN)) / M_MIN
HEIGHT = Q(20, 9)
RISE = Q(11, 5)
MARGIN = Q(1, 1000)


def require(condition, detail):
    if not condition:
        raise ArithmeticError(str(detail))


def inner(beta, p, u, v, cap):
    R = Q(2, 3)
    c = beta * R**2
    parts = [(Q(0), Q(1))]
    count = 0
    while parts:
        x, h = parts.pop()
        f = 1 + c * c + 2 * c * x
        d = 1 + R * R - 2 * R * x
        f3 = (1 - R * R) ** 2 + R * R + 4 * R * R * x * x - 2 * R * (1 + R * R) * x
        m = (
            log_upper(2 / (1 + beta))
            + log_upper(f) / 2
            - p * R * x
            + u * log_upper(d) / 2
            + v * log_upper(f3) / 4
        )
        slope = c / f - p * R - u * R / d + v * (4 * R * x - 1 - R * R) * R / (2 * f3)
        quad = v * R * R / f3
        if m + h * abs(slope) + h * h * quad < cap:
            count += 1
        else:
            require(h > Q(1, 2**20), ('inner circle', x, m, cap))
            parts.extend([(x - h / 2, h / 2), (x + h / 2, h / 2)])
    return count


def volume(z, j):
    """Bound the displacement cost by a tangent to its fractional term."""
    b = UG - (RISE * L2 - 2 * UG) * z
    require(RISE * L2 > 3 * UG and U3 * (1 - z) > b, ('derivative signs', z, j))
    if not z:
        return j * b

    def slope(x):
        return j * z * (U3 * (1 - z) - b) / (1 - (2 - x) * z) ** 2

    y0, y1 = Q(1, 2), Q(1)
    for _ in range(16):
        y = (y0 + y1) / 2
        if U3 * z * (1 - 2 * y) + slope(y) > 0:
            y0 = y
        else:
            y1 = y
    y = (y0 + y1) / 2
    v = min(Q(1), Q(1, 2) + slope(y) / (2 * U3 * z))
    return (
        U3 * z * v * (1 - v)
        + j * (b - U3 * z * (1 - y)) / (1 - (2 - y) * z)
        + slope(y) * (v - y)
    )


def small_entry(check):
    check.check('height cutoff', 555556 * 9 // 20 >= M_MIN)
    check.check(
        'duration after restriction',
        RISE * L2 - log_upper(Q(8, 5)) / M_MIN > Q(15, 4) * UG,
    )
    check.check(
        'divisibility at the short end',
        UG + log_upper(Q(5, 2)) + 3 * EPSILON < Q(191, 100) * L2,
    )
    check.check('logarithmic loss', 8 * EPSILON < Q(597, 10**6) < MARGIN)
    ends = [Q(20, r[0]) for r in ROWS] + [Q(0)]
    check.check('reciprocal range', ends[0] == Q(4, 7))
    count = parts = 0
    for i, (_, n, *params) in enumerate(ROWS):
        p, u, v, k = (Q(t, 1000) for t in params)
        S = 1 - k
        W = S + u + v
        j = (u + v) / S
        start, end = ends[i + 1], ends[i]
        check.check(
            f'parameters of row {i + 1}',
            0 <= start < end
            and n > 0
            and min(params) >= 0
            and k < 1
            and j <= 1 - end
            and 2 * p < W
            and (not p or start >= Q(1, 10))
            and 4 + W / 2 + k + 2 * S <= 8,
        )
        for r in range(n):
            z = start + (end - start) * r / n
            high = z + (end - start) / n
            w = 1 / high
            beta = (w + 1) / (w + 3)
            require(
                w <= 10 and 2 * beta / (1 - beta) == w + 1, ('circle parameter', i, r)
            )
            cap = (
                HEIGHT * L2 * (1 - k * high)
                - U3
                - S * (volume(z, j) + U3 * (high - z) / 4)
                - (p * p / (2 * z * W) if p else 0)
                - MARGIN
            )
            top = angular(beta, p, u, v) - k * LG
            require(0 < cap and top < cap, ('outer circle', i, r, top, cap))
            if k:
                count += inner(beta, p, u, v, cap)
            parts += 1
        check.check(
            f'finished reciprocal row {i + 1}',
            parts == sum(row[1] for row in ROWS[: i + 1]),
        )
    check.check(
        'all reciprocal intervals and inner cells',
        (parts, count) == (79, 237),
        str((parts, count)),
    )
    print('Reciprocal intervals and inner cells', parts, count)


def square(c, R):
    # Squared modulus of sum c[j] z^j at |z|=R, x=-Re(z)/R.
    basis = ((1,), (0, 1), (-1, 0, 2), (0, -3, 0, 4))
    result = [Q(0)] * 4
    for i in range(len(c)):
        dot = sum(c[j] * c[j + i] * R ** (2 * j) for j in range(len(c) - i))
        for k, v in enumerate(basis[i]):
            result[k] += (2 if i else 1) * (-R) ** i * v * dot
    return result


def shift(c, x):
    return [
        sum(comb(j, k) * c[j] * x ** (j - k) for j in range(k, len(c)))
        for k in range(4)
    ]


def late_circle(R, w, b, d, theta, h1, h2, K):
    beta = (w + 1) / (w + 3) if R != RECIPROCAL else Q(1)
    c = RECIPROCAL * beta * R
    H = RECIPROCAL / R
    tests = ((b / 4, square((1, 3, 3), R)), (d / 6, square((1, 3, 3, 3), R)))
    cap = K + theta * series(R / RECIPROCAL)[0]
    part = [(Q(0), Q(1))]
    count = 0
    while part:
        x, delta = part.pop()
        f = 1 + c * c + 2 * c * x
        v = (
            log_upper(2 / (1 + beta))
            + log_upper(f) / 2
            - h1 * H * x
            + h2 * H**2 * (2 * x * x - 1)
        )
        slope = c / f - h1 * H + 4 * h2 * H**2 * x
        quad = 2 * h2 * H**2
        cubic = Q(0)
        for weight, poly in tests:
            z0, z1, z2, z3 = shift(poly, x)
            v += weight * log_upper(z0)
            slope += weight * z1 / z0
            quad += weight * z2 / z0
            cubic += weight * z3 / z0
        bound = v + delta * abs(slope) + delta**2 * max(0, quad + delta * abs(cubic))
        if bound < cap:
            count += 1
        else:
            require(delta > Q(1, 2**17), ('late circle', R, x, cap, bound))
            part.extend([(x - delta / 2, delta / 2), (x + delta / 2, delta / 2)])
    return count


def late_peak(check):
    w = Q(16)
    b, d, phi, h1, h2 = (Q(n, 1000) for n in (239, 244, 479, 28, 12))
    K = Q(1755, 10000)
    theta = b + d + phi
    check.check('late peak cutoff', 500000 // 2 >= M_MIN)
    check.check(
        'density ranges',
        min(b, d, phi, K) >= 0
        and phi <= 1
        and 0 < theta < w
        and 2 * (abs(h1) + 2 * abs(h2)) < theta
        and (1 + Q(17, 19)) / (1 - Q(17, 19)) == 18
        and (1 + RECIPROCAL) / (1 - RECIPROCAL) <= 18,
    )
    check.check(
        'removed factors',
        log_upper(Q(91, 54)) + abs(h1) + abs(h2) < L2
        and 13 > 4
        and 47 > 8
        and 4 * (Q(3, 2) ** 2 + 3 * Q(3, 2) + 3) == 3 * 13
        and 8 * (Q(3, 2) ** 3 + 3 * Q(3, 2) ** 2 + 3 * Q(3, 2) + 3) == 3 * 47,
    )
    counts = [
        late_circle(R, w, b, d, theta, h1, h2, K) for R in (Q(1), Q(17, 19), RECIPROCAL)
    ]
    check.check('three late circles', counts == [7, 8, 22], str(counts))
    margin = (
        2 * L2 * (1 - theta / w)
        - U3
        - K
        - (1 - phi) * U3 / (4 * w)
        - d * (UG - L3 / 3)
        - w * (h1 * h1 + 2 * h2 * h2) / (2 * theta)
    )
    check.check(
        'late peak error', 7 * EPSILON < Q(525, 10**6) < Q(1393, 10**6) < margin
    )
    check.check(
        'late peak divisibility',
        3 * U2 + ((w + 2) * UG + 3 * U2) / w + log_upper(Q(5, 2)) + 3 * EPSILON
        < w * L2,
    )
    check.check('loss at unshared columns', ((w + 2) * UG + 3 * U2) / w + EPSILON < L3)
    check.check('factor rounding', LG > U3 / 3 and UG < L3 / 2)
    print('Late circle cells', *counts)


def determinant(rows):
    if not rows:
        return 1
    return sum(
        (-1) ** j * u * determinant([row[:j] + row[j + 1 :] for row in rows[1:]])
        for j, u in enumerate(rows[0])
        if u
    )


def order3(x):
    if x == 0:
        raise ValueError('unexpected singular determinant')
    n = 0
    while x % 3 == 0:
        n += 1
        x //= 3
    return n


def controls(check, limit):
    tested = good = 0
    for n in range(3, limit + 1):
        for ratios in product((1, 3), repeat=n - 1):
            powers = [1]
            for a in ratios:
                powers.append(a * powers[-1])
            # The maximizer of (3/2)^i / U_i. Clear the same power of two.
            p = max(range(n), key=lambda i: (3**i // powers[i]) << (n - i))
            d = min(p + 1, n - p)
            det = determinant([powers[p - d + 1 + i : p + 1 + i] for i in range(d)])
            good += int(order3(det) == d * order3(powers[p]))
            tested += 1
    check.check(
        'valuation at the exposed index',
        good == tested == (1 << limit) - 4,
        str(tested),
    )
    # For a middle minimizing index the two products can cancel.
    coeffs = (9, 3, 1)
    check.check(
        'tied interior pivot can be singular',
        [order3(x) + i for i, x in enumerate(coeffs)] == [2, 2, 2]
        and determinant([[3, 1], [9, 3]]) == 0
        and determinant([[9, 3], [0, 9]]) == 81,
    )


def simultaneous(check):
    """Compare both minimizers with exact valuations, when both squares fit."""
    seen = set()
    for x0 in range(1, 160, 2):
        x = x0
        times = []
        evens = [0]
        sites = [x]
        for t in range(15):
            if x % 2:
                times.append(t)
                evens.append(evens[-1])
                x = (3 * x + 1) // 2
            else:
                evens.append(evens[-1] + 1)
                x //= 2
            sites.append(x)
        if len(times) < 3:
            continue
        last = times[-1] + 1
        delta = [t - i for i, t in enumerate(times)]
        odd = [17 * a - 8 * i for i, a in enumerate(delta)]
        p = odd.index(min(odd))
        shortcut = [25 * evens[i] - 8 * i for i in range(last + 1)]
        k = times[p] + 2
        require(shortcut.index(min(shortcut)) == k - 1, ('shared minimizers', x0))
        if 2 * p >= len(delta) or 2 * (k - 1) > last or k > 7:
            continue
        d = determinant(
            [[1 << delta[i + j] for i in range(p + 1)] for j in range(p + 1)]
        )
        f = determinant([[3 ** evens[i + j] for i in range(k)] for j in range(k)])
        require(
            d
            and (abs(d) & -abs(d)).bit_length() - 1 == (p + 1) * delta[p]
            and order3(f) == k * delta[p],
            ('shared valuations', x0),
        )
        odd_sites = determinant(
            [
                [sites[times[i + j]] << delta[i + j] for i in range(p + 1)]
                for j in range(p + 1)
            ]
        )
        full_sites = determinant(
            [[sites[i + j] * 3 ** evens[i + j] for i in range(k)] for j in range(k)]
        )
        require(
            odd_sites
            and (abs(odd_sites) & -abs(odd_sites)).bit_length() - 1
            == (p + 1) * delta[p],
            ('scaled odd square', x0),
        )
        require(order3(full_sites) == k * delta[p], ('scaled shortcut square', x0))
        seen.add((p, k))
    check.check(
        'simultaneous exposed leading squares', len(seen) >= 3, str(sorted(seen))
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    m = M_MIN
    loss = (
        2 * log_upper(Q(5))
        + 2 * log_upper(Q(36 * m))
        + Q(1, 2)
        + U3
        + log_upper(Q(18 * m + 1)) / 2
    )
    check.check(
        'rounding loss at the smallest order', loss < -4 * log_upper(Q(1, 500 * m))
    )
    simultaneous(check)
    small_entry(check)
    late_peak(check)
    controls(check, 7 if args.quick else 9)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
