"""Test continuation observations, replacement ties, and finite entropy equality.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16037_entropy_at_the_height_bound/evidence/main.py
Full mode reaches word length 12, four blocks, and modulus eight.
Add --quick for seven, three, and four. Both take a few seconds
or less using integers and the repository evidence helpers.
These tests establish no asymptotic separation or entropy rate.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from itertools import combinations, product
from math import gcd, prod

from tools import Checker, evidence_parser


def word(x: int, length: int) -> tuple[int, int, int]:
    """Read the odd count, numerator, and endpoint of a shortcut word."""
    count = numerator = 0
    for j in range(length):
        if x % 2:
            count += 1
            numerator = 3 * numerator + (1 << j)
            x = (3 * x + 1) // 2
        else:
            x //= 2
    return count, numerator, x


def observations(m: int) -> bool:
    """Decode three binary observations of an inner ternary residue."""
    for x in range(1, 2**m + 1):
        count, numerator, y = word(x, m)
        modulus = 3**count
        if y << m != x * modulus + numerator or y >= 2 * modulus:
            return False
        inner = numerator * pow(2, -m, modulus) % modulus
        for b in (1, 4, m - 1):
            odds, carry, _ = word(y, b)
            start = -carry * pow(3, -odds, 2**b) % 2**b
            recovered = (start - y // modulus * modulus) % 2**b
            if recovered != inner % 2**b:
                return False
    return True


def schedules(blocks: int) -> tuple[int, int] | None:
    """Check divisibilities and multiplicities and count seven-bit ambiguities."""
    m = 2 + 3 * blocks
    total = ties = 0
    for counts in product((1, 2), repeat=blocks):
        modulus = 3 ** (2 + sum(counts))
        unit = pow(2, -m, modulus)
        prefix = 5 * 3 ** sum(counts)
        base = prefix * unit % modulus
        for active in combinations(range(blocks), 2):
            inner_counts: Counter[int] = Counter()
            observed: dict[int, set[int]] = defaultdict(set)
            choices = [range(8) if i in active else (0,) for i in range(blocks)]
            for digits in product(*choices):
                # Compose the numerator from the initial word 11, in time order.
                p = 5
                for i in reversed(range(blocks)):
                    p = p * 3 ** counts[i] + (digits[i] << (m - 3 * (i + 1)))
                inner = p * unit % modulus
                if counts == (1, 1, 1, 1) and active == (0, 1):
                    if digits == (0, 0, 0, 0) and inner != 648:
                        return None
                    if digits == (2, 7, 0, 0) and inner != 136:
                        return None
                inner_counts[inner] += 1
                observed[inner % 128].add(inner)
                # Clear successive binary denominators from the other end.
                difference = inner - base
                trits = 1
                for i, z in enumerate(digits):
                    if i not in active and difference % (trits * 3 ** counts[i]):
                        return None
                    difference = 8 * difference - trits * z
                    trits *= 3 ** counts[i]
                if difference % modulus:
                    return None
                total += 1
            bound = prod(1 + 7 // 3 ** counts[i] for i in active)
            if max(inner_counts.values()) > bound:
                return None
            ties += any(len(group) > 1 for group in observed.values())
    return total, ties


def shifts(modulus: int) -> bool:
    """Compare entropy gains exactly for a uniform set mixed with a translate."""
    for mask in range(1, 1 << modulus):
        support = {i for i in range(modulus) if mask & (1 << i)}
        for shift in range(1, modulus):
            moved = {(i - shift) % modulus for i in support}
            counts = Counter(support) + Counter(moved)
            value = prod(m**m for m in counts.values())
            target = 2 ** (2 * len(support))
            if value > target or (value == target) != (moved == support):
                return False
            if value == target and len(support) < modulus // gcd(shift, modulus):
                return False
    return True


def main() -> int:
    """Run the three finite comparisons."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    size = 7 if args.quick else 12
    blocks = 3 if args.quick else 4
    modulus = 4 if args.quick else 8
    check.check(f'continuation at word length {size}', observations(size))
    actual = schedules(blocks)
    expected = (1536, 21) if args.quick else (6144, 83)
    check.check(f'{blocks} blocks, lists and ties {actual}', actual == expected)
    check.check(f'entropy equality modulo {modulus}', shifts(modulus))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
