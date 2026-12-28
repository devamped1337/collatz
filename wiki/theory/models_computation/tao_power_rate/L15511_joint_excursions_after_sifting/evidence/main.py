"""Count good cyclic cuts and check periodic rational heights exactly.

Use uv run --no-sync python and this file from the repository root.
Lengths through twelve, or eight in quick mode, take a few seconds.
These integer checks concern finite identities, not a path limit.
"""

from collections import Counter
from itertools import product

from tools import Checker, evidence_parser


def good(word):
    power = 1
    for n, bit in enumerate(word, 1):
        if bit:
            power *= 3
        if power <= 1 << n:
            return False
    return True


def check_heights(word):
    m = len(word)
    r = sum(word)
    d = 3**r - (1 << m)
    start = 0
    for j, bit in enumerate(word):
        if bit:
            start = 3 * start + (1 << j)
    # Use positive magnitudes of the negative rational sites, all over d.
    h = start
    power = 1
    for n, bit in enumerate(word, 1):
        if h % 2 != bit:
            return False
        if bit:
            h = 3 * h - d
            power *= 3
        h //= 2
        if not (start * power << m) <= (h << n) * 3**r:
            return False
        if (h << n) > start * power:
            return False
    return h == start


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    stop = 8 if args.quick else 12
    counts = Counter({(0, 0): 1})
    for m in range(1, stop + 1):
        squares = Counter()
        valid = heights = True
        for word in product((0, 1), repeat=m):
            r = sum(word)
            if 3**r <= 1 << m:
                continue
            if good(word):
                counts[m, r] += 1
                heights &= check_heights(word)
            cuts = sum(good(word[i:] + word[:i]) for i in range(m))
            valid &= cuts > 0 and (3**cuts << m) >= (3**r << cuts)
            squares[r] += cuts**2
        check.check(f'good cut lower bound at m={m}', valid)
        check.check(f'periodic heights at m={m}', heights)
        expected = {
            r: m
            * sum(
                counts[i, j] * counts[m - i, r - j]
                for i in range(m)
                for j in range(i + 1)
            )
            for r in range(1, m + 1)
            if 3**r > 1 << m
        }
        check.check(f'two-cut identity at m={m}', dict(squares) == expected)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
