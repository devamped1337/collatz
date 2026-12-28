"""Check digit-change transport for the coprime-power proof.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16123_words_in_coprime_powers/evidence/main.py
Use --quick for shorter rows and two pairs rather than four. Both modes
use only integer arithmetic and the repository evidence helpers, taking
a few seconds or less. The finite cases test the carry and word-index
identities. They cannot test the limiting exceptional proportions, the
Subspace Theorem, or the entropy premise.
"""

from __future__ import annotations

from math import gcd

from tools import Checker, evidence_parser


def digits(x: int, a: int, width: int) -> list[int]:
    """Read the low digits from least to most significant."""
    out = []
    for _ in range(width):
        x, digit = divmod(x, a)
        out.append(digit)
    return out


def marks(x: int, a: int, width: int) -> list[int]:
    """Return signed changes, including the initial digit with its sign."""
    row = digits(x, a, width)
    return [-row[0], *(row[i - 1] - row[i] for i in range(1, width))]


def check_pairs(a: int, b: int, width: int, gap: int) -> bool:
    """Check the integral comparison and intervals between consecutive zeros."""
    power = b**gap
    for x in range(1, a**width):
        left = marks(x, a, 2 * width)
        right = marks(x * power, a, 2 * width)
        z = s = 0
        for i, (u, v) in enumerate(zip(left, right, strict=True)):
            z, rem = divmod(z + v - power * u, a)
            if rem or abs(z) > 1 + power:
                return False
            if z:
                continue
            length = i + 1 - s
            first = sum(left[s + k] * a**k for k in range(length))
            second = sum(right[s + k] * a**k for k in range(length))
            if second != power * first:
                return False
            if any(left[s : i + 1]) or any(right[s : i + 1]):
                if not (0 < abs(second) < a**length and a**length > power):
                    return False
                if not (left[i] or right[i]):
                    return False
            s = i + 1
    return True


def check_mismatch(a: int, width: int) -> bool:
    """Check the comparison with lagged mismatches for the whole residue ring."""
    for x in range(a**width):
        row = digits(x, a, width)
        for p in range(1, width):
            different = sum(row[k] != row[k - p] for k in range(p, width))
            shifted = digits((a**p - 1) * x, a, width)
            changes = sum(shifted[k] != shifted[k - 1] for k in range(1, width))
            if changes > 4 * (p + different):
                return False
    return True


def check_cylinders(a: int, b: int, width: int) -> bool:
    """Compare circle cylinders with positions of two-digit words directly."""
    for x in range(a**width):
        for q in (a + 1, a * (a + 1)):
            row = digits(q * x, a, width)
            for s in range(2, width + 1):
                value = q * x % a**s
                if row[s - 1] != row[s - 2] and not (
                    a ** (s - 2) <= value <= a**s - a ** (s - 2)
                ):
                    return False
        for j in range(3):
            row = digits(x * b**j, a, width)
            for s in range(2, width + 1):
                for i in range(min(s - 1, 3)):
                    numerator = (x % a**s) * a**i * b**j % a**s
                    word, remainder = divmod(numerator * a**2, a**s)
                    if word != row[s - i - 1] * a + row[s - i - 2]:
                        return False
                    if (remainder == 0) != (x % a ** (s - i - 2) == 0):
                        return False
    return True


def main() -> int:
    """Run both orientations and include composite bases in full mode."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    cases = (
        [(2, 3, 6), (3, 2, 4)]
        if args.quick
        else [(2, 3, 9), (3, 2, 6), (6, 5, 4), (10, 3, 3)]
    )
    for a, b, width in cases:
        if gcd(a, b) != 1:
            raise ValueError((a, b))
        check.check(f'base {a} lag bounds', check_mismatch(a, width))
        check.check(f'base {a} multiplier {b} arcs', check_cylinders(a, b, width))
        for gap in range(1, 3 if args.quick else 6):
            check.check(
                f'base {a} multiplier {b} gap {gap}',
                check_pairs(a, b, width, gap),
            )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
