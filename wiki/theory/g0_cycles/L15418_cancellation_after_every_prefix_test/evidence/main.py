"""Recover the joint counts of exterior and gcd by freeing one block.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15418_cancellation_after_every_prefix_test/evidence/main.py
Both modes use exact integers and the repository tools. The full check
takes a few seconds. The quick run keeps the first two rows. These finite
identities do not test an asymptotic rate.
"""

from collections import Counter
from itertools import combinations, product
from math import gcd

from tools import Checker, evidence_parser


def carry(word):
    c = 0
    for i, bit in enumerate(word):
        if bit:
            c = 3 * c + (1 << i)
    return c


def sample(length, weight, start, blocks, marks, failures_expected, check):
    """Compare direct enumeration with inclusion-exclusion on three-bit blocks."""
    label = f'length {length}, weight {weight}'
    end = start + 3 * blocks
    raw = 3**weight - 2**length
    divisors = [d for d in range(raw, 0, -1) if raw % d == 0]
    full = (1 << blocks) - 1
    outside = [set() for _ in range(full)]
    forced = Counter()
    direct = Counter()
    for ones in combinations(range(length), weight):
        word = bytearray(length)
        for i in ones:
            word[i] = 1
        # A failed endpoint or exterior test excludes the entire word.
        failures = 0
        power = 1
        for t, bit in enumerate(word, 1):
            if bit:
                power *= 3
            if power < 1 << t:
                if not start < t < end or (t - start) % 3 == 0:
                    break
                failures |= 1 << ((t - start) // 3)
        else:
            exterior = bytes(word[:start] + word[end:])
            c = sum((1 << i) * 3 ** (weight - j - 1) for j, i in enumerate(ones))
            if failures == 0:
                direct[exterior, gcd(c, raw)] += 1
            if failures == full:
                forced[exterior, c] += 1
            for mask in range(full):
                if mask & failures == mask:
                    missing = full ^ mask
                    i = start + 3 * ((missing & -missing).bit_length() - 1)
                    outside[mask].add((bytes(word[:i]), bytes(word[i + 3 :])))

    # The missing block has a fixed weight but no interior tests.
    table = Counter()
    for block in product((0, 1), repeat=3):
        for d in divisors:
            table[d, sum(block), carry(block) % d] += 1
    counts = Counter()
    for mask, pairs in enumerate(outside):
        sign = (-1) ** mask.bit_count()
        for left, right in pairs:
            k = weight - sum(left) - sum(right)
            exterior = left[:start] + right[len(right) - (length - end) :]
            scale = (1 << len(left)) * 3 ** sum(right)
            base = 3 ** (k + sum(right)) * carry(left) + (
                carry(right) << (len(left) + 3)
            )
            for d in divisors:
                target = -base * pow(scale, -1, d) % d
                counts[exterior, d] += sign * table[d, k, target]
    for (exterior, c), n in forced.items():
        for d in divisors:
            if c % d == 0:
                counts[exterior, d] += (-1) ** blocks * n

    atoms = Counter()
    for exterior in {e for e, _ in counts}:
        for d in divisors:
            atoms[exterior, d] = counts[exterior, d] - sum(
                atoms[exterior, m] for m in divisors if m > d and m % d == 0
            )
    check.check(f'{label} recovers every atom', atoms == direct)
    check.check(
        f'{label} covers the marked words and the final term',
        (direct.total(), forced.total()) == (marks, failures_expected),
    )
    return direct


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    rows = [(15, 10, 3, 3, 476, 12), (17, 11, 1, 4, 961, 0), (18, 12, 3, 4, 2652, 12)]
    for row in rows[:1] if args.quick else rows:
        sample(*row, check)
    counts = sample(12, 8, 0, 2, 85, 20, check)
    suffix = bytes([1, 1, 0, 0, 0, 0])
    check.check(
        'the suffix forces six hidden ones and cancellation by five',
        {d: n for (e, d), n in counts.items() if e == suffix} == {5: 1},
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
