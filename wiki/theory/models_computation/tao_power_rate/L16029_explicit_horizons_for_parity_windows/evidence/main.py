"""Verify the finite horizons, projection sizes and exponent bounds in L16029.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16029_explicit_horizons_for_parity_windows/evidence/main.py
Both modes take about a second with tools and python-flint. All four rows
use 256-bit Arb enclosures. Quick mode shortens the integer partition tests.
The program uses the local estimates in L14098 as input. It does not check
the Subspace Theorem, profile extraction, or asymptotic counting argument.
"""

from __future__ import annotations

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256
LN2 = arb(2).log()


def log2(x: arb) -> arb:
    """Return an enclosure of the binary logarithm."""
    return x.log() / LN2


P = 1 / log2(arb(3))
BETA = log2(arb(3)) - 1
H = -P * log2(P) - (1 - P) * log2(1 - P)
J = -log2(1 - P)
CURVE = P / (4 * (1 - P) * LN2)
R = log2(arb('6.37675795'))
C = R - 4 * P * log2(arb('1.52'))
SIGMA = 3 * (H + C) / 7
TAU = SIGMA - R / 4
CHI = (J - H) / 2
DELTA = J / 2 - R / 4
E10 = P * log2(arb('1.722'))
E11 = P * log2(arb('1.678'))
G10 = (log2(arb('3.97089988')) / 2 - E10) * 20 / 11
G11 = (log2(arb('3.81937414')) / 2 - E11) * 11 / 6
A = 11 * (G10 - G11) / 20
B = E10 - 9 * G11 / 20


def ceiling(x: arb) -> int:
    """Require the entire enclosure to have the same ceiling."""
    return int(x.ceil().unique_fmpz())


def horizon(check: Checker, width: arb, eps: arb, s: arb, exponent: int) -> None:
    """Bound the time by logarithms without constructing either large integer."""
    j = ceiling(2 * BETA * width / eps - 1)
    xi = eps * (1 + 1 / BETA) / 2
    count = 1 + int((-8 * s.log() / eps).floor().unique_fmpz())
    check.check(
        'length induction', width > 1 and j >= 1 and (j + 1) * eps / 2 >= BETA * width
    )
    check.check('extraction', count * eps / 8 > -s.log())
    log_bound = ((3 * count * width).log() + j * (2 + width / xi).log()) / arb(10).log()
    check.check('horizon fits with seven digits to spare', log_bound < exponent - 7)
    print('s and upper bound for log10 of chain length', s.str(10), log_bound.str(20))


def pair_bound(
    check: Checker,
    b: arb,
    unit: int,
    margin: arb,
    eps: arb,
    s: arb,
    exponent: int,
    *,
    mixed: bool,
) -> arb:
    """Bound the number of blocks, the separation cost, and the constant in (8)."""
    blocks = ceiling((1 + margin) / (2 * unit * b * (6 - 5 * BETA)))
    n = 22 * unit * (blocks + int(mixed))
    if mixed:
        blocks = (n + 20 * unit - 1) // (20 * unit)
    contact = arb(5) if mixed else (n + 2) * b
    horizon(check, contact, eps, s, exponent)
    check.check('fit with one residue', (n + 2) * b <= contact)
    check.check('forward propagation', BETA * b + eps < b)
    imbalance = arb(19 * unit + 4) / 2 if mixed else 5 * unit + 1
    loss = imbalance * BETA * b + (n + 1) * eps
    check.check('strict separation', loss < margin)
    rate = E10 if mixed else E11
    err = (blocks + 1) * b + (n + 1) * eps + n * rate * eps
    return (
        G11 * (1 + margin + 12 * unit * b) + err + (20 * A * unit * b if mixed else 0)
    )


def matchings(
    check: Checker, intercept: arb, s: arb, k: int, eta: arb, bounds: tuple[str, ...]
) -> None:
    """Check both meshes, the two matching costs, and the final elimination."""
    dc, du, dl, ds, top = map(arb, bounds)
    reserve = (12 * k + 13) * eta
    theta = reserve + 7 * eta
    c_max = arb('1.04') / 7
    check.check(
        'two resolutions', 12 * c_max < arb(20) / 11 and 30 * c_max + arb(4) / k < 5
    )
    check.check('early bits', eta < (1 - BETA) * P / (7 * k) and P * c_max < 2)
    check.check('late mesh', 12 * P > 6 and eta < arb(2) / k)
    cap = (intercept + 12 * A * c_max - s) / (A + B)
    u = (intercept + 12 * A * (1 + theta) / 7 - s) / (B - 5 * A / 7)
    check.check('mesh endpoints and gain', cap + theta < arb('0.04') and 0 < u < cap)
    check.check('early bounds', cap < dc and u < du)
    common = arb(2) / k + reserve + SIGMA * theta
    first = (
        common
        + 6 * (J - H + 4 * CURVE * BETA) * eta
        + 6 * H * eta
        + 3 * k * (R - C) * eta
    )
    late = (SIGMA + TAU * u + first - s) / CHI
    check.check(
        'late gain and propagation', 0 < late < dl and cap + late + eta < P / 14
    )
    check.check('partition', late / 120 < arb(1) / 24 and k % 2 == 0)
    width = (6 - late / 2) / 7 - u
    check.check('matched width', width > arb('0.8'))
    second = (
        common
        + 3 * k * (J - H + 4 * CURVE * u / width) * eta
        + 3 * H / (2 * k)
        + 3 * (J - H) * eta / 4
        + (6 * k + 12) * (R - C) * eta / 4
        + 3 * C * eta
        + 30 * (H + C) * c_max / k
    )
    f = arb(1) / 2 - late / 24
    c1 = CURVE / (6 * (1 + u + theta) / 7 + 12 * eta)
    c2 = CURVE * f**2 / (6 * (1 + u + theta) / 7 - f * u)
    w = (
        -H / 28
        + 3 * C / 14
        + 3 * H / 4
        - R / 4
        + (DELTA / 14 + 3 * R / 56) * 7 * cap / 12
    )
    v = CHI + c1 / 250
    check.check(
        'curvatures and weights',
        0 < f < arb(6) / 7 and c1 > 0 and c2 > 0 and w > 0 and v > 0,
    )
    derivative = TAU - v * (DELTA / 2 + 2 * c2 * u) / (w + v)
    phi = (
        SIGMA
        + TAU * u
        + (w * (first + c1 / 250000) + v * (second - DELTA * u / 2 - c2 * u**2))
        / (w + v)
    )
    check.check('positive derivative at u', derivative > ds > 0)
    check.check('strict final bound', phi < top < s)
    print(
        'Early cap, u, late cap, derivative, final bound',
        *(x.str(15) for x in (cap, u, late, derivative, phi)),
    )


def partitions(check: Checker, limit: int) -> None:
    """Test the second partition in units of c/k including the empty early part."""
    for k in range(2, limit + 1, 2):
        for n in range((k - 1) // 24 + 1):
            a, x, y, omitted = 6 * k - 60 * n, 6 * k - 144 * n, 24 * n, 180 * n
            check.check(
                'early groups',
                min(a, x, y, omitted) >= 0
                and a + x + y + omitted == 12 * k
                and x % 12 == y % 12 == 0,
            )
            # At the lower boundary L=r and zero overshoot, each late part has size k/2+70n.
            z = y + 6 * k + 840 * n
            check.check(
                'observed sizes at the boundary',
                z + x // 6 == 7 * k + 840 * n
                and x + z // 6 == a + (x + z) // 12 == 7 * k,
            )


def main() -> int:
    """Run all scalar certificates and the integer bundle exercises."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    check.check(
        'constants', 0 < BETA < 1 and C > 0 and TAU > 0 and CHI > 0 and DELTA > 0
    )
    check.check('pair signs', E10 > E11 > 5 * G11 / 11 > 0 and B > 5 * A / 7 > 0)
    for width, unit, margin, tol, rate, exponent, cap in (
        (18, 50, '0.0013', 36, '0.9153', 32440 * 10**8, '0.915007'),
        (24, 400, '0.00008', 46, '0.9093', 42029 * 10**11, '0.909205'),
    ):
        result = pair_bound(
            check,
            arb(2) ** -width,
            unit,
            arb(margin),
            arb(2) ** -tol,
            arb(rate),
            exponent,
            mixed=False,
        )
        check.check('one order', result < arb(cap) < arb(rate))
        print('One-order bound', result.str(15))
    for width, unit, margin, tol, rate, exponent, k, coarse, bounds in (
        (
            40,
            10**6,
            arb('0.00001'),
            66,
            '0.90643',
            88203186 * 10**14,
            200000,
            34,
            ('0.031554', '0.031492', '0.001780', '0.2132', '0.906412842'),
        ),
        (
            52,
            2**24,
            arb(2) ** -24,
            80,
            '0.9063109',
            17431548 * 10**19,
            2**25,
            52,
            ('0.032713', '0.032658', '0.002027', '0.2130', '0.906310164'),
        ),
    ):
        b, eps, eta = (arb(2) ** -d for d in (width, tol, coarse))
        check.check('fine in coarse', eps + BETA * b < eta)
        result = pair_bound(
            check, b, unit, margin, eps, arb(rate), exponent, mixed=True
        )
        matchings(check, result, arb(rate), k, eta, bounds)
    check.check('deadline multiplier', 10**7 - 9063109 - 936890 == 1)
    partitions(check, 96 if args.quick else 960)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
