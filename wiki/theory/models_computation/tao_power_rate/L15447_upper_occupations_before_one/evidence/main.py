"""Check finite walk records, ternary progressions, and reflection by enumeration.

From the repository root run
uv run --no-sync python \
wiki/theory/models_computation/tao_power_rate/L15447_upper_occupations_before_one/evidence/main.py
The only dependencies are the standard library and the repository tools.
Both modes take a few seconds or less and use integers only.
The quick mode reduces word lengths and the translated interval.
These tests check finite identities, without testing the limiting laws.
"""

from collections import Counter
from functools import cache
from itertools import product
from math import comb

from tools import Checker, evidence_parser


@cache
def summary(bits, h, length):
    path = [0]
    for bit in bits:
        path.append(path[-1] + 2 * bit - 1)
    maximum = max(path)
    visits = Counter(path[:-1])
    counts = tuple(visits[maximum - i] for i in range(h + 1))
    return path[-1], maximum, counts, bits[:length]


def join(left, right, length):
    x, a, u, prefix = left
    y, b, v, suffix = right
    top = max(a, x + b)
    totals = [0] * len(u)
    for level, counts in ((a, u), (x + b, v)):
        for i in range(top - level, len(totals)):
            totals[i] += counts[i - top + level]
    return x + y, top, tuple(totals), (prefix + suffix)[:length]


def gap_recovery(bits):
    """Recover the right-to-left positions from the compressed offset data."""
    sites = [j for j, bit in enumerate(reversed(bits), 1) if bit]
    if not sites:
        return
    size = sites[-1]
    # Evaluate the offset by composing the branches on zero.
    numerator = 0
    for j, bit in enumerate(bits[-size:]):
        if bit:
            numerator = 3 * numerator + (1 << j)
    modulus = 1
    while modulus < 1 << size:
        modulus *= 3
    high = numerator // modulus
    low = numerator * pow(1 << size, -1, modulus) % modulus
    value = high * modulus + ((low << size) % modulus)
    positions = [size]
    for j in range(len(sites) - 1, 0, -1):
        value -= 3**j
        if value <= 0:
            raise ArithmeticError(('invalid gap', bits))
        gap = (value & -value).bit_length() - 1
        positions.append(positions[-1] - gap)
        value >>= gap
    if value != 1 or positions[::-1] != sites:
        raise ArithmeticError(('incorrect positions', bits, positions))


def words(n, check):
    pairs = 0
    maxima = Counter()
    for bits in product((0, 1), repeat=n):
        gap_recovery(bits)
        maxima[summary(bits, 0, 0)[1]] += 1
        for h, length in ((0, 0), (2, 3)):
            expected = summary(bits, h, length)
            for j in range(n + 1):
                left = summary(bits[:j], h, length)
                right = summary(bits[j:], h, length)
                if join(left, right, length) != expected:
                    raise ArithmeticError(('incorrect record', bits, j, h, length))
                pairs += 1
    check.check('all words, cuts and both records', pairs == (2 << n) * (n + 1))
    for k in range(n + 1):
        count = sum(comb(n, j) for j in range(n + 1) if -k <= 2 * j - n <= k + 1)
        passed = sum(maxima[j] for j in range(k + 1))
        check.check(f'reflection at ceiling {k}', passed == count)


def progressions(d, check):
    lower = 113
    size = (1 << (2 * d)) + 37
    upper = lower + size
    actual = Counter()
    predicted = Counter()
    for x in range(lower + 1, upper + 1):
        y = x
        word = []
        for _ in range(d):
            word.append(y % 2)
            y = (3 * y + 1) // 2 if y % 2 else y // 2
        actual[x % 9, summary(tuple(word), 2, 3), y] += 1

    moved = 0
    for bits in product((0, 1), repeat=d):
        sites = [j for j, bit in enumerate(reversed(bits), 1) if bit]
        slope = 3 ** len(sites)
        offset = sum(3**i << (d - j) for i, j in enumerate(sites))
        modulus = 9 * slope
        inverse = pow(1 << d, -1, modulus)
        for a in range(9):
            residue = (offset + slope * a) * inverse % modulus
            ends = []
            for shift in (offset, 0):
                low = (slope * lower + shift) >> d
                high = (slope * upper + shift) >> d
                start = low + 1 + (residue - low - 1) % modulus
                ends.append(set(range(start, high + 1, modulus)))
            for y in ends[0]:
                predicted[a, summary(bits, 2, 3), y] += 1
            changed = len(ends[0] ^ ends[1])
            if changed > 2:
                raise ArithmeticError(('translation error', bits, a, changed))
            moved += changed
    check.check('translated interval and all nine classes', actual == predicted)
    check.check('all inputs counted exactly once', predicted.total() == size)
    print('Changed endpoints', moved)
    return moved


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    n, d = (8, 5) if args.quick else (12, 8)
    print('Word length', n, 'translated interval depth', d)
    words(n, check)
    moved = progressions(d, check)
    check.check('total endpoint changes', moved == (3 if args.quick else 10))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
