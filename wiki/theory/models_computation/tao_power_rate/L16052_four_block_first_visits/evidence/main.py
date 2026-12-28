"""Certify the schedule and inequalities for L16052.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16052_four_block_first_visits/evidence/main.py
Both modes use Python integers, fractions and tools to check the new routing
schedule and constants in a few seconds or less. Full mode also enumerates
a finite padding example, omitted by --quick. Neither mode certifies the
input estimates of L13795, infinite limits or the stated first visit counts.
"""

from __future__ import annotations

from fractions import Fraction as F
from math import isqrt

from tools import Checker, evidence_parser

UNIT = 10**8
START = 178000
WINDOW = 10**6


def ceil_ratio(n: int, d: int) -> int:
    """Round a positive fraction up to an integer."""
    return -(-n // d)


def exp_lower(x: F, degree: int = 80) -> F:
    """Bound exp(x) from below by a finite positive series."""
    total = F(1)
    for j in range(degree, 0, -1):
        total = 1 + x * total / j
    return total


def prefix(check: Checker) -> int:
    """Bound the gap tails, spacing, comparison errors and good share."""
    a, b = F('1.04'), F('1.040006')
    check.check(
        'growth',
        a + F(1, START) < b and (a**4 - 1) * START > 30210 and b**4 < F('1.171'),
    )
    check.check('prefix root', 421**2 < START < 422**2)
    for limit, cap, multiple, size, prob in [
        ('0.031', '2.30', 9, START, '0.00000005'),
        ('0.053', '2.36', 10, 7120, '0.0000000013'),
    ]:
        u, c = F(limit), F(cap)
        # The omitted terms from order 13 onward are below 1/10^12 for u<1/10.
        upper = exp_lower(u, 12) + F(1, 10**12)
        check.check(
            f'derivative {limit}', upper < 2 and 2 * upper < c * (2 - upper) ** 2
        )
        check.check(f'parameter {limit}', multiple**2 < size * (c * u) ** 2)
        rate = multiple**2 / (2 * c)
        check.check(
            f'tail {limit}',
            F(prob) * exp_lower(rate) > 2 and (multiple == 9 or rate > 20),
        )

    t = F('0.20002')
    check.check('tolerances', t * t > b - 1 and (1 + 10 * t / 92) ** 20 < a**11)
    check.check(
        'maximum', (F(83 * 11, 9) / 29) ** 11 < (F(83, 1) / (92 * F('.45'))) ** 20
    )
    check.check('log interval', 2**1584 < 3**1000 < 2**1585)
    lower = 2 - F(29, 421)
    check.check('five blocks', lower > F('1.585') * b**5 + F('.002'))
    for blocks, saving in [(1, F('.3')), (5, F('.19'))]:
        check.check(
            f'offset {blocks}',
            lower - F('1.585') - (b**blocks - 1) * F('.585') > saving,
        )
    check.check('spacing', F('.376') * (2 * 422 + F(1, 9)) < 318)

    u, v = F('7.18'), F('6.34')
    check.check(
        'series',
        (1 - 1 / u) ** 40 * a**153 > 1
        and (1 - 1 / v) ** 8 * b**35 < 1
        and F(18, 19) ** 20 * a**29 > 1,
    )
    cost = F('.755')
    check.check(
        'square mean sum',
        F('.0014') ** 2 * 318 * u * (92 * u - 83 * v) < cost**2 * F('1.007') ** 8,
    )
    check.check('error sum', F(3, 10**9) * 318 * 92 * 19 < F('.0017'))
    check.check('conditional mass', F('.764') - 3**8 * F(5, 10**8) > F('.763'))
    slope = F(7, 8)
    mean = F('.763') * (1 - cost / (2 * slope)) - slope * cost / 2
    check.check('score', mean > F('.103') and F('.093') * exp_lower(F('10.6')) > 2862)

    p = START
    for _ in range(4):
        p = ceil_ratio(26 * p, 25)
    check.check('target precision', p == 208236)
    return p + 1


def route(check: Checker, precision: int) -> tuple[int, int]:
    """Build both passes in increasing precision, checking every clock."""
    # L13795 routing, Section 9. Store tau and interval length in hundredths.
    adaptive = [
        (6, 35, 330, 35040),
        (40, 30, 350, 31006),
        (400, 25, 375, 26314),
        (3000, 30, 350, 31006),
    ]
    fixed = [
        (29, 33, 24208),
        (45, 27, 28066),
        (72, 22, 32367),
        (110, 18, 36886),
        (177, 14, 42842),
    ]
    cost = 0
    blocks = 0
    for upward in (True, False):
        d = 1060 * UNIT // 100 if upward else 678 * UNIT // 1000
        while 1000 * d > 678 * UNIT if upward else 1000 * d < 177 * precision * UNIT:
            cells = ceil_ratio(1585 * precision + 20000, 18000)
            z = (99 * d // 100 if upward else d) - UNIT // 10000
            if upward or 1000 * d < 18 * precision * UNIT:
                if upward:
                    _, tau, width, beta = adaptive[0]
                else:
                    tau, width, beta = 20, 400, 21359
                    for cap, t, w, b in adaptive:
                        if d < cap * UNIT:
                            tau, width, beta = t, w, b
                            break
                budget = d + isqrt((d + 16 * UNIT) * UNIT) + 1 + 7 * UNIT // 10
                top = isqrt((cells - 1) * budget * UNIT) + 1
                bottom = isqrt((d * UNIT) // (3 * (cells - 1)))
                k = 1 + ceil_ratio(
                    100 * tau * top, width * (100 * UNIT + (50 - tau) * bottom)
                )
                check.check(
                    f'clock {blocks}',
                    4 * ((k - 1) * width) ** 2 < 3 * (tau * (cells - 1)) ** 2,
                )
                lower = isqrt((z + 16 * UNIT) * UNIT)
                gain = beta * z * (2 * lower - UNIT) // (200000 * lower)
            else:
                cap, ell, beta = next(
                    row for row in fixed if 1000 * d < row[0] * precision * UNIT
                )
                check.check(f'fixed width {blocks}', cells > ell)
                k = 2 + ceil_ratio(cells, ell + 1)
                gain = beta * z // 100000
            delta = max((gain - 39 * UNIT) // 36, (gain - 2100) // 51)
            check.check(
                f'growth {blocks}',
                z > 0 and k >= 7 and delta > 0 and (not upward or 100 * delta < d),
            )
            if delta <= 0 or blocks >= 2650:
                raise ValueError(
                    'deficit schedule failed to terminate within the stated count'
                )
            length = k + 4 + ceil_ratio(1585 * k, 34415)
            cost += 18 * cells + 4441 + 4 * length
            precision += length
            d += -delta if upward else delta
            blocks += 1
        label = 'upward' if upward else 'completion'
        actual = blocks, precision, cost, d
        expected = (
            (455, 231365, 161253903, 67712250)
            if upward
            else (2650, 5233065, 2633674092, 93076167547934)
        )
        check.check(label, actual == expected)
        print(label, *actual)
    high = ceil_ratio(1585 * (precision - 1), 1000)
    check.check('cap', high == 8294407 and 9 * high < 2**27)
    check.check(
        'crossing', 84 * (high - 1089) - 3900 > 100 * high - F(17700 * precision, 694)
    )
    check.check('prefactor', 1000 * 42 * 9 * high * 10**7 < 998 * 148050 * 2**39)
    total = 37 + cost + ceil_ratio(153 * high, 10) + 13122
    count = 3 + 9 * high + precision
    check.check('route bounds', total == 2760591679 and count < 81000000)
    return total, count


def clocks(check: Checker, total: int, count: int) -> None:
    """Verify truncation, window mass, padding and deadline comparisons."""
    b = F('1.040006')
    check.check('initial mass', 318 * (92 * b**2 - 83) < 6000)
    check.check('maximum mass', 2862 + F('.755') * (78 + 60) + F('.002') < 3600)
    check.check(
        'tail coefficient', F('.0014') ** 2 * 318 * 92 * 60**2 * F('7.18') ** 2 < 104**2
    )
    check.check(
        'tail decay',
        F('.000017') ** 40 * 60**153 > 104**40
        and F('.0017') ** 20 < F('.000005') ** 20 * 60**29,
    )
    check.check('suffix loss', F(13, 10**10) * 318 * 92 < F('.001'))
    check.check('prefix size', 63 * START * F('1.171') < F('.45') * 30 * WINDOW)
    check.check(
        'suffix width', (F('96.5') * 422) ** 20 * 63**11 < (F('.42') * WINDOW) ** 20
    )
    check.check('onset', total + 15 * WINDOW < 2776000000 and F('.416') * 30 < 13)
    check.check('clock ratio', F(5003, 5399) < F('1.1'))
    check.check('central mass', F('.007') * F('.05') / 2 - F('.000022') > F('.0001'))
    check.check('padding', F('.4') * F('.0001') * 5000 * 2**24 > 2 * WINDOW + 1)
    check.check('count', total + 3 * WINDOW + 30 < 2764000000)
    low = 2633674092 - 2 * count - 2
    check.check('deadlines', low > count and 3 * low > count + total + 2)


def padding(check: Checker) -> None:
    """Test multiplicity after extending the first forward gap to hit a window."""
    cutoff = 16385
    seen = {}
    for x in range(3, 4096, 2):
        y = x
        while 4 * y + 1 < cutoff:
            y = 4 * y + 1
        value = x
        h = 0
        for k in range(1, 14):
            w = 3 * value + 1
            gap = (w & -w).bit_length() - 1
            h += gap
            value = w >> gap
            if value == 5:
                date, totals = seen.setdefault(y, (k, set()))
                check.check(
                    f'unique {x}',
                    date == k and h not in totals and 4 * y + 1 >= cutoff > y,
                )
                totals.add(h)
                z = y
                for j in range(k + 1):
                    check.check(f'first hit {y}, {j}', (z == 5) == (j == k) and z != 1)
                    w = 3 * z + 1
                    z = w // (w & -w)
                check.check(f'visit one {y}', z == 1)
                break
    print(
        'padded starts, maximum multiplicity',
        len(seen),
        max(len(row) for _, row in seen.values()),
    )
    check.check(
        'overlap', len(seen) == 325 and max(len(row) for _, row in seen.values()) == 6
    )


def main() -> int:
    """Run the common certificate and optional example."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    total, count = route(check, prefix(check))
    clocks(check, total, count)
    if not args.quick:
        padding(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
