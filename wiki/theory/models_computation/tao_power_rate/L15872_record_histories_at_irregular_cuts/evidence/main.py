"""Check irregular record cuts, ternary carries and the two split bounds.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15872_record_histories_at_irregular_cuts/evidence/main.py
Full uses binary words through length 8 and up to six independent gaps
on 1..4. Quick uses length 5 and up to five such gaps. Both take a few
seconds or less with repository tools, Python integers and fractions.
The bounded gap law tests splitting only, not the entropy estimate or limits.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import product

from tools import Checker, evidence_parser


@cache
def mark(bits):
    level = 0
    high = low = 0
    records = []
    counts = Counter()
    for bit in bits:
        counts[level] += 1
        level += 2 * bit - 1
        high, low = max(high, level), min(low, level)
        records.append((high, low))
    return tuple(records), level, tuple(sorted(counts.items()))


def join(left, right):
    records, level, counts = left
    suffix, shift, visits = right
    high, low = records[-1] if records else (0, 0)
    total = Counter(dict(counts))
    total.update({x + level: count for x, count in visits})
    tail = tuple((max(high, a + level), min(low, b + level)) for a, b in suffix)
    return records + tail, level + shift, tuple(sorted(total.items()))


def split(bits, j):
    index = max(len(bits) - j, 0)
    return mark(bits[:index]), mark(bits[index:])


def cuts(depth, check):
    rows = 0
    for k in range(1, depth + 1):
        for bits in product((0, 1), repeat=k):
            leading = bits.index(1) if 1 in bits else k
            for j in range(k + 1):
                direct = split(bits, j)
                for i in set(range(leading + 1)) | {k // 2}:
                    left, right = bits[:i], bits[i:]
                    if j <= len(right):
                        a, b = split(right, j)
                        result = join(mark(left), a), b
                    else:
                        a, b = split(left, j - len(right))
                        result = a, join(b, mark(right))
                    check.check(f'cut {bits}, {i}, {j}', result == direct)
                    rows += 1
    return rows


@cache
def word(gaps):
    bits = ()
    numerator = 0
    for i, gap in enumerate(gaps):
        bits = (1,) + (0,) * (gap - 1) + bits
        numerator = 3**i + (numerator << gap)
    return bits, numerator


def offset(gaps, modulus):
    bits, numerator = word(gaps)
    return numerator * pow(1 << len(bits), -1, modulus) % modulus


@cache
def statistic(p, h, j):
    """Average squared conditional characters with integer cylinder weights."""
    rows = defaultdict(lambda: [0, 0, 0])
    for gaps in product(range(1, 5), repeat=p):
        bits, _ = word(gaps)
        high, low = divmod(offset(gaps, 3**h), 3 ** (h - 1))
        data = mark(bits) if j is None else split(bits, j)
        rows[len(bits), data, low][high] += 1 << (4 * p - len(bits))
    value = Q(0)
    for a, b, c in rows.values():
        value += Q((a - b) ** 2 + (a - c) ** 2 + (b - c) ** 2, 2 * (a + b + c))
    return value / 15**p


def digits(depth, check):
    """Keep the cut fixed and split off one right gap before bounding."""
    strict = varying = 0
    for p in range(5, depth + 1):
        for h in (2, 3):
            uncut = statistic(p, h, None)
            left = statistic(p - 1, h - 1, None)
            check.check(f'uncut {p}, {h}', uncut <= left)
            strict += uncut < left
            for j in range(4 * p + 1):
                observed = statistic(p, h, j)
                bound = Q(0)
                for gap in range(1, 5):
                    factor = left if j <= gap else statistic(p - 1, h - 1, j - gap)
                    bound += Q(1 << (4 - gap), 15) * factor
                check.check(f'cut {p}, {h}, {j}', uncut <= observed <= bound)
                varying += uncut < observed < 1
                strict += observed < bound
        modulus = 3 ** (p + 1)
        for gaps in product(range(1, 5), repeat=p):
            for size in range(1, p):
                right, left_gaps = gaps[:size], gaps[size:]
                carry = 3**size * pow(1 << sum(right), -1, modulus)
                residue = offset(right, modulus) + carry * offset(left_gaps, modulus)
                check.check(
                    f'carry {gaps}, {size}', residue % modulus == offset(gaps, modulus)
                )
    check.check(
        'strict split bounds and nonconstant cut laws', min(strict, varying) > 0
    )
    return strict, varying


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    length, depth = (5, 5) if args.quick else (8, 6)
    rows = cuts(length, check)
    strict, varying = digits(depth, check)
    print(
        'Cut comparisons, gaps, strict bounds, varying cuts',
        (rows, depth, strict, varying),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
