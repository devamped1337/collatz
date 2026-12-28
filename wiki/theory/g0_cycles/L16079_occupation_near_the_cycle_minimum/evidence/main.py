"""Check the explicit fractions and weighted path constants in L16079.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L16079_occupation_near_the_cycle_minimum/evidence/main.py
Use tools, integer interval bounds, and exact fractions. Allow a few seconds.
Both modes certify the numerical inequalities. Test level lists through
length six, four with --quick. No nontrivial positive cycle is known to test.
These checks do not prove the window bounds or the logarithm inputs.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import pairwise, product

from tools import Checker, evidence_parser

S = 2**64
N = 2**24


def log_bounds(a: int, b: int) -> tuple[int, int]:
    """Enclose S times ln(a/b) using 24 terms and a geometric tail."""
    if not b <= a <= 2 * b or b <= 0:
        raise ValueError('Logarithm outside the enclosure range')
    u = a - b
    v = a + b
    total = sum(2 * S * u**j // (j * v**j) for j in range(1, 49, 2))
    return total, total + 25


LN2, LN2_HI = log_bounds(2, 1)
LP, LP_HI = log_bounds(3, 2)
P = LP * S // LN2_HI
P_HI = LP_HI * S // LN2 + 1


def log_upper(value: F) -> F:
    """Bound a positive binary log after removing a power of two."""
    power = value.numerator.bit_length() - value.denominator.bit_length()
    if value < 2**power:
        power -= 1
    _, high = log_bounds(value.numerator, value.denominator << power)
    return power + F(high, LN2)


def explicit(check: Checker) -> None:
    """Evaluate the decreasing bound at the smallest allowed binary length."""
    base = 2**24
    p = F(P_HI, S)
    theta = 1 + F(P, S)
    check.check('window lower limit', (base - 1) * S > 10**7 * (S + P_HI))
    check.check('decreasing spacing error', 2 * 21**6 < 3 * 20**6)
    check.check('spacing margin at ten million', 8 * 10**42 * 2**53 < 2**256)
    check.check('logarithm tail', 2 * S * 9 < 8 * 49 * 3**49)
    for a, exponent, first, second in (
        (53, F(98, 19), F('0.0657'), F('0.0513')),
        (512, F('5.12'), F('0.0664'), F('0.0518')),
    ):
        t = (exponent * base + a + 6) / theta
        check.check('window length', t < 4 * base)
        for sigma, u, target in (
            (1, F('0.102'), first),
            (2, F('0.0424'), second),
        ):
            r = 1 / (1 - u)
            check.check('sum over trims', 1 + 2 * r**2 / (1 - 3 * u) ** 2 < 8)
            cost = sigma * p * t * log_upper(r)
            cost += (t + 1) * target * (1 + F(1, base)) * log_upper(1 / u)
            check.check('strict occupation margin', 4 + 27 + cost < base)


def negative_exp(x: int) -> tuple[int, int]:
    """Enclose S exp(-x/S) by powers of 1-x/(SN) and 1+x/(SN)."""
    if not 0 <= x <= 6 * S:
        raise ValueError('Exponent outside the enclosure range')
    lower = S - (x + N - 1) // N
    reciprocal = S + x // N
    for _ in range(24):
        lower = lower**2 // S
        reciprocal = reciprocal**2 // S
    return lower, S**2 // reciprocal + 1


def weights(phase: int, level: int) -> tuple[int, int]:
    """Enclose the scaled weight at one chosen upper phase endpoint."""
    if not level:
        return S, S
    lo = negative_exp((phase * LN2_HI) // S + 1)[0]
    hi = negative_exp(phase * LN2 // S)[1]
    a = 8 * (2**level - 1)
    b = S * 2**level
    return (
        negative_exp(a * LN2_HI * hi // b + 1)[0],
        negative_exp(a * LN2 * lo // b)[1],
    )


def factor(left: int, right: int) -> int:
    """Bound S log2 of the four-step growth factor on one arc."""
    phases = []
    for j in range(4):
        lap, low = divmod(left + j * P, S)
        high = right + j * P_HI - lap * S
        if high > S or (low < P_HI and high > P):
            return S
        phases.append((high, int(high <= P)))
    if not phases[0][1]:
        return 0

    # Keep the two unnormalized sums on identical scales.
    lo = hi = [2**b for b in range(5)]
    for j in reversed(range(4)):
        phase, bit = phases[j]
        w = [weights(phase, s) for s in range(j + 2)]
        if j == 0:
            numerator = S * lo[0] + w[1][1] * hi[1]
            return S * log_bounds(numerator, S * lo[0])[1] // LN2 + 1
        lo = [sum(lo[s] * w[s][0] for s in range(b + bit + 1)) for b in range(j + 1)]
        hi = [sum(hi[s] * w[s][1] for s in range(b + bit + 1)) for b in range(j + 1)]
    raise ArithmeticError('Empty lookahead')


def average(check: Checker) -> None:
    """Cover the rotation circle, including neighborhoods of every jump."""
    cuts = {S * i // 512 for i in range(513)}
    for j in range(-1, 4):
        for side in (-1, 1):
            cuts.add((-j * P + side * 4096) % S)
    ordered = sorted(cuts)
    total = sum((b - a) * factor(a, b) for a, b in pairwise(ordered))
    bound = F('0.0966')
    check.check('four-step integral', total < S**2 * bound)
    print('Scaled upper integral', total, 'over', S**2)

    ln2 = F(LN2, S)
    for exponent, target in ((F(98, 19), F('0.3343')), (F('5.12'), F('0.3341'))):
        loss = ((1 + F(P, S)) / exponent - bound) / 8
        mean = 1 / (2 * ln2) - loss
        check.check('weighted minimum margin', mean < 3 * ln2 * target)
        check.check(
            'balanced minimum margin', 6 * F(LN2_HI, S) ** 2 * target < F('0.964')
        )


def paths(depth: int, check: Checker) -> int:
    """Enumerate signed level paths between two ordinary endpoints."""
    count = 0
    for bits in product((0, 1), repeat=depth):
        for signs, u in ((1, F('0.102')), (2, F('0.0424'))):
            states = {0: F(1)}
            for i, bit in enumerate(bits):
                remaining = depth - i - 1
                weights_by_end: dict[int, F] = {}
                for start, weight in states.items():
                    lower = 0 if signs == 1 else -remaining
                    for end in range(lower, start + bit + 1):
                        cost = weight if end == 0 else weight * u
                        weights_by_end[end] = weights_by_end.get(end, F(0)) + cost
                states = weights_by_end
            check.check(
                'signed path weight', states[0] <= (1 - u) ** (-signs * sum(bits))
            )
            count += 1
    return count


def main() -> int:
    """Certify both rows and test all binary carry lists at each length."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    explicit(check)
    average(check)
    depth = 4 if args.quick else 6
    count = sum(paths(j, check) for j in range(1, depth + 1))
    check.check('all carry words and both sign choices', count == 4 * (2**depth - 1))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
