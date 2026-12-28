"""Check the strip crossing, product mark and record count for L15652.

Run from the root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/evidence/main.py
Both modes use only integer and rational arithmetic and take a few seconds or less.
The walks, visits to one and abstract cyclic words do not test an asymptotic law.
"""

from collections import Counter
from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def strip_cells(boundary, depth):
    """Count walks forward, discarding killed paths and stopping on equality."""
    cells = Counter()
    states = {0: 1}
    for t in range(1, depth + 1):
        following = Counter()
        for height, count in states.items():
            for end in (height - 1, height + 1):
                if end < 0:
                    continue
                odds = (t - end) // 2
                if 2**t >= boundary * 3**odds:
                    cells[t, end] += count
                else:
                    following[end] += count
        states = following
    return cells


def reverse_cells(boundary, depth):
    """Count admissible reversed words with all earlier sizes above the cutoff."""
    cells = Counter()
    for t in range(1, depth + 1):
        for word in product((-1, 1), repeat=t):
            end = sum(word)
            odds = word.count(-1)
            denominator = boundary * 3**odds
            if end < 0 or not denominator <= 2**t < 2 * denominator:
                continue
            height = end
            numerator = 1
            for i, sign in enumerate(word, 1):
                height -= sign
                numerator *= 3 if sign == -1 else 1
                if height < 0 or denominator <= numerator * 2 ** (t - i):
                    break
            else:
                cells[t, end] += 1
    return cells


def product_marks(limit, check):
    checked = 0
    for y in range(1, limit + 1):
        x = y
        mark = Fraction(1)
        odd = 0
        seen = {}
        for t in range(500):
            if x in (1, 2):
                first, q = seen.setdefault(x, (t, mark))
                if (t - first) // 2 == 8:
                    break
                check.check(
                    f'product at {y}, date {t}',
                    mark == q * Fraction(3, 4) ** ((t - first) // 2)
                    and x * mark == Fraction(y * 3**odd, 2**t),
                )
                checked += 1
            if x % 2:
                odd += 1
                mark *= Fraction(3 * x, 3 * x + 1)
                x = (3 * x + 1) // 2
            else:
                x //= 2
        check.check(f'both sites at {y}', len(seen) == 2 and t < 499)
    return checked


def record_count(depth, check):
    checked = 0
    for p in range(1, depth + 1):
        for word in product((-1, 1), repeat=p):
            if sum(word) <= 0:
                continue
            records = 0
            for i, sign in enumerate(word):
                if sign == 1:
                    height = peak = 0
                    for step in (word[i:] + word[:i])[::-1]:
                        height -= step
                        peak = max(peak, height)
                    records += peak == 0
            check.check(f'records at {word}', records == sum(word))
            checked += 1
    return checked


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    depth, limit, periods = (9, 64, 7) if args.quick else (15, 1024, 12)
    cells = paths = 0
    for boundary in (2, 3, 5, 7):
        counts = strip_cells(boundary, depth)
        check.check(
            f'reverse strip at {boundary}', counts == reverse_cells(boundary, depth)
        )
        cells += len(counts)
        paths += sum(counts.values())
    visits = product_marks(limit, check)
    words = record_count(periods, check)
    print(
        'Stopping cells, prefixes, marked visits, cyclic words',
        cells,
        paths,
        visits,
        words,
    )
    check.check('coverage', visits == 16 * limit and cells > 0 and words > 0)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
