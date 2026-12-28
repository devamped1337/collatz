"""Check finite identities for the difference of two phase laws.

From the repository root run uv run --no-sync python on this file.
The full run checks cutoffs through 32, and --quick through 5.
Both take a few seconds or less. Integer sums on four points check
polarization, reflection, and Fejer weights. Fractions check the
lower constant. No limiting hypothesis or conclusion is tested.
"""

from __future__ import annotations

from fractions import Fraction
from math import factorial

from tools import Checker, evidence_parser

COS = (1, 0, -1, 0)
SIN = (0, 1, 0, -1)


def transform(row: tuple[int, ...], k: int) -> tuple[int, int]:
    """Real and imaginary parts at frequency k on the quarter circle grid."""
    return (
        sum(h * COS[-k * x % 4] for x, h in enumerate(row)),
        sum(h * SIN[-k * x % 4] for x, h in enumerate(row)),
    )


def square(row: tuple[int, ...], k: int) -> int:
    """Return the squared modulus of a Fourier coefficient."""
    a, b = transform(row, k)
    return a * a + b * b


def grid(check: Checker, last: int) -> None:
    """Compare the frequency and space sums, including the zero term."""
    a = (3, 1, 0, 2)
    b = (0, 2, 1, 1)
    union = tuple(x + y for x, y in zip(a, b, strict=True))
    nu = tuple(sum(a[(z + y) % 4] * b[y] for y in range(4)) for z in range(4))
    check.check('difference mass', sum(nu) == sum(a) * sum(b))
    check.check('reflection affects the row', nu[1] != nu[3])

    for k in range(-last, last + 1):
        u, v = transform(a, k)
        s, t = transform(b, k)
        c, d = transform(nu, k)
        check.check(
            f'reflected product at {k}', (c, d) == (u * s + v * t, v * s - u * t)
        )
        check.check(
            f'polarization at {k}',
            square(union, k) - square(a, k) - square(b, k) == 2 * c,
        )

    def term(k: int, r: int) -> int:
        u, v = transform(nu, k)
        return u * COS[k * r % 4] - v * SIN[k * r % 4]

    for n in range(1, last + 1):
        # All three expressions retain the common factor n.
        for r in range(4):
            sharp = sum(sum(term(k, r) for k in range(-m, m + 1)) for m in range(n))
            weighted = sum((n - abs(k)) * term(k, r) for k in range(-n, n + 1))
            direct = sum(
                h * COS[(r - z) * (i - j) % 4]
                for z, h in enumerate(nu)
                for i in range(n)
                for j in range(n)
            )
            check.check(f'kernel {n} at {r}/4', sharp == weighted == direct >= 0)

    # At heights one and four use the upper scale on both frequency lists.
    for slope in (1, 3, 5):
        sums = []
        for scale, cutoff in ((1, 2), (2, 16)):
            total = 0
            for k in range(-cutoff, cutoff + 1):
                if k == 0:
                    continue
                w = scale * abs((slope * k + 5) % 11 - 5)
                weight = 2 * (w <= scale) - (w * 2 <= 7 * scale)
                total += weight * transform(nu, k)[0]
            sums.append(total)
        shell = 0
        for k in range(3, 17):
            residue = slope * k % 11
            dist = min(residue, 11 - residue)
            if dist <= 3:
                shell += (1 if dist <= 1 else -1) * (
                    square(union, k) - square(a, k) - square(b, k)
                )
        check.check(f'signed shell at {slope}/11', sums[1] - sums[0] == shell)


def constant(check: Checker) -> None:
    """Bound the ratio in (4) by finite Taylor and geometric sums."""
    lower = sum(Fraction(1, (2 * k + 1) * factorial(k)) for k in range(4))
    upper = sum(Fraction(1, factorial(k)) for k in range(4))
    upper += Fraction(1, factorial(4)) / (1 - Fraction(1, 5))
    check.check('upper comparison for exp(1)', upper < Fraction(11, 4))
    value = lower / Fraction(11, 4)
    check.check('lower comparison for Dawson at one', value == Fraction(204, 385))

    # Coefficients in increasing degree for x^4 (1-x)^4 divided by 1+x^2.
    poly = (4, 0, -4, 0, 5, -4, 1)
    product = [0] * 9
    for i, h in enumerate(poly):
        product[i] += h
        product[i + 2] += h
    product[0] -= 4
    check.check('polynomial with remainder', product == [0, 0, 0, 0, 1, -4, 6, -4, 1])
    bound = sum(Fraction(h, i + 1) for i, h in enumerate(poly))
    check.check('upper comparison for pi', bound == Fraction(22, 7))
    check.check(
        'squared lower comparison', 16 * value**2 / bound**3 > Fraction(19, 50) ** 2
    )


def main() -> int:
    """Run both finite checks."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    grid(check, 5 if args.quick else 32)
    constant(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
