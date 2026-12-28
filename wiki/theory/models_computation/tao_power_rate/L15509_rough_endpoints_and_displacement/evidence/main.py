"""Exact small-prime factors and duration counts for positive odd starts.

Run at the repository root with uv run --no-sync python and this file.
The full word length is eleven, or seven in quick mode. The integer
checks use the repository tools and run in a few seconds or less.
No asymptotic or conditional probability approximation is checked.
"""

from collections import Counter
from itertools import product
from math import gcd

from tools import Checker, evidence_parser


def ballot(word):
    ones = 0
    for length, bit in enumerate(word, 1):
        ones += bit
        if 3**ones <= 1 << length:
            return False
    return True


def population(m, check):
    # One period for the two extra bits and the class modulo three.
    words = {word for word in product((0, 1), repeat=m) if ballot(word)}
    rows = [Counter(), Counter(), Counter()]
    good = True
    for i in range(3 << (m + 1)):
        x = 2 * i + 1
        y = x
        word = []
        for _ in range(m):
            word.append(y % 2)
            y = (3 * y + 1) // 2 if y % 2 else y // 2
        word = tuple(word)
        if y % 2 == 0 or word not in words:
            continue
        j = m - 1 - word[::-1].index(1)
        half = (y - x) // 2
        good &= x % 4 == 3 and y % 3 == pow(2, j - m, 3)
        good &= half > 0 and (half % 2 == 1) == (y % 4 == 1)
        good &= (x * y * half % 3 != 0) == ((x + y) % 3 == 0)
        rows[0][word] += 1
        if half % 2:
            rows[1][word] += 1
            if gcd(x * y * half, 6) == 1:
                rows[2][word] += 1
    check.check(f'small-prime tests at m={m}', good)
    for observed, multiplicity in zip(rows, (6, 3, 1), strict=True):
        check.check(
            f'each word at m={m} has multiplicity {multiplicity}',
            observed == dict.fromkeys(words, multiplicity),
        )
    return len(words)


def local_count(m, r, p):
    d = 3**r - (1 << m)
    rough = unit = 0
    for x, c in product(range(p), repeat=2):
        y = (3**r * x + c) * pow(2, -m, p) % p
        if x * y * (y - x) % p:
            rough += 1
            if gcd(gcd(c, d), p) == 1:
                unit += 1
    return rough == unit == (p - 1) * (p - 2)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    stop = 7 if args.quick else 11
    totals = [population(m, check) for m in range(2, stop + 1)]
    expected = [1, 2, 3, 4, 8, 13, 19, 38, 64, 128]
    check.check('ballot word counts', totals == expected[: stop - 1], str(totals))
    # At p=5 these include a unit, a simple divisor and a repeated divisor of D.
    for m, r in [(5, 4), (7, 5), (9, 7)]:
        for p in (5, 7, 11):
            check.check(f'local factor at m={m}, r={r}, p={p}', local_count(m, r, p))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
