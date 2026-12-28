"""Test the signed crossing identities on finite paths after deleting 5 to 8.

Run from the repository root with uv run --no-sync python and this file.
Both runs take a second or less. --quick uses fewer cutoffs, shifts,
and parity bits. Integer and rational arithmetic test no limiting assertion.
"""

from collections import Counter
from fractions import Fraction
from functools import cache

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


@cache
def color(x):
    for _ in range(512):
        if x in (1, 5):
            return 1 if x == 5 else -1
        x = step(x)
    raise ValueError('Unresolved color in the finite sample')


def parity_block(start, k):
    words = set()
    squares = 0
    for x in range(start, start + (1 << k)):
        word = 0
        for _ in range(k):
            word = 2 * word + x % 2
            x = step(x)
        words.add(word)
        squares += (k - 2 * word.bit_count()) ** 2
    return len(words) == 1 << k and squares == k << k


def cutoff(j, n, widths):
    """Compute three times the residual, with exterior sources above n."""
    residual = Counter({5: -3, 1: 3})
    crossing = Counter()
    load = 0
    for x, mass in j.items():
        y = step(x)
        if x <= n:
            residual[x] += mass
            residual[y] -= mass
        if (x <= n) != (y <= n):
            crossing[y] += mass if y <= n else -mass
            load += mass * color(x)

    def test(y):
        return color(y) if y <= n else -color(y)

    signs = sum(m * test(y) for y, m in residual.items())
    colors = sum(m * color(y) for y, m in residual.items())
    if residual != crossing or signs != load or colors != -6:
        raise ValueError(f'Wrong crossing or color at {n}')

    size = sum(map(abs, residual.values()))
    contracted = False
    for width in widths:
        average = Counter()
        for y, mass in residual.items():
            if mass:
                for h in range(width):
                    average[y + h] += Fraction(mass, width)
        norm = sum(map(abs, average.values()))
        pairing = sum(m * test(y) for y, m in average.items())
        shifted = sum(
            m * test(y + h) for h in range(width) for y, m in residual.items() if m
        )
        if norm > size or width * pairing != shifted:
            raise ValueError(f'Wrong averaging at {n} and width {width}')
        contracted |= norm < size
    return load, contracted


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    end, widths, bits = (96, (1, 2), 6) if args.quick else (170, (1, 2, 7, 19), 12)
    paths = [
        (-2, [212, 106, 53, 80, 40, 20, 10, 5]),
        (-1, [208, 104, 52, 26, 13, 20, 10, 5]),
        (2, [170, 85, 128, 64, 32, 16, 8, 4, 2, 1]),
        (1, [341, 512, 256, 128, 64, 32, 16, 8, 4, 2, 1]),
    ]
    j = Counter()
    for mass, path in paths:
        check.check(
            f'path from {path[0]}',
            path[0] >= end
            and [step(x) for x in path[:-1]] == path[1:]
            and 5 not in path[:-1]
            and path[-1] == (5 if mass < 0 else 1),
        )
        for x in path[:-1]:
            j[x] += mass
    check.check('deleted edge separates colors', color(5) == 1 and color(8) == -1)
    check.check('signs on used edges', all(color(x) == color(step(x)) for x in j))

    # Exponentiate the logarithmic integral to compare two exact rationals.
    value = Fraction(1)
    contracted = False
    for n in range(5, end):
        load, loss = cutoff(j, n, widths)
        value *= Fraction(n + 1, n) ** load
        contracted |= loss
    lengths = Fraction(1)
    for x, mass in j.items():
        lo, hi = sorted((x, step(x)))
        lo, hi = max(5, lo), min(end, hi)
        if hi > lo:
            lengths *= Fraction(hi, lo) ** (mass * color(x))
    check.check('integral by cutoff and by edge', value == lengths and value < 1)
    check.check('averaging strictly contracts some residual', contracted)
    for k in range(1, bits + 1):
        check.check(f'parity distribution at length {k}', parity_block(85, k))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
