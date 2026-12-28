"""Check the finite steps behind the failure of hyperbolicity.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14685_coalescence_metric_is_not_hyperbolic/evidence/main.py
With --quick the ranges are smaller.

A state (a, I) stands for the two starts u and 3^a u + I, with integers
a >= 0 and I. The checks use exact arithmetic, and square roots are
replaced by rational upper and lower bounds. They are:

- the contraction of the square root of |I| / (1 + 3^a) in one fair step,
  on a grid of states and at intercepts of up to 120 digits;
- that the mean count gap from (N, I) is exactly N through date N;
- the quotient states of the six pairs among id, 3^(2N) x, 3^N x and
  3^N x + k, and the bound of their normalized intercepts by |k|;
- the numerical constants 17 and 12;
- for all elements of word length at most 8 (6 with --quick) in x + 1 and
  3x, the bound of the intercept by l 3^l, and the word lengths of the
  translations by powers of two that occur.

Last, the program prints seeded estimates of the mean count gap at a late
date for the pairs that enter the four-point estimate. No check reads
these estimates.
"""

from __future__ import annotations

import random
from fractions import Fraction
from functools import cache
from math import isqrt

from tools import Checker, evidence_parser

State = tuple[int, int]
Element = tuple[int, Fraction]

# the roots reach 10^60 and the comparison is tight in its leading terms
SCALE = 10**80


def root_up(x: Fraction) -> Fraction:
    """Return a rational upper bound of the square root of x >= 0."""
    scaled = x * SCALE * SCALE
    ceiling = -(-scaled.numerator // scaled.denominator)
    return Fraction(isqrt(ceiling) + 1, SCALE)


def root_down(x: Fraction) -> Fraction:
    """Return a rational lower bound of the square root of x >= 0."""
    scaled = x * SCALE * SCALE
    return Fraction(isqrt(scaled.numerator // scaled.denominator), SCALE)


def successors(state: State) -> tuple[State, State]:
    """Return the two states that one fair step produces."""
    a, i = state
    if i % 2 == 0:
        return ((a, i // 2), (a, (3 * i + 1 - 3**a) // 2))
    if a >= 1:
        return ((a + 1, (3 * i + 1) // 2), (a - 1, (i - 3 ** (a - 1)) // 2))
    return ((1, (3 * i + 1) // 2), (1, (1 - 3 * i) // 2))


@cache
def gap_sum(state: State, m: int) -> int:
    """Sum the absolute count gap at date m over the residues modulo 2^m."""
    if state == (0, 0):
        return 0
    if m == 0:
        return state[0]
    first, second = successors(state)
    return gap_sum(first, m - 1) + gap_sum(second, m - 1)


def square(state: State) -> Fraction:
    """Return the normalized intercept |I| / (1 + 3^a)."""
    return Fraction(abs(state[1]), 1 + 3 ** state[0])


def check_contraction(chk: Checker, quick: bool) -> None:
    """Check the one-step contraction with certified square roots."""
    kappa = (1 + root_down(Fraction(3))) / (2 * root_up(Fraction(2)))
    above = (1 + root_up(Fraction(3))) / (2 * root_down(Fraction(2)))
    chk.check('the contraction factor is below one', above < 1)
    slack = root_down(Fraction(1, 2))
    span = 200 if quick else 1500
    grid = [(a, i) for a in range(8) for i in range(-span, span + 1)]
    rng = random.Random(7)
    grid += [
        (rng.randrange(60), rng.randrange(-(10**digits), 10**digits))
        for digits in range(5, 121, 5)
        for _ in range(40)
    ]
    ok = True
    for state in grid:
        if state == (0, 0):
            continue
        mean = sum(root_up(square(z)) for z in successors(state)) / 2
        ok = ok and mean <= kappa * root_down(square(state)) + slack
    chk.check('the normalized intercept contracts in one fair step', ok)


def check_mean_gap(chk: Checker, top: int) -> None:
    """Check that the mean count gap from (N, I) stays N through date N."""
    ok = True
    for n in range(1, top + 1):
        for i in (0, 1, -1, 2, 7, -12, 100, -(3**n) * 5, 3**n * 8):
            for m in range(n + 1):
                ok = ok and gap_sum((n, i), m) == n * 2**m
    chk.check('the mean gap from (N, I) equals N through date N', ok)
    late = all(gap_sum((n, 7), n + 4) > n * 2 ** (n + 4) for n in range(1, 5))
    chk.check('after a tie is possible the mean gap can exceed N', late)


def quotient(g: State, h: State) -> State:
    """Return h after the inverse of g, for deg g <= deg h."""
    gap = h[0] - g[0]
    return (gap, h[1] - 3**gap * g[1])


def check_four_maps(chk: Checker) -> None:
    """Check the six quotient states and the bound of their intercepts."""
    states, bounded = True, True
    for n in range(1, 25):
        for k in (0, 1, -1, 5, -64, 999, 2**40 + 1):
            p, q, x, y = (0, 0), (2 * n, 0), (n, 0), (n, k)
            states = states and quotient(p, q) == (2 * n, 0)
            states = states and quotient(x, y) == (0, k)
            states = states and quotient(p, x) == quotient(x, q) == (n, 0)
            states = states and quotient(p, y) == (n, k)
            states = states and quotient(y, q) == (n, -(3**n) * k)
            bounded = bounded and all(
                square(z) <= abs(k) for z in ((n, 0), (n, k), (n, -(3**n) * k))
            )
    chk.check('the six pairs have the stated quotient states', states)
    chk.check('the normalized intercepts are at most |k|', bounded)
    # ln 2 = sum 1/(j 2^j), with a tail below 2^-39 after 39 terms
    low = sum(Fraction(1, j * 2**j) for j in range(1, 40))
    high = low + Fraction(1, 2**39)
    constant = 1 / low + 4 * (2 + root_up(Fraction(3)))
    chk.check('1/ln 2 + 4(2 + sqrt 3) is at most 17', constant <= 17)
    chk.check('17 ln 2 is at most 12', 17 * high <= 12)


def check_words(chk: Checker, radius: int) -> None:
    """Check the intercept bound on the ball of the word metric."""
    lengths: dict[Element, int] = {(0, Fraction(0)): 0}
    layer: list[Element] = [(0, Fraction(0))]
    for length in range(1, radius + 1):
        following: list[Element] = []
        for c, r in layer:
            shift = Fraction(3) ** c
            for g in ((c, r + shift), (c, r - shift), (c + 1, r), (c - 1, r)):
                if g not in lengths:
                    lengths[g] = length
                    following.append(g)
        layer = following
    ok = all(abs(r) <= n * 3**n for (_, r), n in lengths.items())
    chk.check(f'intercepts of words of length n <= {radius} are at most n 3^n', ok)
    found = {
        n: lengths[(0, Fraction(2**n))]
        for n in range(1, 12)
        if (0, Fraction(2**n)) in lengths
    }
    chk.check(
        'translations by 2^n have word length above n/3',
        len(found) >= 3 and all(3 * length > n for n, length in found.items()),
    )
    print(f'  {len(lengths)} elements; word lengths of x + 2^n by n: {found}')


def observe(quick: bool) -> None:
    """Print seeded estimates for the four-point configuration."""
    rng = random.Random(20261224)
    n, runs, steps = (60, 60, 1000) if quick else (60, 300, 4000)
    k = rng.getrandbits(160) | 1 | 1 << 159
    print(f'  observations, N={n}, odd k of 160 bits, date {steps}, {runs} runs:')
    for name, start in (
        ('(0, k)', (0, k)),
        ('(N, k)', (n, k)),
        ('(N, -3^N k)', (n, -(3**n) * k)),
        ('(N, 0)', (n, 0)),
    ):
        gaps = []
        for _ in range(runs):
            state = start
            for _ in range(steps):
                if state == (0, 0):
                    break
                state = successors(state)[rng.getrandbits(1)]
            gaps.append(state[0])
        mean = sum(gaps) / runs
        error = (sum((g - mean) ** 2 for g in gaps) / runs / runs) ** 0.5
        print(
            f'    {name}: mean gap minus degree {mean - start[0]:.1f}'
            f' (standard error {error:.1f})'
        )


def main() -> int:
    """Run every finite check, then print the observations."""
    args = evidence_parser(__doc__ or 'Check the four-point steps.').parse_args()
    chk = Checker()
    check_contraction(chk, args.quick)
    check_mean_gap(chk, 9 if args.quick else 13)
    check_four_maps(chk)
    check_words(chk, 6 if args.quick else 8)
    observe(args.quick)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
