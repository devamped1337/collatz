"""Check the boundary recurrence and the whole-tile cancellation test.

From the repository root with the repository tools installed, run
uv run --no-sync python wiki/theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/evidence/main.py
Use fractions on all primitive words arising from two through five
tiles of each of five alphabets, or through four tiles with --quick.
Both modes take a few seconds or less. No limiting assertion is tested.
"""

from fractions import Fraction
from itertools import product
from math import gcd

from tools import Checker, evidence_parser

# Base, then (primitive tilings, tilings without cancellation) by mode.
CASES = (
    ('0', (20, 20), (50, 50)),
    ('1', (20, 20), (50, 50)),
    ('01', (95, 59), (315, 179)),
    ('101', (92, 85), (327, 285)),
    ('0011', (102, 98), (337, 323)),
)


def point(word):
    carry = sum(
        2**i * 3 ** word[i + 1 :].count('1') for i, bit in enumerate(word) if bit == '1'
    )
    return Fraction(carry, 2 ** len(word) - 3 ** word.count('1'))


def boundaries(word, tiles):
    """Follow the actual orbit and check the first return."""
    start = point(word)
    a, b = start.numerator, start.denominator
    if gcd(b, 6) != 1:
        raise ArithmeticError(word)
    states = []
    i = 0
    for tile in tiles:
        states.append(Fraction(a, b))
        for bit in tile:
            if a % 2 != int(bit) or gcd(a, b) != 1:
                raise ArithmeticError((word, i, a, b))
            a = (3 * a + b) // 2 if bit == '1' else a // 2
            i += 1
            if (a == start.numerator) != (i == len(word)):
                raise ArithmeticError((word, i))
    return states


def interval_test(base, tiles, states):
    """Compare each oriented composition to its endpoints and its forward word."""
    center = point(base)
    inverse = 3 ** base.count('1') > 2 ** len(base)
    if not inverse:
        tiles = tiles[::-1]
        states = states[:1] + states[:0:-1]

    maps = []
    for tile in tiles:
        slope, offset = Fraction(1), center
        for bit in tile:
            multiplier = 3 if bit == '1' else 1
            slope = multiplier * slope / 2
            offset = (multiplier * offset + int(bit)) / 2
        offset -= center
        if inverse:
            slope, offset = 1 / slope, -offset / slope
        maps.append((slope, offset))

    clear = True
    size = len(tiles)
    for start in range(size):
        slope, offset = Fraction(1), Fraction(0)
        segment = ''
        defect = False
        for step in range(size):
            i = (start + step) % size
            segment = segment + tiles[i] if inverse else tiles[i] + segment
            defect |= tiles[i] != base
            v, c = maps[i]
            offset += slope * c
            slope *= v
            if states[start] - center != offset + slope * (
                states[(i + 1) % size] - center
            ):
                raise ArithmeticError((base, tiles, start, step))
            power = segment == base * (len(segment) // len(base))
            if (offset == 0) != power:
                raise ArithmeticError((base, segment, offset))
            if defect and offset == 0:
                clear = False
    return clear


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    limit = 4 if args.quick else 5
    for base, quick, full in CASES:
        alphabet = tuple(dict.fromkeys([base, '0', '1']))
        total = clear = 0
        for size in range(2, limit + 1):
            for tiles in product(alphabet, repeat=size):
                word = ''.join(tiles)
                if (word + word).index(word, 1) != len(word):
                    continue
                total += 1
                clear += interval_test(base, tiles, boundaries(word, tiles))
        expected = quick if args.quick else full
        check.check(
            f'base {base}, {total} primitive tilings and {clear} without cancellation',
            (total, clear) == expected,
            str(expected),
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
