"""Check the arithmetic for L16097 on finite positive integer segments.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16097_irreducible_factor_at_the_dyadic_root/evidence/main.py
Use Python integers and fractions, python-flint, and the repository checker.
Allow a few seconds. Odd starts up to 255 and degrees through 12 (31 and 6
with --quick) stop on repeated inputs. Both modes include the split cubic.
These checks do not cover the analytic estimates or any infinite escape.
"""

from __future__ import annotations

from fractions import Fraction

from flint import fmpz_poly

from tools import Checker, evidence_parser

Q = Fraction(2, 3)


def valuation(value: int, prime: int) -> int:
    """Return the prime valuation of a nonzero integer."""
    if not value:
        raise ValueError('zero in a finite valuation')
    count = 0
    while value % prime == 0:
        count += 1
        value //= prime
    return count


def weight(poly: fmpz_poly) -> Fraction:
    """Exponentiate the weighted minimum to work with exact fractions."""
    return min(
        3 ** valuation(int(c), 3) * Q**i for i, c in enumerate(poly.coeffs()) if c
    )


def evaluate(poly: fmpz_poly) -> Fraction:
    """Evaluate at two thirds by Horner's rule."""
    result = Fraction()
    for c in reversed(poly.coeffs()):
        result = result * Q + int(c)
    return result


def check_segment(x: int, limit: int) -> int:
    """Factor all eligible truncations and check the scaled discriminants."""
    y = x
    sites = {x}
    coefficients = [4 * x + 2]
    even = 0
    for n in range(1, limit + 1):
        even += y % 2 == 0
        y = y // 2 if y % 2 == 0 else (3 * y + 1) // 2
        if y in sites:
            break
        sites.add(y)
        coefficients.append(3**even)
        poly = fmpz_poly(coefficients)
        if evaluate(poly) != Q**n * 3**even * (4 * y + 2):
            raise ArithmeticError(f'evaluation at {x}, {n}')

        content, factors = poly.factor()
        even_factors = [
            f for f, power in factors if f[0] % 2 == 0 for _ in range(power)
        ]
        if content != 1 or len(even_factors) != 1:
            raise ArithmeticError(f'even factor at {x}, {n}')
        root_factor = even_factors[0]
        if valuation(evaluate(root_factor).numerator, 2) != n + 1:
            raise ArithmeticError(f'dyadic valuation at {x}, {n}')
        if n == 3 and x == 213 and root_factor != fmpz_poly([14, 3]):
            raise ArithmeticError('split cubic lost its linear factor')

        product = fmpz_poly([1])
        minimum = Fraction(1)
        for factor, multiplicity in factors:
            if n % 2 and multiplicity != 1:
                raise ArithmeticError(f'repeated factor at {x}, {n}')
            product *= factor**multiplicity
            scale = weight(factor)
            minimum *= scale**multiplicity
            degree = factor.degree()
            disc = abs(
                int(factor.resultant(factor.derivative())) // int(factor[degree])
            )
            if disc * Q ** (degree * (degree - 1)) < scale ** (2 * degree - 2):
                raise ArithmeticError(f'discriminant at {x}, {n}')
        if product != poly or minimum != weight(poly):
            raise ArithmeticError(f'factorization or coefficient minimum at {x}, {n}')
    return len(sites) - 1


def main() -> int:
    """Check the grid, including a reducible example and a repeated orbit."""
    args = evidence_parser(__doc__ or 'Check L16097.').parse_args()
    check = Checker()
    maximum, limit = (31, 6) if args.quick else (255, 12)
    check.check('split cubic', check_segment(213, 3) == 3)
    check.check('stop on first repeat', check_segment(1, limit) == 1)
    counts = [check_segment(x, limit) for x in range(1, maximum + 1, 2)]
    check.check('distinct segments', max(counts) == limit and min(counts) == 1)
    check.check('eligible degrees', sum(counts) == (88 if args.quick else 1477))
    print(f'{sum(counts)} truncations in the grid through degree {limit}')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
