"""Compare the exact balanced window to its expansion and sample two kernels.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15527_positive_weights_on_one_balanced_count/evidence/main.py
Both modes take a few seconds or less using the repository tools.
Use --quick for fewer dates and a shorter quadrature. Window comparisons
are rational. Floating-point tests of the two integrals do not certify
their values. No test verifies a limit or the existence of a second cycle.
"""

from __future__ import annotations

from fractions import Fraction
from math import comb, erfc, exp, log, pi, sqrt

from tools import Checker, evidence_parser


def odd_count(x, n):
    """Count departures on the positive shortcut orbit."""
    count = 0
    for _ in range(n):
        if x % 2:
            count += 1
            x = 3 * x + 1
        x //= 2
    return count


def direct(n, upper, divisor):
    """Sum on D/divisor < x <= upper*D from the original starts."""
    k = n // 2
    lower = 2**n // (3**k * divisor)
    ceiling = upper * 2**n // 3**k
    return sum(
        Fraction(1, x)
        for x in range(lower + 1, ceiling + 1)
        if odd_count(x, n) == k
    )


def expansion(n, upper, divisor, *, shifted=True):
    """Subtract cutoffs inside (4), keeping the active count groups."""
    k = n // 2
    total = Fraction(comb(n, k), 2**n) * sum(
        Fraction(1, y) for y in range(1 // divisor + 1, upper + 1)
    )
    for j in range(n):
        t = n - 1 - j
        # An active binomial argument requires q >= max(0, j-k).
        ceiling = Fraction(upper * 2**j, 3 ** max(0, j - k))
        for y in range(1, int(ceiling + Fraction(1, 2)) + 1):
            q = odd_count(y, j)
            i = k - 1 - q
            if i < 0 or i > t:
                continue
            # Test y and y-1/2 separately against both cutoffs.
            scale = 3**q
            low = 2**j
            high = upper * low
            value = Fraction()
            if low < divisor * y * scale and y * scale <= high:
                value -= Fraction(1, y)
            twice = (2 * y - int(shifted)) * scale
            if y % 3 == 2 and 2 * low < divisor * twice and twice <= 2 * high:
                value += Fraction(6, 2 * y - 1)
            if value:
                level = max(1, (y - 1).bit_length())
                if divisor * scale * 2**level <= low:
                    raise ValueError(f'active group violates (10) at j={j}, y={y}')
                total += Fraction(comb(t, i), 2 ** (t + 1)) * value
    return total


def kernel(t):
    """Evaluate the zeroth kernel by completing the square."""
    return 1 - sqrt(pi / 2) * t * exp(t**2 / 2) * erfc(t / sqrt(2))


def integrals(beta, size):
    """Integrate f'_beta against the two kernels using s=beta*t."""
    a = 2 * log(2) / log(3)
    width = 10 / size
    zeroth = first = 0.0
    for i in range(size + 1):
        s = i * width
        t = s / beta
        factor = 1 if i in (0, size) else 4 if i % 2 else 2
        weight = factor * exp(-(s**2) / 2)
        value = kernel(t)
        zeroth += weight * value
        first += weight * (kernel(t / a) - value) / (a - 1)
    scale = width / 3 * sqrt(2 / pi) * (1 + beta) / beta
    return scale * zeroth, scale * first


def main():
    """Check windows, a half-unit witness, and two integrals at three slopes."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    windows = 0
    for n in range(2, 11 if args.quick else 21, 2):
        for upper in (1, 3):
            for divisor in (1, 3, 27, 729):
                if upper == divisor == 1:
                    continue
                check.check(
                    f'window at n={n}, B={upper}, divisor={divisor}',
                    direct(n, upper, divisor) == expansion(n, upper, divisor),
                )
                windows += 1
    check.check('all prescribed windows', windows == (35 if args.quick else 70))
    check.check(
        'deleting the half unit changes the row at n=6',
        expansion(6, 1, 3, shifted=False) == 1 and direct(6, 1, 3) == Fraction(3, 2),
    )
    for beta in (1 / 2, 2, 16):
        zeroth, first = integrals(beta, 400 if args.quick else 1600)
        target = 1 / (1 + 2 * beta * log(2) / log(3))
        check.check(f'cyclic mass at beta={beta}', abs(zeroth - 1) < 1e-6, str(zeroth))
        check.check(f'first moment at beta={beta}', abs(first - target) < 1e-6, str(first))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
