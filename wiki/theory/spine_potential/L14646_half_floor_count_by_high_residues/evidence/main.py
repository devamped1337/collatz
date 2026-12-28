#!/usr/bin/env python3
"""Checks for L14646: the half-floor count from high residues.

The proof runs a clock of 10,000 cells. Each cell c has a density p_c and a
ratio b_c, retained in assets/clock.txt. A head of h bits in the cell is tested
on its first floor(h/(1 - b_c)) parities. The program checks the finite
certificate that the proof uses, and tests small instances of two steps.

Every real constant is enclosed between two integers in units of 10^-50, with
each operation rounded outward. Logarithms come from the series of the inverse
hyperbolic tangent with an explicit tail. The clock is computed in exact
rationals. No floating-point number enters a check.

Checks:

1. log2 3 is below 1584962500722/10^12.
2. The table has 10,000 cells, with 47/142 <= b_c <= 2/5 and
   1/2 <= p_c < log_3 2.
3. The saving (2.1) of the proof page holds in every cell, with a margin
   above 10^-7.
4. The contraction (2.2): 0 < f_c < 1, and every cell that is not last leads
   to a lower cell.
5. A descent has at most 28 heads and its odd terms number less than
   15.6101 H < 16 H.
6. The number nu of L14538 lies between 0.07508868 and 0.07508869, so
   1 - nu/2 lies between 0.962455655 and 0.96245566. In every cell the
   saving per bit is below nu.
7. For every q <= 14 and every odd-letter threshold, the starts 1 <= x <= 2^m
   with m <= q have distinct parity words, and the weight inequality of
   Lemma 1.1 holds on each word at three rational biases.
8. The height step of Lemma 2.1 on every odd x with 2^7 <= x < 2^14 and
   q <= 20 whose first q terms stay at least 16.
9. N(1) = 1 and N(H) = 0 for 2 <= H <= 16.

What the run cannot show. The bound of the claim is for large H, with a
threshold that is not effective. Item 9 agrees with the bound and gives no
evidence for its exponent. The estimate of L14538 is taken as an input and is
not tested.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/spine_potential/L14646_half_floor_count_by_high_residues/evidence/main.py

Runtime: a few seconds.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import pairwise
from math import isqrt
from pathlib import Path

from tools import Checker, evidence_parser

ASSETS = Path(__file__).resolve().parent / 'assets'

UNIT = 10**50
CELLS = 10000
WIDTH = Fraction(1, 2 * CELLS)
SLACK = Fraction(1, 10**8)
SIGMA = Fraction(93, 2500)
ALPHA_UP = Fraction(1584962500722, 10**12)
D_STAR = Fraction(47, 142)
MARGIN = Fraction(1, 10**7)

Interval = tuple[int, int]


def down(value: Fraction) -> int:
    """Return the largest integer number of units at most value."""
    return value.numerator * UNIT // value.denominator


def enclose(value: Fraction) -> Interval:
    """Enclose a rational."""
    low = down(value)
    return (low, low if value.denominator == 1 else low + 1)


def add(a: Interval, b: Interval) -> Interval:
    """Add two intervals."""
    return (a[0] + b[0], a[1] + b[1])


def sub(a: Interval, b: Interval) -> Interval:
    """Subtract two intervals."""
    return (a[0] - b[1], a[1] - b[0])


def mul(a: Interval, b: Interval) -> Interval:
    """Multiply two intervals of any sign."""
    products = [x * y for x in a for y in b]
    return (min(products) // UNIT, -(-max(products) // UNIT))


def div(a: Interval, b: Interval) -> Interval:
    """Divide a nonnegative interval by a positive one."""
    if a[0] < 0 or b[0] <= 0:
        raise ValueError('division outside its domain')
    return (a[0] * UNIT // b[1], -(-a[1] * UNIT // b[0]))


def root(a: Interval) -> Interval:
    """Enclose the square root of a nonnegative interval."""
    if a[0] < 0:
        raise ValueError('square root of a negative number')
    return (isqrt(a[0] * UNIT), isqrt(a[1] * UNIT) + 1)


def log_natural(value: Fraction) -> Interval:
    """Enclose ln(value) for 1 <= value <= 3 by the series 2 atanh(z)."""
    if not 1 <= value <= 3:
        raise ValueError('argument outside the range of the series')
    z = (value - 1) / (value + 1)
    square = enclose(z * z)
    power = enclose(z)
    total = (0, 0)
    terms = 100
    for j in range(terms):
        total = (
            total[0] + 2 * power[0] // (2 * j + 1),
            total[1] - (-2 * power[1] // (2 * j + 1)),
        )
        power = mul(power, square)
    # z <= 1/2, so the tail is at most 2 power / (2 terms + 1) / (1 - 1/4)
    tail = -(-8 * power[1] // (3 * (2 * terms + 1)))
    return (total[0], total[1] + tail)


LN2 = log_natural(Fraction(2))
LN3 = log_natural(Fraction(3))
ONE = (UNIT, UNIT)
LAMBDA = div(LN2, LN3)


def log2_inverse(value: Fraction) -> Interval:
    """Enclose log2(1/value) for 0 < value < 1."""
    shift, scaled = 0, 1 / value
    while scaled > 2:
        scaled, shift = scaled / 2, shift + 1
    return add((shift * UNIT, shift * UNIT), div(log_natural(scaled), LN2))


def entropy(p: Fraction) -> Interval:
    """Enclose the binary entropy of a rational."""
    left = mul(enclose(p), log2_inverse(p))
    right = mul(enclose(1 - p), log2_inverse(1 - p))
    return add(left, right)


def binary_exponent() -> Interval:
    """Enclose t = lambda (1 - lambda)/(lambda^2 + (1 - lambda)^2)."""
    rest = sub(ONE, LAMBDA)
    return div(mul(LAMBDA, rest), add(mul(LAMBDA, LAMBDA), mul(rest, rest)))


T_BIN = binary_exponent()
ROOT_U = root(sub(T_BIN, enclose(D_STAR)))


def phi(b: Fraction) -> Interval:
    """Enclose Phi(b) = (sqrt(t - d) - sqrt(t - b))^2/d."""
    gap = sub(ROOT_U, root(sub(T_BIN, enclose(b))))
    gap = (max(gap[0], 0), gap[1])
    return div(mul(gap, gap), enclose(D_STAR))


def saving(p: Fraction, b: Fraction) -> Interval:
    """Enclose g = (1 - H_2(p) - Phi(b))/(1 - b)."""
    return div(sub(sub(ONE, entropy(p)), phi(b)), enclose(1 - b))


def read_table() -> list[tuple[Fraction, Fraction]]:
    """Read the retained densities and ratios, one cell per line."""
    rows = []
    for line in (ASSETS / 'clock.txt').read_text().splitlines():
        cell, p, b = (int(field) for field in line.split())
        if cell != len(rows):
            raise ValueError('cells out of order')
        rows.append((Fraction(p, 10**5), Fraction(b, 10**4)))
    return rows


def check_constants(chk: Checker) -> None:
    """Check the bound of log2 3 and enclose nu."""
    chk.check(
        'log2 3 < 1.584962500722',
        LN3[1] * ALPHA_UP.denominator < ALPHA_UP.numerator * LN2[0],
    )
    # eta = 1 + lambda log2(lambda) + (1 - lambda) log2(1 - lambda), by the two
    # endpoints of the enclosure of lambda, where the entropy is decreasing
    low = sub(ONE, entropy(Fraction(LAMBDA[0], UNIT)))
    high = sub(ONE, entropy(Fraction(LAMBDA[1], UNIT)))
    eta = (low[0], high[1])
    d = enclose(D_STAR)

    def quadratic(value: Fraction) -> Interval:
        x = enclose(value)
        first = mul(mul(mul(d, sub(ONE, T_BIN)), x), x)
        second = mul(sub(ONE, mul(d, add(ONE, eta))), x)
        return sub(add(first, second), eta)

    chk.check('nu > 0.07508868', quadratic(Fraction(7508868, 10**8))[1] < 0)
    chk.check('nu < 0.07508869', quadratic(Fraction(7508869, 10**8))[0] > 0)


def check_clock(chk: Checker) -> None:
    """Check the conditions on the table and the lengths of a descent."""
    table = read_table()
    chk.check('the table has 10,000 cells', len(table) == CELLS)
    chk.check(
        'every b_c is in [47/142, 2/5] and every p_c in [1/2, lambda)',
        all(
            D_STAR <= b <= Fraction(2, 5)
            and p >= Fraction(1, 2)
            and down(p) + 1 < LAMBDA[0]
            for p, b in table
        ),
    )
    rates = {pair: saving(*pair) for pair in set(table)}
    margins = [
        (Fraction(1, 2) + c * WIDTH) * Fraction(rates[pair][0], UNIT) - SIGMA
        for c, pair in enumerate(table)
    ]
    least = min(margins)
    chk.check('(2.1) holds in every cell with a margin above 10^-7', least > MARGIN)
    chk.check(
        'every saving per bit is below 0.07508869',
        all(rate[1] < 7508869 * UNIT // 10**8 for rate in rates.values()),
    )
    contraction = descent = True
    heads: list[int] = []
    clocks: list[Fraction] = []
    for c, (p, b) in enumerate(table):
        top = Fraction(1, 2) + (c + 1) * WIDTH
        horizon = 1 / (1 - b)
        f = 1 - horizon * (1 - ALPHA_UP * p)
        contraction = contraction and 0 < f < 1
        image = top * f + SLACK
        count, clock = 1, horizon * p * top
        if image > Fraction(1, 2):
            # the cell c' with v_c' < image <= v_c' + WIDTH
            ratio = (image - Fraction(1, 2)) / WIDTH
            lower = -(-ratio.numerator // ratio.denominator) - 1
            if not 0 <= lower < c:
                descent = False
                break
            count += heads[lower]
            clock += clocks[lower]
        # running maxima over the cells up to c
        heads.append(max(count, heads[-1]) if heads else count)
        clocks.append(max(clock, clocks[-1]) if clocks else clock)
    chk.check('(2.2) holds in every cell', contraction)
    chk.check('a cell that is not last leads to a lower cell', descent)
    chk.check('a descent has at most 28 heads', descent and heads[-1] == 28)
    chk.check(
        'its odd terms number between 15.6100 H and 15.6101 H',
        descent and Fraction(156100, 10**4) < clocks[-1] < Fraction(156101, 10**4),
    )
    densities = [p for p, _ in table]
    ratios = [b for _, b in table]
    print(f'  least margin in (2.1): {float(least):.4e}')
    print(f'  largest clock: {float(clocks[-1]):.6f}')
    print(f'  densities {float(min(densities))} to {float(max(densities))}')
    print(f'  ratios {float(min(ratios))} to {float(max(ratios))}')


def parities(x: int, q: int) -> tuple[int, ...]:
    """Return the first q parities of x under the shortcut map."""
    word = []
    for _ in range(q):
        word.append(x % 2)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return tuple(word)


def check_words(chk: Checker, longest: int) -> None:
    """Check the injectivity and the weight inequality of Lemma 1.1."""
    distinct = True
    for q in range(1, longest + 1):
        for m in range(1, q + 1):
            words = {parities(x, q) for x in range(1, 2**m + 1)}
            distinct = distinct and len(words) == 2**m
    chk.check(
        f'starts up to 2^m have distinct words of q >= m letters, q <= {longest}',
        distinct,
    )
    # p^a (1 - p)^(q - a) >= p^k (1 - p)^(q - k) for a >= k and p >= 1/2
    weights = True
    for p in (Fraction(1, 2), Fraction(3, 5), Fraction(63, 100)):
        for q in range(1, longest + 1):
            values = [p**a * (1 - p) ** (q - a) for a in range(q + 1)]
            weights = weights and all(x <= y for x, y in pairwise(values))
    chk.check('the weight of a word does not decrease in its number of ones', weights)


def check_height(chk: Checker, bits: int) -> None:
    """Check T^q(x) 2^q < 2 x 3^a, the height step, in integers."""
    good, tested = True, 0
    for x in range(2**7 + 1, 2**bits, 2):
        y, odd = x, 0
        for q in range(1, 21):
            if y < 16:
                break
            if y % 2:
                odd += 1
                y = (3 * y + 1) // 2
            else:
                y //= 2
            tested += 1
            good = good and x * 3**odd <= y * 2**q < 2 * x * 3**odd
    chk.check(f'the product of the odd terms is below 2 on {tested} prefixes', good)


def guarded(bits: int) -> int:
    """Return N(bits) by following every odd start of that bit length."""
    floor = 2 ** (bits // 2)
    total = 0
    for x in range(2 ** (bits - 1) | 1, 2**bits, 2):
        y = x
        for _ in range(16 * bits):
            if y < floor:
                break
            y = 3 * y + 1
            y //= y & -y
        else:
            total += 1
    return total


def main() -> int:
    """Run every check."""
    args = evidence_parser(__doc__ or 'Check the clock of L14646.').parse_args()
    chk = Checker()
    check_constants(chk)
    check_clock(chk)
    check_words(chk, 10 if args.quick else 14)
    check_height(chk, 11 if args.quick else 14)
    largest = 12 if args.quick else 16
    counts = [guarded(bits) for bits in range(1, largest + 1)]
    chk.check(
        f'N(1) = 1 and N(H) = 0 for 2 <= H <= {largest}',
        counts == [1] + [0] * (largest - 1),
    )
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
