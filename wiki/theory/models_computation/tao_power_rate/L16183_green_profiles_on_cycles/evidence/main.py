"""Check L16183 on Green profiles and trace denominators.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16183_green_profiles_on_cycles/evidence/main.py

Allow tens of seconds. Check all nonempty words through length eight,
two 11-bit trace examples, eleven affine laps, three loops through 445,
the first 513 multiplier-five sites from 7 and the 6000 integral cells.
Use --quick for words through length four in the exhaustive sweep.
These tests do not establish the asymptotic separation.
Use Python integers and fractions with the repository checker and the
local acoustic_layers helper in L16182. No external data files are needed.
"""

from __future__ import annotations

import sys
from collections.abc import Sequence
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(
    0,
    str(
        Path(__file__)
        .resolve()
        .parents[2]
        .joinpath('L16182_delay_of_two_acoustic_layers', 'evidence', 'util')
    ),
)
from acoustic_layers import (
    ceil_fraction,
    check,
    delay_list,
    errors,
    rotation,
    slope,
    step,
)


def compose(left: tuple, right: tuple) -> tuple:
    """Multiply two transfer matrices in row order."""
    a, b, c, d = left
    e, f, g, h = right
    return (a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h)


def verify_ring(bits: Sequence[int]) -> tuple[int, int, F]:
    """Check both orientations and the integer trace congruence."""
    n = len(bits)
    d = (1 << n) - 3 ** sum(bits)
    left = delay_list(bits)
    right0 = delay_list(bits[::-1])
    right = [right0[-i % n] for i in range(n)]
    q, qr = left[0].denominator, right[0].denominator
    check(sum(left) == sum(right), 'reverse trace')
    check(sum(left).denominator == q * qr // gcd(abs(d), q * qr), 'trace denominator')
    check(all(x.denominator == q for x in left), 'common grid')
    trace = sum(left)
    columns = [F(0)] * n
    ratio = F(3 ** sum(bits), 1 << n)
    for i in range(n):
        x = F(left[i] - 2, 4)
        check(
            x.numerator % 2 == bits[i] and (x > 0) == (d > 0 and sum(bits) > 0),
            'marked parity and sign',
        )
        v, total = F(1), F(0)
        for t in range(n):
            j = (i - t) % n
            total += v
            columns[j] += v
            check((d * left[i]).denominator == 1, 'integer row polynomial')
            check(
                ((d * left[i]) * (d * right[j]) - ((1 << n) * v * d * trace)).numerator
                % abs(d)
                == 0,
                'outer product modulo d',
            )
            if d > 0:
                check(ratio < v * left[j] * F(1, left[i]) <= 1, 'separable envelope')
            v *= slope(bits[(j - 1) % n])
        check(total == (1 - ratio) * left[i], 'Green row')
    check(columns == [(1 - ratio) * v for v in right], 'Green column')
    # Split pairs of paths at the two endpoints of a circular arc.
    if d > 0 and n <= 8:
        for j in range(n):
            v, arc = F(1), F(0)
            for t in range(n):
                i = (j + t) % n
                other, back = F(0), F(1)
                for u in range(n - t):
                    other += back
                    back *= slope(bits[(j - 1 - u) % n])
                check(v * back == ratio, 'arc product')
                check(
                    v * other + ratio * arc == (1 - ratio) * v * left[j], 'split at j'
                )
                check(v * other + arc == (1 - ratio) * left[i], 'split at i')
                arc = 1 + slope(bits[i]) * arc
                v *= slope(bits[i])
    return q, qr, sum(left)


def transfer(bits: Sequence[int], z: int | F) -> tuple:
    """Omit a scalar factor common to both orders."""
    matrix = (1, 0, 0, 1)
    for bit in bits:
        m = slope(bit)
        r = F(m - 1, m + 1)
        matrix = compose((z, -r * z, -r, 1), matrix)
    return matrix


def check_rings(chk: Checker, quick: bool) -> None:
    """Enumerate marked words and compare trace examples."""
    limit = 4 if quick else 8
    count = 0
    for n in range(1, limit + 1):
        for bits in product((0, 1), repeat=n):
            verify_ring(bits)
            for z in (-1, 1, F(2, 3)):
                a, b, c, d = transfer(bits, z)
                e, f, g, h = transfer(bits[::-1], z)
                check(
                    a + d == e + h and a * d - b * c == e * h - f * g,
                    'secular reversal',
                )
            count += 1
    chk.check(f'{count} marked words through length {limit}', count == (2 << limit) - 2)
    for word, expected in (
        ('10111001000', (95, 19, 82)),
        ('10011101000', (19, 95, 82)),
    ):
        bits = tuple(map(int, word))
        observed = verify_ring(bits)
        check(all(rotation(bits, i) != bits for i in range(1, len(bits))), 'primitive')
        chk.check(f'integral trace on {word}', observed == expected)


def word_trace(
    start: int, a: int, c: int, gaps: str, denominator: int
) -> tuple[list[int], list[int]]:
    """Reconstruct a least lap from the successive odd gaps."""
    initial = start
    labels, bits = [], []
    x = start
    for gap in gaps:
        for j in range(int(gap)):
            check((x & 1) == int(j == 0), 'odd gap')
            labels.append(x)
            bits.append(x & 1)
            x = step(x, a, c)
            check(gcd(x, denominator) == 1, 'reduced numerator')
    check(x == initial and len(set(labels)) == len(labels), 'primitive lap')
    return labels, bits


def check_controls(chk: Checker) -> None:
    """Compare the native lap with ten altered or rational laps."""
    # Numerator dynamics, with the reduced denominator in the last column.
    rows = (
        ('native', 1, 3, 1, '2', 1),
        ('minus', 1, 3, -1, '1', 1),
        ('minus', 5, 3, -1, '12', 1),
        ('minus', 17, 3, -1, '1112114', 1),
        ('plus5', 19, 3, 5, '113', 1),
        ('plus7', 5, 3, 7, '13', 1),
        ('rational', 1, 3, 17, '25', 17),
        ('rational', 19, 3, 5, '113', 5),
        ('times5', 1, 5, 1, '14', 1),
        ('times5', 13, 5, 1, '115', 1),
        ('times5', 17, 5, 1, '133', 1),
    )
    readings = (
        (6, 1, 1),
        (-2, 1, 1),
        (-18, 1, 1),
        (-66, 1, 139),
        (F(86, 5), 5, 5),
        (F(34, 7), 7, 7),
        (F(38, 17), 17, 17),
        (F(86, 5), 5, 5),
        (F(66, 23), 23, 23),
        (F(278, 101), 101, 101),
        (F(326, 101), 101, 101),
    )
    for (kind, x, a, c, gaps, den), target in zip(rows, readings, strict=True):
        labels, bits = word_trace(x, a, c, gaps, den)
        q, qr, _ = verify_ring(bits)
        delays = delay_list(bits)
        check(
            errors(labels, bits)
            == [2 * ((a - 3) * y + c - 1) * b for y, b in zip(labels, bits)],
            'label source',
        )
        if a == 3:
            check(delays == [2 + F(4 * y, c) for y in labels], 'offset normalization')
        if den > 1:
            check(q == den and delays[0] == 2 + F(4 * x, den), 'rational delay')
        if kind == 'minus':
            check(max(delays) < 0, 'wrong orientation')
        if kind == 'times5':
            check(q > 1, 'five control native lattice')
        chk.check(
            f'{kind} from {F(x, den)} with gaps {gaps}', (delays[0], q, qr) == target
        )
    x = 7
    seen = {x}
    for _ in range(512):
        x = step(x, 5)
        check(x not in seen, 'finite multiplier five prefix')
        seen.add(x)
    chk.check('finite prefix of multiplier five from 7', len(seen) == 513)
    check(
        step(step(step(445))) == 167 and 167 // 2 == 83 and 83 // 2 == 41, '445 choices'
    )
    for y, first, expected in ((167, 668, -4), (83, 664, -16), (41, 656, -48)):
        labels = []
        x = 445
        for _ in range(27):
            labels.append(x)
            x = first if x == 445 else 250 if x == 167 else step(x)
        bits = [x0 & 1 for x0 in labels]
        check(x == 445 and len(set(labels)) == 27 and sum(bits) == 17, 'relaxed lap')
        check(next(u for u in labels[1:] if u & 1) == y, 'relaxed branch')
        check(
            [e for e in errors(labels, bits) if e] == [expected], 'relaxed delay defect'
        )
        q, qr, _ = verify_ring(bits)
        check(q > 1, 'relaxed lattice')
        chk.check(
            f'445 via {y}, defect {expected}',
            (q, qr) == (5077565, 1015513 if y == 41 else 5077565),
        )


def log_bounds(integer: int) -> tuple[F, F]:
    """Enclose a natural logarithm by integrating a geometric sum."""
    t = F(integer - 1, integer + 1)
    partial = 2 * sum(t ** (2 * j + 1) * F(1, 2 * j + 1) for j in range(150))
    return partial, partial + F(2, 301) * t**301 * F(1, 1 - t * t)


def check_integral(chk: Checker) -> None:
    """Bound the integral kernel on each closed cell and check constants."""
    residues = [t - t // 2 - t // 3 - t // 5 + t // 30 for t in range(30)]
    check(set(residues) == {0, 1} and residues[1:6] == [1] * 5, 'factorial weights')
    l2, h2 = log_bounds(2)
    l3, h3 = log_bounds(3)
    l5, h5 = log_bounds(5)
    l7, h7 = log_bounds(7)
    cmax = (14 * h2 + 9 * h3 + 5 * h5) * F(1, 30)
    check(F(18, 5) * cmax < 2 * l2 + l7, 'lcm base')
    check(l2 > F(69, 100) and l3 > F(109, 100), 'log floors')
    check(6 * (2 * l5 - h3 - h7) > 1, 'error exponent')
    check(6 * (6 * h2 + h3 + 2 * h5 + 3 * h7) < 86, 'size exponent')
    check(12 * 28 * 70**2 == 2**6 * 3 * 5**2 * 7**3, 'size factorization')
    # Bound each absolute linear factor separately at the endpoints.
    denom = 12000
    peak = F(0)
    for a in range(denom, 3 * denom // 2):
        b = a + 1
        u = (
            (b - denom)
            * max(abs(3 * a - 4 * denom), abs(3 * b - 4 * denom))
            * (3 * denom - 2 * a)
        )
        peak = max(peak, F(u * u, a**3 * denom**3))
    check(peak < F(1, 400), 'integral kernel')
    check(
        F(69, 100 * 90 * 800) - F(3 * 100**2, 800**2 * 109**2) > F(1, 200000),
        'profile separation',
    )
    chk.check(
        '6000 integral cells, ceiling in millionths',
        ceil_fraction(peak * 10**6) == 2431,
    )
    chk.check('concentration threshold', 1 - F(7, 50) ** 2 * F(1, 3) > F(9934, 10000))


def main() -> int:
    """Run the selected finite ranges."""
    args = evidence_parser(__doc__ or 'Check acoustic layers.').parse_args()
    chk = Checker()
    check_rings(chk, args.quick)
    check_controls(chk)
    check_integral(chk)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
