"""Check forced words and reconstruction of leading digits.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16059_dimension_of_words_with_small_starts/evidence/main.py
Use all words of length 13 for the final split, or 9 with
--quick. Test two bases on blocks of length 8 or 6 respectively.
The checks use Python integers and fractions and the repository
evidence tools. Expect a few seconds or less. These finite identities
do not test Hausdorff dimensions, prediction rates, or continuation
estimates at growing lengths.
"""

from __future__ import annotations

from bisect import bisect_right
from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def orbit(x: int, length: int) -> list[int]:
    """Return the sites from date zero through the endpoint."""
    sites = [x]
    for _ in range(length):
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        sites.append(x)
    return sites


def representative(bits: tuple[int, ...]) -> int:
    """Solve the affine endpoint congruence for a positive start."""
    offset = count = 0
    for i, bit in enumerate(bits):
        if bit:
            offset = 3 * offset + 2**i
            count += 1
    modulus = 2 ** len(bits)
    return -offset * pow(3**count, -1, modulus) % modulus or modulus


def continuations(check: Checker, m: int, length: int) -> None:
    """Compare all small representatives to the forced continuations."""
    actual = {}
    for bits in product(range(2), repeat=m + length):
        x = representative(bits)
        if x <= 2**m:
            actual[bits] = x
    expected = {}
    for x in range(1, 2**m + 1):
        sites = orbit(x, m + length)
        bits = tuple(t % 2 for t in sites[:-1])
        expected[bits] = x
        check.check(f'prefix {x}', representative(bits[:m]) == x)
        other = (*bits[: m - 1], 1 - bits[m - 1])
        check.check(f'half {x}', abs(representative(other) - x) == 2 ** (m - 1))
    check.check('full set of forced words', actual == expected and len(actual) == 2**m)


def digits(check: Checker, base: int, length: int) -> None:
    """Predict three leading digits from the cell and first crossing."""

    def normalize(value: Fraction) -> Fraction:
        while value < 1:
            value *= base
        while value >= base:
            value /= base
        return value

    cuts = sorted(
        {
            normalize(Fraction(j, 3**i) if base == 2 else Fraction(j * 2**i))
            for j in range(base**2, base**3)
            for i in range(length)
        }
    )
    left = 2 ** (10 * length)
    starts = [*range(left, left + 2**length), left // 3, 3 ** (10 * length) - 1]
    crossed = False
    for x in starts:
        sites = orbit(x, length)
        start = normalize(Fraction(x))
        index = bisect_right(cuts, start) - 1
        right = cuts[index + 1] if index + 1 < len(cuts) else base
        count = 0
        moved = False
        for i, y in enumerate(sites[:-1]):
            shift = Fraction(3**count, 2**i)
            if start * y >= x * shift * right:
                moved = True
            cell = cuts[(index + moved) % len(cuts)]
            prediction = int(normalize(cell * shift) * base**2)
            # Strip low digits by ordinary integer division.
            actual = y
            while actual >= base**3:
                actual //= base
            check.check(f'base {base}, start {x}, date {i}', prediction == actual)
            count += y % 2
        crossed |= moved
    check.check(f'crossing in base {base}', crossed)


def main() -> int:
    """Run the word census and both digit tests."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    m, length = (6, 6) if args.quick else (10, 8)
    continuations(check, m, 3)
    for base in (2, 3):
        digits(check, base, length)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
