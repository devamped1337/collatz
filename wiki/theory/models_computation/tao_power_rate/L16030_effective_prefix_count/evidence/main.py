"""Certify the Padé cells and the seven entropy bounds for L16030.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16030_effective_prefix_count/evidence/main.py
Both modes use exact Python integers, python-flint, and the shared harness.
Allow several seconds. No enumeration reaches the block thresholds.
The check assumes the stated prime bounds or the radical hypothesis.
"""

from __future__ import annotations

from fractions import Fraction
from functools import cache
from itertools import product
from math import comb, lcm

from flint import arb, ctx, fmpz_poly

from tools import Checker, evidence_parser

# Each coordinate is in units 1/GRID. The scaled degrees are exact multiples
# of all the denominators at the band endpoints.
GRID = 1024
MULTIPLE = lcm(*range(1, 51))
UNIT = GRID**2 * 100_000 * 3_000_000 * MULTIPLE
BANDS = [
    (i, j, s, b)
    for i in range(11)
    for j in range(i, i + 4)
    for s in (i + j + 1,)
    for b in range(s + 1, 2 * s + 2)
]
HEIGHT = 47_000_000_000
Point = tuple[int, int]


def exact(a: int, b: int) -> int:
    """Reject any loss of precision in the scaled integer calculations."""
    q, r = divmod(a, b)
    if r:
        raise ArithmeticError('inexact scaled division')
    return q


@cache
def vertex(position: Point, b: int, f: int) -> tuple[int, list[int]]:
    """Compute the three size bounds and all signed gains in units 1/(10^5 UNIT)."""
    y, r = position
    k = exact(37 * UNIT, 8)
    y, r, b = (exact(i * UNIT, GRID) for i in (y, r, b))
    kappa = k - UNIT + y + r
    low = exact(315 * (k - UNIT + y), 1000)
    high = exact(
        316 * (min(kappa + 132 * UNIT // 100, k + 107 * UNIT // 100) - b), 1000
    )
    ell = low + exact(f * (high - low), GRID)
    t = exact(kappa - UNIT // 10_000, 3)
    u = exact(376385 * t + 70777 * ell + 111659 * (y - b), 10**6)
    n = t - u
    if low >= high or 4 * min(ell - u, u, n) <= UNIT:
        raise ValueError('invalid degree range')
    if any(x % MULTIPLE for x in (u, n, ell)):
        raise ArithmeticError('band endpoints off grid')

    size = max(
        100000 * b + 432193 * u + 53606 * (ell + n) - 7038 * (ell - u),
        100000 * y + 400000 * n + 8747 * (ell + n),
        100000 * y + 400000 * n - 9310 * (ell + n) + 119265 * (ell - u),
    )
    gains = []
    for i, j, s, v in BANDS:
        left = max(
            u // (i + 1),
            n // (j + 1),
            t // (s + 1),
            (ell + n) // (v + 1),
            (ell - u) // (v - s),
        )
        right = min(t // s, (ell + n) // v, u // i if i else t, n // j if j else t)
        gains.append(144256 * right - 144270 * left)
    return 300000 * t - size, gains


def midpoint(a: Point, b: Point) -> Point:
    """Bisect a side of the triangle in the first two coordinates."""
    return exact(a[0] + b[0], 2), exact(a[1] + b[1], 2)


def halves(bounds: Point) -> tuple[Point, Point]:
    """Bisect an interval in the last two coordinates."""
    a, b = bounds
    mid = exact(a + b, 2)
    return (a, mid), (mid, b)


def check_cells(check: Checker) -> None:
    """Cover both sides of the kink with a common set of bands on each cell."""
    z = 3 * GRID // 4
    a, b, c, d, e = (0, 0), (z, 0), (0, z), (GRID, 0), (0, GRID)
    bounds = (0, GRID)
    layer = list(product(((a, b, c), (b, c, e), (b, d, e)), [bounds], [bounds]))
    sizes = []
    margin = 100000 * UNIT
    bands = 0
    while layer:
        accepted = 0
        children = []
        for tri, bs, fs in layer:
            sums = [x + r for x, r in tri]
            if min(sums) < z < max(sums):
                raise ArithmeticError('cell crosses the kink')
            values = [vertex(*v) for v in product(tri, bs, fs)]
            columns = zip(*(gains for _, gains in values), strict=True)
            keep = [i for i, column in enumerate(columns) if sum(column) > 0]
            gap = min(base + sum(gains[i] for i in keep) for base, gains in values)
            if gap > UNIT:
                margin = min(margin, gap)
                bands = max(bands, len(keep))
                accepted += 1
            else:
                if len(sizes) >= 8:
                    raise ArithmeticError('uncovered cell at depth limit')
                a, b, c = tri
                ab, bc, ca = midpoint(a, b), midpoint(b, c), midpoint(c, a)
                parts = ((a, ab, ca), (b, bc, ab), (c, ca, bc), (ab, bc, ca))
                children.extend(product(parts, halves(bs), halves(fs)))
        layer = children
        sizes.append(accepted)

    leaves = sum(sizes)
    vertices = vertex.cache_info().currsize
    vertex.cache_clear()
    print('Leaves by depth, vertices, bands', sizes, vertices, bands)
    print('Minimum vertex margin', Fraction(margin, 100000 * UNIT))
    check.check(
        'three covered roots', sum(Fraction(n, 16**i) for i, n in enumerate(sizes)) == 3
    )
    check.check('grid size', (len(BANDS), leaves, vertices) == (594, 918, 1971))
    check.check('uniform positive gain', 10 * margin > 89 * UNIT and bands <= 26)


def log2(x: arb | int) -> arb:
    """Return a binary logarithm with outward rounding."""
    return arb(x).log_base(2)


def check_rounding(check: Checker) -> None:
    """Test the logarithmic majorants, the prime input conversion, and scale."""
    x = (20, arb(29) / 20, arb(20) / 21, arb(17) / 16, arb(15) / 16, arb(16) / 7)
    bounds = (432193, 53606, -7038, 8747, -9310, 119265)
    check.check(
        'size constants',
        all(100000 * log2(v) < b for v, b in zip(x, bounds, strict=True)),
    )
    ln2 = arb.const_log2()
    check.check('lower prime bound', 144256 * ln2 < 100000 * (1 - arb(91639) / 10**9))
    check.check('upper prime bound', 144270 * ln2 > 100000 * (1 + arb(193378) / 10**13))
    t = 8 * HEIGHT // 37
    check.check('band starts', t > 10**10 and 48 * t > 1000 * arb(20).exp())
    check.check('theta bracket', 15849 < 10000 * log2(3) < 15850)
    p = 1 / log2(3)
    check.check(
        'single block limit',
        1 + p * log2(p) + (1 - p) * log2(1 - p) < arb(50045) / 10**6,
    )


def check_polynomials(check: Checker, limit: int) -> None:
    """Test the Padé identity, determinant, and common prime divisors on small pairs."""
    x = fmpz_poly([0, 1])
    pairs = hits = 0
    for ell in range(2, limit + 1):
        for u in range(1, ell):
            p0, q0 = fmpz_poly(), fmpz_poly()
            for n in range(1, limit + 1):
                p = fmpz_poly(
                    [
                        (-1) ** i * comb(ell + n, i) * comb(u + n - i, n)
                        for i in range(u + 1)
                    ]
                )
                q = fmpz_poly(
                    [
                        comb(ell - u + i - 1, i) * comb(u + n - i, u)
                        for i in range(n + 1)
                    ]
                )
                check.check(
                    'Padé order', not ((1 - x) ** ell * q - p) % x ** (u + n + 1)
                )
                if n > 1:
                    check.check(
                        'consecutive orders',
                        p0 * q - p * q0 == p0[u] * q[n] * x ** (u + n) and q[n] != 0,
                    )
                p0, q0 = p, q
                pairs += 1
                for r in (3, 5, 7, 11, 13):
                    s, b = (u + n) // r, (ell + n) // r
                    if s == u // r + n // r + 1 and ell - u <= (b - s) * r:
                        hits += 1
                        check.check(
                            'band division', all(int(a) % r == 0 for a in (*p, *q))
                        )
    print('Padé pairs and prime tests', pairs, hits)
    check.check('Padé grid', pairs == limit * comb(limit, 2) and hits > 0)


def energy() -> list[int]:
    """Pack parity weights into integers and convolve cyclically by exact arithmetic."""
    n = 2**12
    base = 2**37
    weights = []
    for x in range(n):
        count = 0
        for _ in range(12):
            count += x % 2
            x = (3 * x + 1 if x % 2 else x) // 2
        weights.append(base**count)
    convolution = fmpz_poly(weights) ** 2
    value = sum(int(convolution[j] + convolution[j + n]) ** 2 for j in range(n))
    coefficients = []
    while value:
        value, digit = divmod(value, base)
        coefficients.append(digit)
    return coefficients


# The columns are r, saving in units of 10^-8, mu, z_I, z_P, then the
# ten slack multipliers in the order of the proof, all prices in 10^-9.
# fmt: off
ROWS = (
    (1000, 5121140, 456066381, 1845421000, 1721747000,
     0, 296044135, 132070263, 0, 135219855, 135626501, 379276, 134307205, 0, 0),
    (2000, 5146938, 454328370, 1848295000, 1724120000,
     0, 296372566, 132828518, 0, 135578893, 136055969, 448880, 134656274, 0, 0),
    (4000, 5159863, 453461273, 1849732000, 1725308000,
     0, 296536746, 133208049, 0, 135757787, 136270206, 483806, 134830162, 0, 0),
    (10000, 5167627, 452941972, 1850595000, 1726022000,
     0, 296635420, 133435756, 0, 135864837, 136398502, 504800, 134934205, 0, 0),
    (10**7, 5172800, 452595474, 1851171000, 1726497000,
     91760863, 296700959, 133587807, 105688299, 241624555, 201410605,
     518814, 135003612, 0, 0),
    (158, 5367126, 128095536, 1912542000, 1517264000,
     0, 0, 194856599, 0, 217729728, 217258163, 0, 231901550, 179580338, 83608896),
    (10**7, 5799320, 124676489, 1948439000, 1554508000,
     57718640, 0, 198633996, 35778824, 252731956, 221803168, 0, 234080560,
     193659235, 120625358),
)
# fmt: on


def check_bound(
    check: Checker, row: tuple[int, ...], coefficients: list[int], *, local: bool
) -> None:
    """Bound every atom by the transform of entropy and add finite losses."""
    r, target, *witness = row
    mu, z1, z2, *y = [arb(v) / 10**9 for v in witness]
    a, g = arb(1) / r, arb(target) / 10**8
    theta = log2(3)
    k = arb(2) if local else arb(37) / 8
    delta = 2 * (1 + theta) / 10**6 if local else arb(0)
    check.check(
        'positive weights', 0 < mu < 1 and z1 > 0 and z2 > 0 and min(witness[3:]) >= 0
    )
    check.check('valid constraints', len(y) == 10 and (local or y[-2:] == [0, 0]))

    def rate(z: arb) -> arb:
        value = arb(0)
        for v in reversed(coefficients):
            value = z * value + v
        return log2(value) / 48

    values = []
    # Pad, I, gap, P only, both, D only, neither, F.
    for j in range(8):
        early = j == 1
        p = j in (3, 4)
        d = j in (4, 5)
        tilt = (j == 0) * y[0] + (j < 7) * y[1] + y[2] + (j <= 3) * y[8]
        alpha = (
            (a - 1) * tilt - (j == 0) * y[5] + (p - d) * (y[6] + y[7]) - (j == 5) * y[9]
        )
        beta = theta * (tilt + (j <= 1) * (y[4] - y[3]) + d * y[7])
        c = arb(1)
        if early or p:
            z = z1 if early else z2
            alpha += (1 - mu) * rate(z)
            beta -= (1 - mu) * log2(z)
            c = mu
        elif j == 7:
            c = (1 - mu) / 2
        values.append(alpha + c * log2(1 + (arb.const_log2() * beta / c).exp()))
    first, middle, last = (
        max(v.upper() for v in group) for group in (values[:3], values[3:7], values[7:])
    )
    cost = (
        first
        + (k - 1) * middle
        + last
        + y[3]
        + (a - 1) * y[4]
        + a * y[5]
        + (delta - 1) * y[7]
    )
    loss = (
        2
        + 12 * log2((1 + z1) * (1 + z2))
        + k * max(arb(0), middle)
        + 5 * y[5]
        + y[6]
        + (8 if local else 6) * y[7]
        + y[9]
    )
    slope = y[5] + y[7]
    check.check('overhead', loss < 50 and slope < arb(1) / 2)
    h = 3 * 10**13 if local else HEIGHT
    gap = 1 - g - cost / k
    slack = gap * h - 64 - 15 * log2(h)
    check.check(
        'uniform margin', cost > 0 and slack > 0 and gap * h * arb.const_log2() > 15
    )
    print(
        'Local' if local else 'Global',
        r,
        target,
        'saving before losses',
        (1 - cost / k).str(16),
        'slack',
        slack.str(10),
    )

    if not local:
        lam, b, c = (arb(v) / 10**6 for v in (818933, 900000, 470000))

        def free(x: arb) -> arb:
            return log2(1 + (x * arb.const_log2()).exp())

        for v in (1 / k, 1 / (k + 1)):
            first_tail = free(lam) - lam * (1 / theta + 41 * v / 1000)
            second_tail = (
                free(c)
                - c * (1 - a) / theta
                + v
                * (2 * (free(b + c) - free(c)) - b * (2 / theta + 18 * arb(1) / 100))
            )
            check.check(
                'discard bounds',
                max(first_tail.upper(), second_tail.upper()) < 1 - g - arb(1) / 1000,
            )


def main() -> int:
    """Replay both finite certificates and small algebraic controls."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    ctx.prec = 160
    check_rounding(check)
    check_cells(check)
    check_polynomials(check, 6 if args.quick else 16)
    coefficients = energy()
    check.check(
        'energy polynomial', len(coefficients) == 49 and sum(coefficients) == 2**36
    )
    for j, row in enumerate(ROWS):
        check_bound(check, row, coefficients, local=j >= 5)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
