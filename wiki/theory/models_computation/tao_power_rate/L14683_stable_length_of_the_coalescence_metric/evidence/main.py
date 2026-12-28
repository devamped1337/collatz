"""Check the averages behind the stable length of the coalescence metric.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14683_stable_length_of_the_coalescence_metric/evidence/main.py
With --quick the ranges are smaller.

A pair (a, I) stands for the two starts u and 3^a u + I. All arithmetic is
exact, with rational numbers. For a nonzero r = 2^v q in Z[1/3] with q odd
the program checks that the mean over 2^w consecutive integers n, and over
u, of the absolute count gap of u and u + n r at date v + w is exactly
w binom(2w, w) / 4^w. It does this from the one-step relations and, on
smaller ranges, by following both paths. It also checks the same mean for
the intercepts k / 3^n in the unit interval, the elementary lower bound
sqrt(w)/2, the formula for the powers of a map after clearing its
denominator, and the conjugation used for left composition.
"""

from __future__ import annotations

from fractions import Fraction
from functools import cache
from math import comb

from tools import Checker, evidence_parser

Element = tuple[int, Fraction]

THREE = Fraction(3)
ORIGIN: Element = (0, Fraction(0))
SHIFTS: tuple[tuple[Fraction, int], ...] = (
    (Fraction(1), 0),
    (Fraction(-3), 0),
    (Fraction(6), 1),
    (Fraction(12), 2),
    (Fraction(1, 3), 0),
    (Fraction(-5, 9), 0),
    (Fraction(2, 27), 1),
    (Fraction(20, 9), 2),
)


def parity(x: Fraction) -> int:
    """Return the 2-adic parity of an element of Z[1/3]."""
    return x.numerator % 2


def step(x: Fraction) -> Fraction:
    """Apply the shortcut map to an element of Z[1/3]."""
    return (3 * x + 1) / 2 if parity(x) else x / 2


def compose(g: Element, h: Element) -> Element:
    """Return g after h."""
    return (g[0] + h[0], THREE ** g[0] * h[1] + g[1])


def power(g: Element, n: int) -> Element:
    """Return the n-th power for n >= 0."""
    result = ORIGIN
    for _ in range(n):
        result = compose(result, g)
    return result


def successors(state: Element) -> tuple[Element, Element]:
    """Return the two states that one fair step produces."""
    a, i = state
    if parity(i) == 0:
        return ((a, i / 2), (a, (3 * i + 1 - 3**a) / 2))
    if a >= 1:
        return ((a + 1, (3 * i + 1) / 2), (a - 1, (i - 3 ** (a - 1)) / 2))
    return ((1, (3 * i + 1) / 2), (1, (1 - 3 * i) / 2))


@cache
def gap_sum(state: Element, m: int) -> int:
    """Sum the absolute count gap at date m over the residues modulo 2^m."""
    if state == ORIGIN:
        return 0
    if m == 0:
        return state[0]
    first, second = successors(state)
    return gap_sum(first, m - 1) + gap_sum(second, m - 1)


def odd_count(x: Fraction, m: int) -> int:
    """Count the odd sites among the first m of the path of x."""
    count = 0
    for _ in range(m):
        count += parity(x)
        x = step(x)
    return count


def binomial_gap(w: int) -> Fraction:
    """Return the mean absolute difference of two Bin(w, 1/2) variables."""
    return Fraction(w * comb(2 * w, w), 4**w)


def check_blocks(chk: Checker, top: int, direct_top: int) -> None:
    """Check the mean over blocks of multiples of each shift."""
    chain, paths = True, True
    for r, v in SHIFTS:
        for w in range(1, top + 1):
            date = v + w
            for start in (0, 1, -5):
                total = sum(
                    gap_sum((0, n * r), date) for n in range(start, start + 2**w)
                )
                chain = chain and Fraction(total, 2 ** (w + date)) == binomial_gap(w)
        for w in range(1, direct_top + 1):
            date = v + w
            counts = {
                (u, n): odd_count(u + n * r, date)
                for u in range(2**date)
                for n in range(2**w)
            }
            total = sum(
                abs(counts[(u, n)] - counts[(u, 0)])
                for u in range(2**date)
                for n in range(2**w)
            )
            paths = paths and Fraction(total, 2 ** (w + date)) == binomial_gap(w)
    chk.check('block means of the gap equal the binomial value', chain)
    chk.check('following both paths gives the same block means', paths)


def check_unit_interval(chk: Checker, quick: bool) -> None:
    """Check the mean over intercepts k / 3^n in the unit interval."""
    cases = ((4, 3), (6, 4)) if quick else ((4, 3), (6, 4), (8, 6), (10, 7))
    inside, equal = True, True
    for w, n in cases:
        inside = inside and 2**w <= 3**n
        values = [gap_sum((0, Fraction(k, 3**n)), w) for k in range(2**w)]
        equal = equal and Fraction(sum(values), 4**w) == binomial_gap(w)
        largest = Fraction(max(values), 2**w)
        print(f'  w={w}, n={n}: largest mean gap at date {w} is {float(largest):.4f}')
    chk.check('the intercepts k/3^n lie in the unit interval', inside)
    chk.check('their mean gap equals the binomial value', equal)


def check_elementary(chk: Checker) -> None:
    """Check the binomial identity, the square root bound and two formulas."""
    identity, bound = True, True
    for w in range(1, 201):
        total = sum(abs(j - w) * comb(2 * w, j) for j in range(2 * w + 1))
        identity = identity and Fraction(total, 4**w) == binomial_gap(w)
        bound = bound and 4 * binomial_gap(w) ** 2 >= w
    chk.check('the binomial mean has the stated closed form', identity)
    chk.check('the closed form is at least sqrt(w)/2 for w through 200', bound)
    powers = True
    for c, r, j in (
        (1, Fraction(7, 9), 2),
        (2, Fraction(-4, 3), 1),
        (3, Fraction(5), 0),
    ):
        cleared = compose(compose((j, Fraction(0)), (c, r)), (-j, Fraction(0)))
        i = 3**j * r
        powers = powers and cleared == (c, i) and i.denominator == 1
        for n in range(1, 8):
            intercept = i * (3 ** (c * n) - 1) / (3**c - 1)
            powers = powers and power(cleared, n) == (c * n, intercept)
            powers = powers and 2 * abs(intercept) <= abs(i) * (1 + 3 ** (c * n))
    chk.check('powers of a cleared map have the stated intercept', powers)
    conjugate = all(
        compose(compose((0, Fraction(k)), (1, Fraction(0))), (0, Fraction(-k)))
        == (1, Fraction(-2 * k))
        for k in range(50)
    )
    chk.check('conjugating 3x by x+k gives 3x-2k', conjugate)


def main() -> int:
    """Run every finite check."""
    args = evidence_parser(__doc__ or 'Check the block means.').parse_args()
    chk = Checker()
    check_blocks(chk, 5 if args.quick else 8, 3 if args.quick else 4)
    check_unit_interval(chk, args.quick)
    check_elementary(chk)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
