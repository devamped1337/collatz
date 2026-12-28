"""Compare exact parity splits and moment polynomials, and sample the transform.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15526_moving_cutoff_for_the_next_parity/evidence/main.py
Both modes take a few seconds or less. Use --quick for smaller ranges.
The two clock substitutions and product quadrature use floating point.
The tests use the repository tools. They do not test any limit law.
"""

from __future__ import annotations

from fractions import Fraction
from math import comb, exp, log, sqrt

from tools import Checker, evidence_parser


def orbit(x, n):
    """Return the count and the next parity."""
    count = 0
    for _ in range(n):
        if x % 2:
            count += 1
            x = 3 * x + 1
        x //= 2
    return count, x % 2


def split(n, bound):
    """Compare the next sign to the initial split (10) for every count."""
    direct = [Fraction() for _ in range(n + 1)]
    terms = [Fraction() for _ in range(n + 1)]
    for x in range(1, bound + 1):
        k, bit = orbit(x, n)
        direct[k] += Fraction(2 * bit - 1, x)
    for y in range(1, 3 * bound + 1):
        q, _ = orbit(y, n)
        if y % 3 == 2:
            terms[q] += Fraction(6, 2 * y - 1)
        if y <= bound:
            terms[q] -= Fraction(1, y)
    for x in range(bound + 1, 2 * bound + 1):
        q, _ = orbit(x, n + 1)
        if q:
            terms[q - 1] -= Fraction(2, x)
    # Convert exact counts into the two upper tails.
    for k in range(n - 1, -1, -1):
        terms[k] += terms[k + 1]
    return direct == terms


def clock_error():
    """Check the threshold after the stop and the change to odd returns."""
    theta = log(3) / log(2)
    c = log(2) - log(3) / 2
    error = 0
    for r in (1 / 2, 61 / 100, 5 / 8, 63 / 100):
        slope = (1 - theta * r) / (1 - theta / 2)
        beta = (r - 1 / 2) / (1 / theta - r)
        error = max(error, abs(slope / (2 * r) - 1 / (1 + 2 * beta / theta)))
        for n in (30, 101, 300):
            for k in range(int(n / theta) + 1):
                log_d = n * log(2) - k * log(3)
                for fraction in (1 / 4, 4 / 5, 1):
                    height = fraction * log_d
                    before = 2 * k - n - (2 * r - 1) * (n - height / c)
                    after = 2 * k - n - 2 * beta * (log_d - height) / log(3)
                    error = max(error, abs(before - slope * after))
    return error


def product_moments(rate, size):
    """Integrate the gamma distribution function against R and |G|."""
    width = 10 / size
    grid = [(i + 0.5) * width for i in range(size)]
    density = [exp(-x * x / 2) for x in grid]
    mass = 0.0
    moments = [0.0] * 4
    for r, radial in zip(grid, density):
        for g, normal in zip(grid, density):
            weight = r * radial * normal
            mass += weight
            limit = r * g / rate
            term = weight * exp(-limit)
            remainder = weight
            for j in range(4):
                remainder -= term
                moments[j] += remainder
                term *= limit / (j + 1)
    return [value / mass for value in moments]


def pairs(depth, check):
    """Use an artificial law whose pair average has a rational square root per pair."""
    law = {Fraction(0): 2, Fraction(49, 625): 3, Fraction(1): 5}
    moments = [
        sum(x**j * weight for x, weight in law.items()) / 10
        for j in range(2 * depth + 1)
    ]
    # The three nonzero square roots are 7/25, 24/25 and 1.
    target = Fraction(326, 625)
    even = [Fraction(1)]
    lower = Fraction()
    rest = Fraction(1)
    for h in range(1, depth + 1):
        even.append(
            sum(
                (-1) ** i * comb(2 * h, i) * moments[i] * moments[2 * h - i]
                for i in range(2 * h + 1)
            )
        )
        loss = sum(
            (-1) ** (j + 1) * comb(h, j) * even[j] for j in range(1, h + 1)
        )
        direct = sum(
            u * v * (1 - (1 - (x - y) ** 2) ** h)
            for x, u in law.items()
            for y, v in law.items()
        ) / 100
        check.check(f'pair polynomial at order {h}', loss == direct)
        step = rest / (4 * h)
        lower += step * loss
        rest -= step
        check.check(f'pair interval at order {h}', lower <= target <= lower + rest)


def main():
    """Check both endpoints, all intermediate counts, and off-center parameters."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    rows = 0
    for n in range(1, 7 if args.quick else 11):
        for bound in sorted({1, 2, 3, 2**n, 2**n - 1, 2 ** (n // 2) + 1}):
            check.check(f'integer split at n={n}, M={bound}', split(n, bound))
            rows += n + 1
    check.check('all specified count rows', rows == (146 if args.quick else 374), str(rows))
    error = clock_error()
    check.check('clock substitutions', error < 1e-10, str(error))
    for rate in (1 / 4, 1, 8):
        sampled = product_moments(rate, 200 if args.quick else 400)
        error = max(abs(v - (1 + rate) ** -j) for j, v in enumerate(sampled, 1))
        check.check(f'product integral at rate {rate}', error < 0.0005, str(error))
    pairs(8 if args.quick else 20, check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
