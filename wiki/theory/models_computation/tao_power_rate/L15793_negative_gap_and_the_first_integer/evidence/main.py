"""Check first integer dates, canonical doubling and negative intercepts.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15793_negative_gap_and_the_first_integer/evidence/main.py
from the repository root with Python and the shared tools.
Use --quick for smaller ranges. Finite identities do not prove the limits.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def advance(x: Fraction, steps: int) -> tuple[Fraction, int, int]:
    """Return site, odd count and offset numerator over 2**steps."""
    count = offset = 0
    for i in range(steps):
        if x.numerator % 2:
            x = (3 * x + 1) / 2
            count += 1
            offset = 3 * offset + (1 << i)
        else:
            x = x / 2
    return x, count, offset


def clearing(x: Fraction) -> tuple[int, int]:
    """Count individual shortcuts until the denominator is one."""
    time = 0
    while x.denominator != 1:
        x, _, _ = advance(x, 1)
        time += 1
    return time, x.numerator


def grids(checker: Checker, depth: int) -> None:
    """Compare direct shortcuts with one update per remaining power."""
    cases = matches = 0
    shifts = set()
    residues = set()
    for s in range(1, depth + 1):
        modulus = 3**s
        units = {k for k in range(modulus) if k % 3}
        checker.check(
            f'unit orbit at {s}', {pow(2, j, modulus) for j in range(len(units))} == units
        )
        for k in range(1, 2 * modulus + 1):
            x = Fraction(k, modulus)
            t, w = clearing(x)
            numerator, power = k, modulus
            while power > 1 and numerator % 3 == 0:
                numerator //= 3
                power //= 3
            if power == 1:
                if (t, w) != (0, numerator):
                    raise ArithmeticError(f'initial integer at {s}, {k}')
                continue

            h = 0
            while numerator % 2 == 0:
                numerator //= 2
                h += 1
            while power > 3:
                power //= 3
                numerator += power
                gap = (numerator & -numerator).bit_length() - 1
                h += gap
                numerator >>= gap
            if numerator % 3 == 0 or (t, 2 * w) != (h + 1, numerator + 1):
                raise ArithmeticError(f'clearing at {s}, {k}')
            residues.add(w % 6)
            cases += 1

            if k % 2 == 0 or k % 3 == 0:
                continue
            lift = (2 * k) % modulus
            if lift % 2 == 0:
                lift += modulus
            shifts.add((2 * k - lift) // modulus)
            if (lift - modulus - 2 * (k - modulus)) % (2 * modulus):
                raise ArithmeticError(f'doubling at {s}, {k}')
            y = Fraction(lift, modulus)
            m = s - 1
            if advance(2 * x, m)[:2] == advance(y, m)[:2]:
                if clearing(y) != (t + 1, w):
                    raise ArithmeticError(f'counted agreement at {s}, {k}')
                matches += 1
    checker.check('nonintegral grid count', cases == 3 ** (depth + 1) - 3 - 2 * depth)
    checker.check('all three shifts', shifts == {-1, 1, 3})
    checker.check('both parities and both allowed classes', residues == {0, 1, 3, 4})
    checker.check('agreements before clearing', matches == {5: 10, 7: 381}[depth])
    print(f'{cases} nonintegral inputs, {matches} early agreements')


def inverse(checker: Checker, n: int) -> None:
    """Read every inverse word from two roots, then follow three affine rows."""
    rows = ((0, Fraction(-1)), (-1, Fraction(1, 3)), (1, Fraction(-2)))
    total = positive = losses = 0
    for v in (1, 5):
        residues = set()
        for bits in product((0, 1), repeat=n):
            u = Fraction(v)
            for bit in bits:
                u = (2 * u - 1) / 3 if bit else 2 * u
            residues.add(u.numerator * pow(u.denominator, -1, 2**n) % 2**n)
            root, j, offset = advance(u, n)
            suffix = sum(
                bit * 3 ** sum(bits[:i]) * 2 ** (n - i - 1)
                for i, bit in enumerate(bits)
            )
            if (root, j, offset) != (v, sum(bits), suffix):
                raise ArithmeticError(f'inverse word at {v}, {bits}')
            if (u > 0) != (suffix < v * 2**n):
                raise ArithmeticError(f'positivity at {v}, {bits}')
            for a, shift in rows:
                x, count, moved = advance(Fraction(3) ** a * u + shift, n)
                d = j - a - count
                if d <= 0:
                    continue
                total += 1
                intercept = (offset - 3**d * (moved + 3**count * shift)) / 2**n
                if v != 3**d * x + intercept:
                    raise ArithmeticError(f'ordered intercept at {v}, {bits}, {a}')
                if x <= 0 or intercept.denominator != 1:
                    continue
                positive += 1
                k = v - intercept.numerator
                power = 3**d
                while k % 3 == 0 and power > 1:
                    k //= 3
                    power //= 3
                if (k, power) != (x.numerator, x.denominator):
                    raise ArithmeticError(f'denominator at {v}, {bits}, {a}')
                losses += power < 3**d
        checker.check(f'complete residue system from {v}', len(residues) == 2**n)
    expected = {6: (146, 117, 60), 9: (1094, 943, 485)}
    checker.check('negative gaps and denominator losses', (total, positive, losses) == expected[n])
    print(
        f'{total} negative gaps, {positive} positive sites with integral intercept, '
        f'{losses} denominator losses'
    )


def main() -> int:
    """Run the selected grid and word checks."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    grids(checker, 5 if args.quick else 7)
    inverse(checker, 6 if args.quick else 9)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
