"""Test strict terminal words and the local observation rules by exact arithmetic.

Run from the repository root with uv run --no-sync python and this file.
Use --quick for shorter words and smaller residue rings.
The checks do not establish the entropy or convergence claims.
"""

from itertools import pairwise
from math import gcd

from tools import Checker, evidence_parser


def strict_path(num, den, copies):
    word = [i * num // den - (i - 1) * num // den for i in range(1, den * copies + 1)]
    k = 0
    u = 0
    for e in word:
        u = 2 * u + e * 3**k
        k += e
    modulus = 3**k
    y = u * pow(2 ** len(word), -1, modulus) % modulus
    y += ((2**20 - y) // modulus + 1) * modulus
    if y % 2 == 0:
        y += modulus
    sources = []
    for j in range(3):
        root = y + 2 * modulus * j
        x = root
        for i, e in enumerate(word, start=1):
            x, remainder = divmod(2 * x - e, 3**e)
            if remainder or x % 2 != e or x**128 <= root**128 << i:
                return False
        sources.append(x)
    return (
        gcd(y, 6) == 1
        and word[:2] == [0, 1]
        and all(b - a == 2 ** (len(word) + 1) for a, b in pairwise(sources))
        and sum(gcd(z, 6) == 1 for z in sources) == 2
    )


def residues(length):
    modulus = 2**length
    seen = set()
    for start in range(modulus):
        recorded = [[], []]
        for lift in range(2):
            x = start + lift * modulus
            odd_dates = []
            for i in range(length):
                e = x % 2
                recorded[lift].append(e)
                if e:
                    odd_dates.append(i)
                x = (3**e * x + e) // 2
                for depth in range(1, min(3, len(odd_dates)) + 1):
                    m = 3**depth
                    expected = sum(
                        3**j * pow(2, date - i - 1, m)
                        for j, date in enumerate(reversed(odd_dates[-depth:]))
                    )
                    if (x - expected) % m:
                        return False
        if recorded[0] != recorded[1]:
            return False
        seen.add(tuple(recorded[0]))
    return len(seen) == modulus


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    for num, den in ((3, 5), (5, 8)):
        for copies in range(1, 3 if args.quick else 7):
            check.check(
                f'Strict terminal slope {num}/{den} repeated {copies} times',
                strict_path(num, den, copies),
            )
    for length in range(1, 7 if args.quick else 11):
        check.check(
            f'Local parity and trit formulas through date {length}', residues(length)
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
