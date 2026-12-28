"""Check signed walk cells, padded words, and denominator identities for L15885.

Run from the root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15885_odd_residues_and_simultaneous_denominators/evidence/main.py
Standard library and tools, exact integers, a few seconds in either mode.
Finite words and the cycle of one do not test the asymptotic comparison or
the counts conditional on an extra positive integer cycle.
"""

from collections import Counter
from itertools import product
from math import comb, gcd

from tools import Checker, evidence_parser


def reflected(steps, height):
    """Return the number in the difference of adjacent binomial cells."""
    up = (steps + height) // 2
    return comb(steps, up) - comb(steps, up + 1)


def walk_cells(depth, check):
    cells = mixed = 0
    for size in range(1, depth + 1):
        arrivals = Counter()
        for word in product((0, 1), repeat=size):
            height = low = 0
            for bit in word:
                height += 2 * bit - 1
                low = min(low, height)
            arrivals[height, -low, word[-1]] += 1
            if size >= 4 and word[-4:] == (0, 1, 0, 0):
                # Swap the two mixed bits, keeping the two trailing zeros.
                other = word[:-4] + (1, 0, 0, 0)
                check.check(
                    f'padded minimum at {word}',
                    low == min(2 * sum(other[:j]) - j for j in range(size + 1)),
                )
                mixed += 1
        for s, b in {(s, b) for s, b, _ in arrivals}:
            j = s + 2 * b
            down, up = arrivals[s, b, 0], arrivals[s, b, 1]
            check.check(f'reflection at {size, s, b}', down + up == reflected(size, j))
            if s > -b:
                check.check(
                    f'signed arrivals at {size, s, b}',
                    up == reflected(size - 1, j - 1)
                    and down == reflected(size - 1, j + 1),
                )
                cells += 1
    return cells, mixed


def record_arcs(depth, check):
    """Read periodic words at every rotation and compare record successors."""
    words = 0
    for size in range(1, depth + 1):
        for word in product((-1, 1), repeat=size):
            gain = sum(word)
            if gain <= 0:
                continue
            successors = []
            for i in range(size):
                suffix = 0
                for j in range(1, size + 1):
                    suffix += word[i - j]
                    if suffix <= 0:
                        break
                else:
                    successors.append(i)
            check.check(f'record count at {word}', len(successors) == gain)
            for i, j in zip(successors, successors[1:]):
                check.check(f'positive arc at {word, i, j}', sum(word[i:j]) > 0)
            if successors:
                start, end = successors[-1], successors[0]
                check.check(
                    f'closing arc at {word}', sum(word[start:] + word[:end]) > 0
                )
            words += 1
    return words


def denominator_tests(limit, check):
    """Close finite paths at one after appending one through four full laps."""
    full = reduced = 0
    for start in range(3, limit + 1):
        x = start
        bits = []
        for _ in range(500):
            if x == 1:
                break
            bits.append(x % 2)
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        check.check(f'visit to one from {start}', x == 1)
        if x != 1:
            continue
        for laps in range(1, 5):
            bits.extend((1, 0))
            length, count = len(bits), sum(bits)
            carry = 0
            for j, bit in enumerate(bits):
                if bit:
                    carry = 3 * carry + 2**j
            denominator = 2**length - 3**count
            label = f'{start}, lap {laps}'
            check.check(
                f'carry at {label}',
                denominator > 0 and carry == 2**length - 3**count * start,
            )
            divisor = gcd(carry, denominator)
            check.check(
                f'cancellation at {label}', divisor == gcd(start - 1, denominator)
            )
            if divisor > 1:
                reduced += 1
                continue
            full += 1
            y = carry
            parities = []
            for _ in bits:
                parities.append(y % 2)
                y = (3 * y + denominator) // 2 if y % 2 else y // 2
                if y == carry:
                    break
            check.check(f'full period at {label}', y == carry and parities == bits)
    return full, reduced


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    depth, cycles, limit = (8, 6, 32) if args.quick else (14, 11, 256)
    cells, mixed = walk_cells(depth, check)
    words = record_arcs(cycles, check)
    full, reduced = denominator_tests(limit, check)
    print(
        'Interior cells, swaps, cyclic words, full, reduced',
        cells,
        mixed,
        words,
        full,
        reduced,
    )
    expected = (70, 31, 49, 105, 15) if args.quick else (308, 2047, 1872, 908, 108)
    check.check('coverage', (cells, mixed, words, full, reduced) == expected)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
