"""Certify the ternary norm and entropy comparison for central parity words.

Run from the repository root with the repository tools.
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16137_central_parity_continuations/evidence/main.py
Both modes check every polynomial using integers and every logarithm by
rational bounds. A numerical search only proposes the integer vector.
Allow a few seconds. The quick option shortens the forward comparisons.
Neither mode checks the imported theorems or the asymptotic estimates.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import pairwise, product
from math import comb, factorial, floor

from tools import Checker, evidence_parser

Rows = dict[int, list[list[tuple[int, int]]]]

SIZE = 3**7
BIAS = Q(77, 100)
ALPHA = Q(3, 7)
LOSS = Q('.01687')
RATE = Q('1.0187')
BETA = Q('.70244')


def transitions() -> Rows:
    """List all admissible low states with the first 32 geometric weights."""
    masses = [77 * 23 ** (g - 1) * 100 ** (32 - g) for g in range(1, 33)]
    rows = {}
    for y in range(SIZE):
        if y % 3 == 0:
            continue
        rows[y] = []
        for digit in range(3):
            v = y + digit * SIZE
            entries = []
            for g, mass in enumerate(masses, 1):
                state, remainder = divmod((v << g) - 1, 3)
                if remainder == 0:
                    entries.append((state % SIZE, mass))
            rows[y].append(entries)
    return rows


def trial_norm(a: float, b: float) -> float:
    """Choose a numerical trial value on vectors (1,1,x) by bisection."""
    c = b / (2 * a)
    lower, upper = 2 ** (10 / 7), 10**7
    if 2 * (2 + c) >= lower * (1 + 2 * c):
        return a**0.5
    for _ in range(36):
        x = (lower + upper) / 2
        if (1 - c) * x ** (7 / 5) + (2 + c) * x ** (2 / 5) < (1 + 2 * c) * x + 2 * (
            1 - c
        ):
            lower = x
        else:
            upper = x
    return ((a * (2 + x) ** 2 + b * (1 - x) ** 2) / 9) ** 0.5 / (
        (2 + x ** (7 / 5)) / 3
    ) ** (5 / 7)


def proposal(rows: Rows) -> list[int]:
    """Iterate numerical trial norms solely to choose an integer vector."""
    weights = {
        y: [[(j, mass / 100**32) for j, mass in part] for part in parts]
        for y, parts in rows.items()
    }
    z = [float(y % 3 != 0) for y in range(SIZE)]
    for _ in range(32):
        new = [0.0] * SIZE
        for y, parts in weights.items():
            sums = [sum(z[j] * w for j, w in part) for part in parts]
            a = sum(sums) ** 2
            b = 3 * sum(v * v for v in sums) - a
            new[y] = trial_norm(a, b)
        z = new
    scale = 10**18 / max(z)
    return [round(x * scale) for x in z]


def certify_norm(weights: list[int], target: int) -> int:
    """Bound one three-point operator on the full nonnegative half-line."""
    a = sum(weights) ** 2
    b = 3 * sum(x * x for x in weights) - a
    if not 2 * a > b >= 0 or target <= 0:
        raise ValueError('invalid row')
    coeff = [0] * 71
    for i in range(11):
        coeff[7 * i] = 81 * target**14 * comb(10, i) * 2 ** (10 - i)
    # Expand the seventh power of the quadratic in x^5 by the multinomial rule.
    for i in range(8):
        for j in range(8 - i):
            coeff[5 * (i + 2 * j)] -= (
                comb(7, i)
                * comb(7 - i, j)
                * (4 * a + b) ** (7 - i - j)
                * (4 * a - 2 * b) ** i
                * (a + b) ** j
            )
    # Bernstein coefficients after x=u/(1-u), multiplied by 70!.
    initial = [c * factorial(i) * factorial(70 - i) for i, c in enumerate(coeff)]
    pending = [(0, initial)]
    pieces = 0
    while pending:
        depth, row = pending.pop()
        if min(row) > 0:
            pieces += 1
            continue
        if depth >= 16:
            raise ValueError('positivity unresolved')
        # de Casteljau subdivision, multiplying both child rows by 2^70.
        left, right = [], []
        while row:
            left.append(row[0] << (len(row) - 1))
            right.append(row[-1] << (len(row) - 1))
            row = [v + w for v, w in pairwise(row)]
        pending.extend(((depth + 1, left), (depth + 1, right[::-1])))
    return pieces


def trit_check(check: Checker) -> None:
    """Bound every transition sum and certify each unit state."""
    rows = transitions()
    z = proposal(rows)
    if len(z) != SIZE or any(
        type(v) is not int or not (v > 0 if y % 3 else v == 0) for y, v in enumerate(z)
    ):
        raise ValueError('invalid integer vector')
    base = 100**32
    tail = max(z) * 23**32
    pieces = 0
    for y in range(SIZE):
        if y % 3 == 0:
            continue
        upper = []
        for part in rows[y]:
            mass = sum(z[j] * w for j, w in part)
            upper.append((mass + tail + base - 1) // base)
        pieces += certify_norm(upper, floor(RATE * z[y]))
    check.check(
        f'positive polynomial covers on {pieces} leaves across all unit states',
        len(rows) == 1458 and pieces >= 1458,
    )


@cache
def natural(x: Q) -> tuple[Q, Q]:
    """Bound ln(x) on [1,2] including the geometric tail."""
    if not 1 <= x <= 2:
        raise ValueError('argument outside the reduced interval')
    t = (x - 1) / (x + 1)
    value = 2 * sum(t**i / i for i in range(1, 36, 2))
    return value, value + 2 * t**37 / (37 * (1 - t**2))


@cache
def logs(x: Q) -> tuple[Q, Q]:
    """Round a binary logarithm outwards to 16 decimal places."""
    power = x.numerator.bit_length() - x.denominator.bit_length()
    x = Q(x) / Q(2) ** power
    if x < 1:
        x *= 2
        power -= 1
    lo, hi = natural(x)
    den_lo, den_hi = natural(Q(2))
    scale = 10**16
    return (
        power + Q(floor(scale * lo / den_hi), scale),
        power - Q(floor(-scale * hi / den_lo), scale),
    )


def tangent(p: Q, x: Q) -> Q:
    """Enclose the entropy tangent at p from above on the unit interval."""
    return x * logs(1 / p)[1] + (1 - x) * logs(1 / (1 - p))[1]


def cover(low: Q, high: Q, weighted: bool) -> int:
    """Certify the cleared inequality by affine and quadratic interpolation."""
    theta_lo, theta_hi = logs(Q(3))
    alpha, loss = (ALPHA, LOSS) if weighted else (Q(0), Q(0))
    fee = (1 - 2 * BETA / theta_hi) / (2 - alpha)
    budget = 1 - BETA + (theta_lo / 2 - BETA) * (alpha - 2 * loss) / (2 - alpha)
    pending = [(Q(0), Q(1, 2), low, high, 0)]
    pieces = 0
    while pending:
        a, b, c, d, depth = pending.pop()
        mid_q, mid_s = (a + b) / 2, (c + d) / 2
        p = BIAS if weighted else mid_s
        for q in (a, b):
            prefix = tangent(mid_q, q) - theta_lo * q
            left, mid, right = [
                (s - q) * (s * budget - fee * tangent(p, s))
                - s * (s - Q(1, 2)) * prefix
                for s in (c, mid_s, d)
            ]
            if min(left, right, 2 * mid - (left + right) / 2) <= 0:
                if depth >= 16:
                    raise ValueError('entropy comparison unresolved')
                pending.extend(
                    (x, y, u, v, depth + 1)
                    for (x, y), (u, v) in product(
                        ((a, mid_q), (mid_q, b)), ((c, mid_s), (mid_s, d))
                    )
                )
                break
        else:
            pieces += 1
    return pieces


def continuations(length: int, first: int, stride: int) -> bool:
    """Compare all continuation counts with direct word reconstruction."""
    scale = 1 << length
    ell = floor(BETA * length)
    modulus = 1 << ell
    actual, predicted = Counter(), Counter()
    for u in range(scale):
        x = first + stride * u
        k = 0
        for _ in range(length):
            k += x % 2
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        actual[k, x % modulus] += 1
    for word in product((0, 1), repeat=length):
        k = sum(word)
        numerator = 0
        for i, bit in enumerate(word):
            if bit:
                numerator = 3 * numerator + (1 << i)
        u = -(3**k * first + numerator) * pow(3**k * stride, -1, scale) % scale
        y, rem = divmod(3**k * (first + stride * u) + numerator, scale)
        if rem or numerator > scale * (Q(3, 2) ** k - 1):
            return False
        predicted[k, y % modulus] += 1
    return actual == predicted


def main() -> int:
    """Run the proof arithmetic and finite forward comparisons."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    trit_check(check)
    low, high = logs(Q(3))
    check.check(
        'log factors',
        Q('1.5849') < low < high < Q('1.585') and logs(RATE)[1] < LOSS * low,
    )
    direct = cover(Q('.63'), Q('.68'), False)
    weighted = cover(Q('.68'), Q(1), True)
    check.check(
        f'direct and weighted entropy covers on {direct} and {weighted} rectangles',
        direct > 0 and weighted > 0,
    )
    limit = 6 if args.quick else 10
    check.check(
        f'parity and image residue counts through length {limit}',
        all(
            continuations(length, first, stride)
            for length, first, stride in product(
                range(1, limit + 1), (1, 2**80 + 14), (1, 3, 27)
            )
        ),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
