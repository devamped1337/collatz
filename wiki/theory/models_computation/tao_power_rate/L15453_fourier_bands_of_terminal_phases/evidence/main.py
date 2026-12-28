"""Check the count shifts in the band expansion and the contact kernels.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15453_fourier_bands_of_terminal_phases/evidence/main.py
Add --quick for a smaller prime and fewer Taylor coefficients. Both modes
use only Python and tools with exact integer and fractional arithmetic.
They take a few seconds or less and do not verify a limiting spectrum.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import comb, factorial

from tools import Checker, evidence_parser


def count(x: int, steps: int) -> int:
    """Compute twice the odd count minus the length."""
    q = 0
    for _ in range(steps):
        if x % 2:
            x = (3 * x + 1) // 2
            q += 1
        else:
            x //= 2
            q -= 1
    return q


def band(prime: int, i: int, j: int, check: Checker) -> None:
    """Expand the Fourier product in powers of a primitive root."""
    rows = range(prime)
    shift = 3
    q = [count(prime + x, 9) for x in rows]
    f = [x % 7 - 3 for x in rows]
    g = [(x * x) % 11 - 4 for x in rows]
    weight = [1 + (r * 5) % 7 for r in rows]
    coefficients = [0] * prime
    for x, y, k, r in product(rows, repeat=4):
        left = -k * (x + shift * q[x]) + i * k * shift * q[x]
        right = -k * (y + shift * q[y]) + j * k * shift * q[y]
        mode = (left - right - k * r * shift) % prime
        coefficients[mode] += f[x] * g[y] * weight[r]
    # All nonconstant coefficients must cancel against the same constant.
    unfolded = 0
    for x, p in product(rows, repeat=2):
        y = (x + p * shift) % prime
        r = (p + q[y] - q[x] + i * q[x] - j * q[y]) % prime
        unfolded += f[x] * g[y] * weight[r]
    check.check(
        f'Fourier product and unfolding agree at ({i},{j})',
        len(set(coefficients[1:])) == 1
        and coefficients[0] - coefficients[1] == prime * unfolded,
    )


def contact(n: int, i: int, j: int) -> Fraction:
    """Integrate the order-n Gaussian and cosine moments at contact."""
    # The center and continuation give exp(-(i-j)^2 (2-t) Z).
    # In the cosine integral, the even moments of 2v exp(-v^2) are m!.
    result = Fraction()
    for m in range(n + 1):
        cosine = Fraction((-4 * (i + j) ** 2) ** m * factorial(m), factorial(2 * m))
        gaussian = Fraction((-((i - j) ** 2)) ** (n - m), factorial(n - m))
        for power in range(n - m + 1):
            numerator = comb(n - m, power) * (-1) ** power * 2 ** (n - m - power)
            result += cosine * gaussian * Fraction(numerator, 2 * (m + power) + 1)
    return result


def spectrum(n: int, i: int, j: int) -> Fraction:
    """Integrate the claimed density in u from zero to one."""
    # d_m is the coefficient of z^(2m+1) in Dawson's integral.
    result = Fraction()
    d = Fraction(1)
    for m in range(n + 1):
        derivative = (2 * m + 1) * d if i != j else int(m == 0)
        for power in range(n - m + 1):
            k = n - m - power
            constant = Fraction((-2 * (i + j)) ** k, factorial(k))
            slope = Fraction((2 * (i + j) - int(i != j)) ** power, factorial(power))
            result += constant * slope * derivative / (2 * (m + power) + 1)
        d *= Fraction(-2, 2 * m + 3)
    return result


def main() -> int:
    """Compare all four entries and the difference at the origin."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    prime, order = (11, 5) if args.quick else (23, 15)
    print('Prime and expansion order', prime, order)
    for i, j in product(range(2), repeat=2):
        band(prime, i, j, check)
        check.check(
            f'contact and integrated density agree at ({i},{j})',
            all(contact(n, i, j) == spectrum(n, i, j) for n in range(order + 1)),
        )
    difference = [
        contact(n, 0, 0) + contact(n, 1, 1) - 2 * contact(n, 0, 1) for n in range(2)
    ]
    check.check(
        'constant and linear terms of the squared difference', difference == [0, 2]
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
