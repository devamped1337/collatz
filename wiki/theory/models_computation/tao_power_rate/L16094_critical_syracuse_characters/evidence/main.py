"""Check both phase swaps and both reversals in the critical estimate.

From the repository root run uv run --no-sync python
wiki/theory/models_computation/tao_power_rate/L16094_critical_syracuse_characters/evidence/main.py
with optional --quick. Both integer checks take a few seconds or less.
They test finite identities, not the probability bounds or their rates.
"""

from __future__ import annotations

from itertools import accumulate, product

from tools import Checker, evidence_parser


def offset(mask: int, modulus: int) -> int:
    """Use the trit corresponding to each one from the left."""
    total = 0
    weight = 1
    while mask:
        first = mask & -mask
        total += weight * pow(2, -first.bit_length(), modulus)
        mask -= first
        weight *= 3
    return total % modulus


def swaps(length: int) -> tuple[int, int, int] | None:
    """Change the word itself and compare its phase with each prediction."""
    words = bit_swaps = gap_swaps = 0
    for word in range(1 << (length - 1), 1 << length):
        n = word.bit_count()
        modulus = 3**n
        base = offset(word, modulus)
        words += 1
        for k in range(length - 1, 1, -2):
            b = (word >> k).bit_count()
            phase = 3 ** (n - b) * pow(2, -k, modulus)
            pair = word >> (k - 2) & 3
            if pair in (1, 2):
                changed = offset(word ^ (3 << (k - 2)), modulus)
                sign = 1 if pair == 2 else -1
                prediction = sign * 3 ** (n - b - 1) * pow(2, -k, modulus)
                if (changed - base - prediction) % modulus:
                    return None
                bit_swaps += 1

            a = (n - b) % 2
            end = k - a
            if k < 6 or (a and not word >> (k - 1) & 1):
                continue
            if word >> (end - 4) & 15 != 13:
                continue
            changed = offset(word ^ (3 << (end - 3)), modulus)
            predicted = 3 ** (n - b - a - 2) * pow(2, a + 1 - k, modulus)
            if (changed - base - predicted) % modulus:
                return None
            factor = 2 ** (1 - a) * 3 ** (a + 2)
            if (factor * (changed - base) - 4 * phase) % modulus:
                return None
            gap_swaps += 1
    return words, bit_swaps, gap_swaps


def centered(x: int, modulus: int) -> int:
    """Choose the negative representative at a tie."""
    return (x + modulus // 2) % modulus - modulus // 2


def reverse_counts(tail: tuple[int, ...], binary: bool) -> int:
    """Force a small terminal numerator, then lift each earlier residue directly."""
    counts = (2,) * 24 + tail
    j = len(counts)
    sums = list(accumulate(counts, initial=0))
    w = len(tail)
    tested = 0
    for b in range(tail[-1]) if binary else (1, 2):
        for z in (-2, -1, 1, 2):
            if binary:
                target = z * 3**b
                start = target * pow(3, -sums[j], 4**j)
                reflected = -z * pow(4, 1 - j, 3 ** (2 * w))
            else:
                target = z
                start = z * pow(4, -j, 3 ** (b + sums[j]))
                reflected = -z * pow(3, -b - sums[j], 4**w)
            for u in range(1 if binary else 2, w + 1):
                i = j - u
                d = sums[j] - sums[i]
                if binary:
                    original = centered(start * 3 ** sums[i], 4**i)
                    reverse = centered(reflected * 4 ** (u - 1), 3 ** (d - b))
                    if 3**d * original != target + 4**i * 3**b * reverse:
                        return -1
                else:
                    modulus = 3 ** (b + sums[i])
                    original = centered(start * 4**i, modulus)
                    reverse = centered(reflected * 3**d, 4**u)
                    if 4**u * original != target + modulus * reverse:
                        return -1
                tested += 1
    return tested


def main() -> int:
    """Compare each family to its complete finite range."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    length, w = (9, 3) if args.quick else (13, 5)
    expected = (256, 512, 24) if args.quick else (4096, 12288, 768)
    check.check(
        'bit and gap swaps at every eligible position', swaps(length) == expected
    )
    for binary in (False, True):
        count = sum(
            reverse_counts(tail, binary) for tail in product(range(3), repeat=w)
        )
        expected = 4 * 3**w * (w if binary else 2 * (w - 1))
        check.check(
            f'reverse lifts from binary denominator = {binary}', count == expected
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
