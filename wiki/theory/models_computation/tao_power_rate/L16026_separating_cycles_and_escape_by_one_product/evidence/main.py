"""Check the five angular products and the separate cycle and escape tests.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16026_separating_cycles_and_escape_by_one_product/evidence/main.py
Both modes check all five-date cuts. Use 165 synthetic mixtures (35
with --quick). Cell probabilities use exact fractions. Numerical
harmonic diagnostics use mpmath. Allow a few seconds with the repository
tools. These are model checks, not orbit limits or a descent computation.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import pairwise, product
from math import comb

from mpmath import mp

from tools import Checker, evidence_parser

C = F(4, 3)
DELTA = F(9, 8)
ARC = C / DELTA
MARK = F(13, 12)


def _fold(x: F) -> F:
    while x < 1:
        x *= 2
    while x >= 2:
        x /= 2
    return x


def _cells(scales: list[F]) -> list[F]:
    return sorted(
        {F(1), F(2)} | {_fold(b / s) for s in scales for b in (1, ARC, C, 2 / DELTA)}
    )


def _read(x: F) -> tuple[int, int]:
    return int(_fold(x) < C), int(_fold(DELTA * x) < C)


def _five(check: Checker) -> None:
    table = [
        (2668, 3737, 2187),
        (1757, 2539, 1458),
        (2321, 3355, 1944),
        (1595, 2215, 1296),
        (2105, 2923, 1728),
        (1451, 1927, 1152),
        (1913, 2539, 1536),
        (2529, 3459, 2048),
    ]
    means = F(413, 1000), F(416, 1000)
    vertices = []
    hits = []
    for k, (num_a, num_b, den) in enumerate(table):
        scales = [C ** (k - h) for h in range(5)]
        a = b = F(0)
        for left, right in pairwise(_cells(scales)):
            for scale in scales:
                i, j = _read(scale * (left + right) / 2)
                a += (right - left) * i * j
                b += (right - left) * abs(i - j)
        check.check(f'five-date cut {k}', (den * a, den * b) == (num_a, num_b))
        hits.append(a)
        for m in means:
            vertices.append((m * a + (3 * m - 1) * (5 - a - b), (1 - 2 * m) * b))
    hits.extend(5 * (3 * m - 1) for m in means)
    check.check('one hit', (min(hits), max(hits)) == (F(2321, 1944), F(1451, 1152)))
    for m, n in product(means, repeat=2):
        vertices.append(
            (5 * ((3 * m - 1) * n + (3 * n - 1) * m), 10 * (1 - 2 * m) * (1 - 2 * n))
        )
    signed = [u - v for u, v in vertices]
    check.check(
        'all vertices',
        len(vertices) == 20 and min(signed) > F(68, 100) and max(signed) < F(77, 100),
    )
    check.check(
        'extreme means', (min(signed), max(signed)) == (F(68431, 100000), F(5849, 7680))
    )
    ratios = [(u + v) / (u - v) for u, v in vertices]
    check.check(
        'absolute against signed', max(ratios) == F(128983, 68431) < F(189, 100)
    )


def _real(x: F) -> mp.mpf:
    return mp.mpf(x.numerator) / x.denominator


def _mixtures(check: Checker, n: int) -> None:
    count = 0
    angle = 4 * mp.pi * mp.j
    c = mp.log(_real(C), 2)
    delta = mp.log(_real(DELTA), 2)
    a = mp.log(_real(ARC), 2)
    mark = mp.log(_real(MARK), 2)
    check.check('mark support', MARK**1000 < 2**136 and F(136923, 1000000) < F(1, 6))
    cells = []
    for left, right in pairwise(_cells([F(1), MARK])):
        l_angle = mp.log(_real(left), 2)
        r_angle = mp.log(_real(right), 2)
        harmonic = (mp.exp(-angle * l_angle) - mp.exp(-angle * r_angle)) / angle
        cells.append(((left + right) / 2, right - left, r_angle - l_angle, harmonic))

    # Use an interior cycle mean. Escape mass is split over two marks.
    m = F(414, 1000)
    for i, j, k in product(range(n + 1), repeat=3):
        if i + j + k > n:
            continue
        count += 1
        d, p, e0 = F(i, n), F(j, n), F(k, n)
        e = 1 - d - p
        e1 = e - e0
        b = p * (1 - 2 * m)
        name = f'{i},{j},{k} in units of 1/{n}'
        pos = neg = tagged_neg = F(0)
        masses = {'H': d, 'C': p, 'E': e}
        ordered = {(s, t): F(0) for s, t in product(masses, repeat=2) if s != t}
        tagged_hit = mp.mpf(0)
        y = mp.mpc(0)
        for x, width, length, harmonic in cells:
            draws = [
                ('H', 0, 0, d),
                ('C', 1, 1, p * (3 * m - 1)),
                ('C', 1, 0, b),
                ('C', 0, 1, b),
                ('C', 0, 0, p * m),
                ('E', *_read(x), e0),
                ('E', *_read(MARK * x), e1),
            ]
            signed = he = F(0)
            for (s, i0, i2, u), (t, j0, j2, v) in product(draws, repeat=2):
                sign = (i0 - j0) * (i2 - j2)
                mass = u * v
                signed += sign * mass
                if s != t:
                    ordered[s, t] += mass * width
                if {s, t} == {'H', 'E'}:
                    he += sign * mass
                if sign == 1:
                    pos += mass * width
                if sign == -1:
                    neg += mass * width
                    if 'E' not in (s, t):
                        tagged_neg += mass * width
            tagged_hit += _real(he) * length
            y += _real(signed) * harmonic

        check.check(
            f'ordered labels {name}',
            all(ordered[s, t] == masses[s] * masses[t] for s, t in ordered),
        )
        check.check(f'tagged cycle {name}', tagged_neg == 2 * b**2)
        check.check(
            f'tagged escape {name}',
            abs(tagged_hit - _real(2 * d * e) * a) < mp.mpf('1e-30'),
        )
        check.check(
            f'negative bounds {name}',
            2 * (b**2 + 7 * b * e / 24) <= neg <= 2 * (b**2 + 7 * b * e / 18),
        )
        check.check(f'absolute bound {name}', 10 * (pos + neg) <= 21 * (pos - neg))

        bracket = _real(1 - e) * mp.sin(2 * mp.pi * a)
        bracket -= _real(2 * p * m) * mp.cos(2 * mp.pi * delta) * mp.sin(2 * mp.pi * c)
        expected = (
            mp.exp(-angle * a / 2)
            * bracket
            * (_real(e0) + _real(e1) * mp.exp(angle * mark))
            / mp.pi
        )
        check.check(f'second coefficient {name}', abs(y - expected) < mp.mpf('1e-30'))
        bound = _real(e * (1 - e)) / mp.pi
        check.check(
            f'coefficient magnitude {name}',
            bound / 4 - mp.mpf('1e-30') <= abs(y) <= bound + mp.mpf('1e-30'),
        )
    check.check('number of mixtures', count == comb(n + 3, 3))
    print('Five-product table and', count, 'four-part mixtures')


def main() -> int:
    """Compare the interpolation vertices and independent cell averages."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    _five(check)
    with mp.workdps(45):
        _mixtures(check, 4 if args.quick else 8)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
