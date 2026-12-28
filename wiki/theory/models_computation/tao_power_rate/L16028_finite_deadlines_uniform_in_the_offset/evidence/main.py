"""Check the finite transfer and certify the short deadlines in L16028.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16028_finite_deadlines_uniform_in_the_offset/evidence/main.py
Allow about 20 seconds with the repository's tools, NumPy, and python-flint.
Use integers for records with signed offsets and spectral inequalities, 192-bit
Arb balls for analytic bounds, and rationals for the continuous price cover.
Floating point only proposes positive matrices. Quick mode checks two of the
eight matrices and a shorter range of orbits. The asymptotic inputs, strip
estimate, and universal deadline implications are not tested by sampling.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import pairwise
from pathlib import Path

import numpy as np
from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 192
LN2 = arb(2).log()
THETA = arb(3).log() / LN2
UNIT = 10**12
BINARY = (
    (8, 17, 10, 995547653617),
    (8, 9, 5, 1048102658599),
    (12, 27, 20, 774334155093),
    (12, 33, 25, 755796130533),
    (24, 69, 50, 771816710487),
    (24, 7, 5, 783897520744),
    (32, 27, 20, 748496035443),
    (32, 33, 25, 729764354144),
)
TERNARY = (
    (2, 17, 50, -1343018165164),
    (2, 9, 25, -1220553108122),
    (2, 19, 50, -1099092582017),
    (3, 9, 25, -1341789919979),
    (3, 3, 8, -1256253341340),
)
# Reciprocal tilt, density in millionths, horizon numerator, denominator,
# cap in trillionths and number of price vertices.
TABLE = (
    (157, 626911, 44, 25, 525538852729, 25),
    (158, 626936, 44, 25, 525527659179, 25),
    (79, 622943, 9, 5, 515587361445, 29),
    (10, 567836, 44, 25, 554872854053, 4),
    (249, 628395, 44, 25, 524874830632, 25),
    (999, 630298, 44, 25, 524028509108, 25),
    (4999, 630803, 44, 25, 523805258203, 26),
)


def entropy(x: arb) -> arb:
    """Compute binary entropy at an interior point."""
    return -(x * x.log() + (1 - x) * (1 - x).log()) / LN2


def propose(k: int, u: int, v: int) -> list[list[int]]:
    """Find a positive candidate by iterating the two lifts at increasing depths."""
    powers = (k // 3 if k % 3 == 0 else k).bit_length() - 1
    w = np.ones((1, 1))
    for d in range(4, 10):
        n = 2**d
        h = n // 2
        w = np.tile(w, (h // w.shape[0], n // w.shape[1]))
        t = np.arange(n)
        r = np.arange(h)[:, None]
        shift = np.array([(1 - pow(3, j, 2 * n)) // 2 for j in range(h)])[:, None]
        even = (r * n + (3 * t + shift) % n).ravel()
        left = (((r + 1) % h) * n + (3 * t + 2) % n).ravel()
        right = (((r - 1) % h) * n + (t + shift[r[:, 0] - 1]) % n).ravel()
        for _ in range(200 if d == 9 else 80):
            x = w + (u / v) ** 2 * w.ravel()[even].reshape(h, n)
            y = (u / v) * (w.ravel()[left] + w.ravel()[right]).reshape(h, n)
            for a, index in [(x, 0), (y, 1)]:
                if k % 3 == 0:
                    a *= a * a
                for _ in range(powers):
                    np.square(a, out=a)
                z = a[:, :h] + a[:, h:]
                for _ in range(powers):
                    np.sqrt(z, out=z)
                if k % 3 == 0:
                    np.cbrt(z, out=z)
                w[:, index::2] = z
            w /= w.max()
    return np.maximum(1, np.rint(w * 2**52)).astype(np.int64).tolist()


def certify(k: int, u: int, v: int, rate: int) -> bool:
    """Verify the full integer inequality of L13630(c) at level nine."""
    w = propose(k, u, v)
    if len(w) != 256 or any(len(row) != 512 or min(row) < 1 for row in w):
        return False
    denominator = 10**10
    cap = arb(rate + 100000) / UNIT
    numerator = int(
        ((2 * cap * LN2).exp() * denominator * v**2).lower().floor().unique_fmpz()
    )
    if (
        numerator <= 0
        or not (arb(numerator) / (denominator * v**2)).log() < 2 * cap * LN2
    ):
        return False
    scale = denominator**k
    for r, row in enumerate(w):
        se = (pow(3, r, 1024) - 1) // 2
        so = (1 - pow(3, r - 1, 1024)) // 2
        for j, entry in enumerate(row):
            values = []
            for t in (j // 2, j // 2 + 256):
                if j % 2:
                    x = w[(r + 1) % 256][(3 * t + 2) % 512]
                    y = w[(r - 1) % 256][(t + so) % 512]
                    values.append(u * v * (x + y))
                else:
                    values.append(v**2 * row[t] + u**2 * row[(3 * t - se) % 512])
            if scale * (values[0] ** k + values[1] ** k) > (numerator * entry) ** k:
                return False
    return True


def upper(x: arb) -> Fraction:
    """Round a ball upward to a rational, retaining signs of small coefficients."""
    scale = 10**18
    return Fraction(int((x * scale).upper().ceil().unique_fmpz()), scale)


def lines(part: int) -> list[tuple[Fraction, ...]]:
    """Return upper lines A + B p + price (C + D p) on the chosen part."""
    out = []
    zero = arb(0)
    one = arb(1)
    a, b = (one, zero) if part == 1 else (zero, THETA)
    for x in [arb(i) / 101 for i in range(1, 101)] + [
        arb(i) / 1000 for i in range(565, 573)
    ]:
        value = entropy(x)
        slope = ((1 - x) / x).log() / LN2
        out.append((value - x * slope, slope, zero, zero))
        if part == 0:
            if 2 * THETA * x < 1:
                derivative = (1 - THETA * x) * slope - THETA * value
                out.append(
                    (
                        (1 - THETA * x) * value - x * derivative,
                        derivative,
                        zero,
                        2 * THETA,
                    )
                )
        else:
            out.append(((value - x * slope) / 2, slope / 2, a, b))
    if part:
        for k, u, v, f in BINARY + TERNARY:
            intercept = -(arb(u) / v).log() / LN2
            slope = arb(f) / UNIT
            if u > v:
                intercept, slope = slope + arb(1) / 10**7, intercept
            cost = arb(k - 1) / k
            out.append((intercept, slope, a * cost, b * cost))
    return [tuple(map(upper, line)) for line in out]


def covers(
    vertices: tuple[tuple[Fraction, Fraction], ...],
    lo: Fraction,
    hi: Fraction,
    branches: list[tuple[Fraction, ...]],
    p: Fraction,
    budget: Fraction,
    cap: Fraction,
) -> bool:
    """Intersect the two endpoint half-lines, then test for gaps in density."""
    intervals = []
    for a, b, c, d in branches:
        left, right = lo, hi
        for price, mu in vertices:
            v = b + mu + d * price
            z = cap + mu * p + price * (budget - c) - a
            if v > 0:
                right = min(right, z / v)
            elif v < 0:
                left = max(left, z / v)
            elif z < 0:
                right = -1
        if right >= left:
            intervals.append((left, right))
    for a, b in sorted(intervals):
        if a > lo:
            return False
        lo = max(lo, b)
    return lo >= hi


def prices(check: Checker) -> None:
    """Certify the complete price cover for each tilt."""
    r = 1 / (2 * THETA)
    domains = [
        (0, upper(r), lines(0)),
        (-upper(-r), upper(2 * r), lines(1)),
        (-upper(-2 * r), 1, lines(2)),
    ]
    data = iter(
        (Path(__file__).parent / 'assets' / 'prices.txt').read_text().splitlines()
    )
    total = 0
    for t, pn, num, den, cap, size in TABLE:
        head = tuple(map(int, next(data).split()))
        check.check(f'parameters at 1/{t}', head == (pn, 10**6, num, den, cap, size))
        p = Fraction(pn, 10**6)
        budget = 2 * (1 - Fraction(den, num))
        check.check(f'tilt at 1/{t}', THETA * pn * t < (t - 1) * 10**6)
        points = []
        for _ in range(size):
            price, mu = map(int, next(data).split())
            points.append((Fraction(price, 10**10), Fraction(mu, 10**6)))
        check.check(
            f'price range at 1/{t}',
            points[0][0] == 0
            and points[-1][0] * budget >= 1
            and all(mu >= 0 for _, mu in points),
        )
        for i, pair in enumerate(pairwise(points)):
            check.check(
                f'cover at 1/{t}, span {i}',
                pair[0][0] < pair[1][0]
                and all(
                    covers(pair, *domain, p, budget, Fraction(cap, UNIT))
                    for domain in domains
                ),
            )
            total += 1
        print(f'1/{t}, limiting saving', 1 - Fraction(num, den) * Fraction(cap, UNIT))
    check.check(
        'all seven continuous bounds', total == 152 and next(data, None) is None
    )


def step(x: int, q: int) -> int:
    """Apply the shortcut map with signed offset q."""
    return (3 * x + q) // 2 if x % 2 else x // 2


def paths(q: int, bound: int, end: int, check: Checker) -> tuple[int, int, int]:
    """Check the finite cut at tilt 1/10 and two deadline conventions."""
    wide = narrow = nonzero = 0
    for x in range(1, bound + 1):
        y = m = x
        t = j = count = 0
        site = x
        for n in range(end + 1):
            m = min(m, abs(y))
            if m < 10 * abs(q):
                break
            if (1 << (9 * (n - t))) > 3 ** (10 * (j - count)):
                t, count, site = n, j, y
            h = (abs(site) // abs(q)).bit_length() - 1
            if (1 << n) * m**18 * q * q >= x**20:
                wide += 1
                nonzero += t > 0
                check.check('remaining length at kappa two', t + 2 * h <= n)
                check.check('head size', abs(site) ** 20 * (1 << t) <= x**20)
                z = site
                v = z * pow(q, -1, 1 << (2 * h)) % (1 << (2 * h))
                ones = 0
                for i in range(1, 2 * h + 1):
                    check.check('parities agree on a class', z % 2 == v % 2)
                    ones += v % 2
                    z, v = step(z, q), step(v, 1)
                    check.check(
                        'all remaining prefixes', 3 ** (10 * ones) >= 1 << (9 * i)
                    )
            if m >= 400 * abs(q) and (1 << n) * m**8 * q * q >= x**10:
                narrow += 1
                check.check('one fewer bit', t + 2 * (h - 1) <= n)
            j += y % 2
            y = step(y, q)
    return wide, narrow, nonzero


def main() -> int:
    """Run the arithmetic, orbit, price, and matrix checks."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    a = arb(1) / 16
    delta = 1 - entropy((1 - a) / THETA)
    check.check(
        'fair tail over the uniform range',
        delta > arb(1) / 64 and 2 ** (-delta) < arb(127) / 128,
    )
    check.check('ten cuts and product', 66**10 < 2**61 and 2**210 * 66**55 < 2**548)
    check.check(
        'mass after summation',
        2**25 * (2**88 + 1) ** 2 * 2 + 1 + 9 * 2**166 * 8**3 * 2**16 < 2**205,
    )
    check.check(
        'single block at 158',
        1 - entropy(arb(157) / (158 * THETA)) > arb('0.047004')
        and 2 ** (arb(1) / 158) > 1 + arb(1) / 240,
    )
    check.check('longer projection point', 65536 * 15773 * THETA < 65535 * 25000)
    bound, end = (512, 28) if args.quick else (2048, 40)
    counts = [paths(q, bound, end, check) for q in (-9, -5, -3, -1, 1, 3, 5, 9)]
    totals = tuple(map(sum, zip(*counts)))
    print('Deadlines at kappa two, one fewer bit, positive record dates', totals)
    check.check(
        'both regimes and nonzero cuts',
        totals == ((3124, 37, 408) if args.quick else (14690, 2207, 4162)),
    )
    prices(check)
    for row in BINARY[::7] if args.quick else BINARY:
        check.check(f'integer matrix {row}', certify(*row))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
