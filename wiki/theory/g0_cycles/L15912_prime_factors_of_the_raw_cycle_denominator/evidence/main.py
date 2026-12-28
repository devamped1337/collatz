"""Check the prime-factor constants and sample unreduced and reduced laps.

Run uv run --no-sync python wiki/theory/g0_cycles/L15912_prime_factors_of_the_raw_cycle_denominator/evidence/main.py
from the repository root with the shared tools. Allow a second. Quick mode
keeps all the rational enclosures and reduces the binary word range.
"""

from __future__ import annotations

from fractions import Fraction as F
from math import gcd

from tools import Checker, evidence_parser


def series(t: F) -> tuple[F, F]:
    """Bound twice the inverse hyperbolic tangent for 0 <= t <= 1/3."""
    lower = sum(2 * t**j / j for j in range(1, 24, 2))
    return lower, lower + 2 * t**25 / (25 * (1 - t**2))


def log_bounds(n: int) -> tuple[F, F]:
    shift = n.bit_length() - 1
    low, high = series(F(n - 2**shift, n + 2**shift))
    a, b = series(F(1, 3))
    return low + shift * a, high + shift * b


def constants(checker: Checker) -> None:
    _, ln2 = log_bounds(2)
    ln3, _ = log_bounds(3)
    ln5, _ = log_bounds(5)
    shift = F(2, 5)
    checker.check('crossed height coefficient', 2 * log_bounds(6)[1] < 4)
    low, high = log_bounds(26400)
    checker.check('constant branch at 6600', 2 < low + shift and high + shift < 10 * ln3)
    checker.check('place three threshold', 7200 < 6600 * ln3)
    checker.check('prime-power exponent', 14400 * ln2 < 9086 * ln3)
    for k, floor in [(1028, '1.030'), (10946, '1.091'), (2000000, '1.0985')]:
        loss = (53 * ln2 + F(79, 19) * log_bounds(k)[1]) / k
        checker.check(f'real remainder at {k}', ln3 - loss > F(floor))

    checker.check('first small prime', log_bounds(6_000_000)[1] + shift < 10 * ln5)
    checker.check('exponential bound', log_bounds(3)[0] - ln2 > shift)
    checker.check('cutoff conversion', 2_000_000 * F('4.5') < 5**10)
    checker.check('log five', ln5 > F('1.6'))
    for k, cap, loss in [(2000000, '16.1', '0.010'), (10**7, '18', '0.0025')]:
        checker.check(f'log term at {k}', log_bounds(3 * k)[1] + shift < F(cap))
        checker.check(f'five alone at {k}', 24 * F(cap)**2 * 5 < F(loss) * k * F('1.6'))
    checker.check('odd sum envelope', 24 * 100 * F('4.5') == 2250 * 3 * F('1.6'))
    checker.check('cutoff from seven', log_bounds(7)[1] < 2 and 2250 * 4 < F('0.002') * 7**8)
    checker.check('two remaining margins', F('1.0985') - F('0.010') > F('1.088')
                  and F('1.0985') - F('0.0025') > F('1.095'))
    checker.check('prime sum input', 1 + F(1, 36260) < F('1.001'))
    checker.check('summed constants', 2400 * F('1.001') == F('2402.4')
                  and 2400 * F(5, 4) * F('1.001') == 3003)
    checker.check('cycle factors', F('1.095') * 47**2 > F('2402.4')
                  and F('1.095') * 2195 > 2400)
    for k, p, r, bound in [
        (72_057_431_991, 5700, 2_000_000, 15),
        (4_640_282_259_296_926_456, 45_000_000, 64_000_000_000_000, 32),
    ]:
        checker.check(f'prime example at {k}', (47 * p)**2 < k)
        checker.check(f'radical example at {k}', log_bounds(r)[1] < bound and 2195 * r * bound < k)


def laps(checker: Checker, limit: int) -> None:
    """Start at an odd site. Bit i selects an odd departure at date i."""
    count = 0
    for period in range(3, limit + 1):
        for mask in range(1, 1 << period, 2):
            k = mask.bit_count()
            d = 2**period - 3**k
            if d <= 0:
                continue
            n = 0
            for i in range(period):
                if mask & (1 << i):
                    n = 3 * n + 2**i
            q = d // gcd(d, n)
            x = F(n, d)
            for i in range(period):
                odd = mask >> i & 1
                if x.denominator != q or x.numerator % 2 != odd:
                    raise ArithmeticError((period, mask, i))
                x = (3 * x + 1) / 2 if odd else x / 2
            if x != F(n, d):
                raise ArithmeticError((period, mask))
            count += 1
    checker.check(f'parities, returns, and denominators on {count} positive cuts', count > 0)

    # Repeating (1,1,3) multiplies the raw denominator by 59.
    n = 3**2 + 3 * 2 + 4
    d = 2**5 - 3**3
    doubled = 2**10 - 3**6
    checker.check('cancellation of the new prime', d == 5 and doubled == 59 * d
                  and F(n * (3**3 + 2**5), doubled) == F(19, 5))
    checker.check('repeated factor at the fifth multiple',
                  (2**25 - 3**15) % 25 == 0 and (2**25 - 3**15) % 125 != 0)


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    constants(checker)
    laps(checker, 8 if args.quick else 12)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
