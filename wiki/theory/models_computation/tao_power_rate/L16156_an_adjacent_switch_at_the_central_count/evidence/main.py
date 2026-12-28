"""Compare split and double arrivals by exact angular grids and integer paths.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16156_an_adjacent_switch_at_the_central_count/evidence/main.py
Allow a few seconds. Python integers and tools.Checker suffice. Quick mode
uses a smaller grid family and octave. No Gaussian limit, conditioning law,
or asymptotic frequency is tested.
"""

from __future__ import annotations

from itertools import product

from tools import Checker, evidence_parser


def check_angles(check: Checker, size: int, width: int) -> None:
    """Compare enumeration of two adjacent bits with the two integral formulas."""
    bits = [(int(i < width), int((i - width) % size < width)) for i in range(size)]
    for word, offsets in product(('', '10010'), ((), (1,), (0, 2, size // 8))):
        cycle = [
            (int(word[i]), int(word[(i + 1) % len(word)])) for i in range(len(word))
        ]
        phases = [(0, 0), *cycle]
        ones = word.count('1')
        split = double = 0
        for i, (a, b) in enumerate(bits):
            choices = [*phases, *(bits[(i + j) % size] for j in offsets)]
            split += sum((x - a) * (y - b) == -1 for x, y in choices)
            double += sum(
                (x - u) * (y - v) == -1 for (x, y), (u, v) in product(choices, repeat=2)
            )
        expected = 2 * width * ones + sum(offsets)
        check.check(f'split {word, offsets}', split == expected)
        expected = 2 * size * ones**2 + 4 * width * ones * len(offsets)
        expected += sum(abs(u - v) for u, v in product(offsets, repeat=2))
        check.check(f'both {word, offsets}', double == expected)
        check.check('split separates', (split > 0) == bool(word or offsets))
        if offsets == (1,) and not word:
            check.check(
                'single shift without double contribution', double == 0 and split == 1
            )


def bits(x: int, j: int) -> tuple[int, int]:
    """Read adjacent increments from three consecutive lift lengths."""
    for _ in range(j):
        x = 3 * x + (x & -x)
    y = 3 * x + (x & -x)
    z = 3 * y + (y & -y)
    return 2 + x.bit_length() - y.bit_length(), 2 + y.bit_length() - z.bit_length()


def check_octave(check: Checker, start: int) -> None:
    """Find the central date by powers and test adjacent products directly."""
    n = 0
    while 4 ** (n + 1) <= start**2 * 3 ** (n + 1):
        n += 1
    switches = 0
    for j in range(n // 2 - 4, n // 2 + 5):
        for k in (1, 7, 16):
            valid = True
            for x in range(start, 2 * start):
                a, b = bits(x, j)
                u, v = bits(x + k, j)
                sign = (a - u) * (b - v)
                opposite = {(a, b), (u, v)} == {(0, 1), (1, 0)}
                valid &= sign == -int(opposite) and a + b <= 1 and u + v <= 1
                switches += opposite
            check.check(f'actual signs {j, k}', valid)
    check.check(
        'exact octave totals',
        (n // 2, switches) == {256: (19, 30), 1024: (24, 64)}[start],
    )
    print('Octave start, central index, switches', start, n // 2, switches)


def main() -> int:
    """Run the finite grid and adjacent sign checks."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    check_angles(check, 53, 22)
    if not args.quick:
        check_angles(check, 82, 34)
        check_angles(check, 207, 86)
    check_octave(check, 256 if args.quick else 1024)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
