"""Check the finite spacing argument for positive integer cycles.

Run uv run --no-sync python wiki/theory/g0_cycles/L15927_spacing_at_cycle_crossings/evidence/main.py
from the repository root. Both modes use integers and fractions
and take a few seconds. The tests cover odd starts below 870,
25 incoming gaps, 16 forward steps and the joint classes.
They verify necessary conditions only and do not test closure.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def small(x: int) -> bool:
    """Check a visit to one by date 511."""
    for _ in range(512):
        if x == 1:
            return True
        x = x // 2 if x % 2 == 0 else (3 * x + 1) // 2
    return False


def backward(limit: Fraction) -> set[int]:
    """Lift x and 8x+1 together modulo successive powers of three."""
    # Each row holds the residue, the two affine functions of the
    # quotient and the extremes of all slopes in the original x.
    rows = [(0, 1, 0, 8, 1, Fraction(1), Fraction(9))]
    modulus = 1
    for _ in range(25):
        next_rows = []
        for r, a, b, c, d, low, high in rows:
            for digit in range(3):
                u, v = a * digit + b, c * digit + d
                if u % 3 == 0 or v % 3 == 0:
                    continue
                for e, f in product(range(1, 5), repeat=2):
                    y, rem = divmod((u << e) - 1, 3)
                    z, other = divmod((v << f) - 1, 3)
                    if rem or other:
                        continue
                    left, right = a << e, c << f
                    lo = min(low, Fraction(min(left, right), 3 * modulus))
                    hi = max(high, Fraction(max(left, right), 3 * modulus))
                    if hi <= limit * lo:
                        residue = r + digit * modulus
                        next_rows.append((residue, left, y, right, z, lo, hi))
        rows = next_rows
        modulus *= 3
    # Keep the last unit trit, without imposing a further predecessor.
    return {
        r + digit * modulus
        for r, a, b, c, d, _, _ in rows
        for digit in range(3)
        if (a * digit + b) % 3 and (c * digit + d) % 3
    }


def forward(lower: int, upper: int) -> set[int]:
    """Follow x and 9x+2 with the two bounds scaled by a million."""
    rows = [(0, 1, 0, 9, 2)]
    for i in range(16):
        modulus = 1 << i
        next_rows = []
        for r, a, b, c, d in rows:
            for digit in range(2):
                if i == 0 and digit == 0:
                    continue
                u, v = a * digit + b, c * digit + d
                if (u % 2 and a * 10**6 > upper * modulus) or (
                    v % 2 and c * 10**6 > upper * modulus
                ):
                    continue
                left, y = (3 * a, (3 * u + 1) // 2) if u % 2 else (a, u // 2)
                right, z = (3 * c, (3 * v + 1) // 2) if v % 2 else (c, v // 2)
                if min(left, right) * 10**6 < lower * 2 * modulus:
                    continue
                if (left, y) != (right, z):
                    next_rows.append((r + digit * modulus, left, y, right, z))
        rows = next_rows
    return {r for r, _, _, _, _ in rows}


def combine(trits: set[int], bits: set[int], q: int, r: int) -> list[int]:
    """List the representatives in one joint period from zero."""
    inverse = pow(q, -1, r)
    return sorted(x + q * (((y - x) * inverse) % r) for x in trits for y in bits)


def spans(values: list[int]) -> tuple[int, ...]:
    """Compare the first three cyclic spacings across the seam too."""
    period = (1 << 16) * 3**26
    extended = values + [x + period for x in values[:3]]
    return tuple(
        min(extended[i + step] - x for i, x in enumerate(values))
        for step in (1, 2, 3)
    )


def bounds(checker: Checker) -> None:
    """Verify the cutoffs with the worst possible input in each range."""
    def factor(m: int, depth: int) -> Fraction:
        return (1 + Fraction(2, 9 * m)) / (1 - Fraction(depth, 3 * m))

    checker.check('small minima', all(small(x) for x in range(1, 870, 2)))
    checker.check('initial ratio', Fraction(75, 8) * factor(870, 25) < Fraction(947, 100))
    m = 4 * 10**9
    checker.check('minimum from first residue', 24 * 4379077991 > 25 * m)
    for top, low in [(9375000, 959999), (9015000, 998000)]:
        checker.check(f'inverse ratio at {top}', top * factor(m, 25) < top + 1)
        checker.check(f'forward floor at {low}', low * top * factor(m, 16) < 9 * 10**12)
    checker.check('two sites', 24 * 1014199767426 > 25 * 9 * 10**11)
    checker.check('large excess', 15 * 9 * 10**11 > 1000 * (1071385056 + 2))
    checker.check('three spacings', 30613311072 >= 4383797760 + 119042784)
    checker.check(
        'peak increments', (9 * 4383797760, 9 * 119042784) == (39454179840, 1071385056)
    )


def main() -> int:
    """Run every numerical obligation, including in quick mode."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    bounds(checker)
    trits = backward(Fraction(947, 100))
    projected = {x % 3**25 for x in trits}
    initial = combine(projected, {3}, 3**25, 4)
    checker.check('initial classes', len(initial) == 2326 and initial[0] == 4379077991)

    trits = backward(Fraction(9375001, 10**6))
    bits = forward(959999, 9375001)
    broad = combine(trits, bits, 3**26, 2**16)
    checker.check('broad factors', (len(trits), len(bits)) == (4290, 34))
    checker.check('broad classes', len(broad) == 145860 and broad[0] == 123577226471)
    checker.check('second representative', broad[1] >= 1014199767426)
    checker.check('broad spans', spans(broad) == (57106944, 4383797760, 30613311072))

    trits = backward(Fraction(9015001, 10**6))
    bits = forward(998000, 9015001)
    narrow = combine(trits, bits, 3**26, 2**16)
    checker.check('narrow classes', len(narrow) == 91052)
    checker.check('narrow spacing', spans(narrow)[0] == 119042784)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
