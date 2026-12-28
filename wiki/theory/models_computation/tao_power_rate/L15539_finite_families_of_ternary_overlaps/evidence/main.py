"""Test ternary decoding data and the uniform shell count with integers.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15539_finite_families_of_ternary_overlaps/evidence/main.py
The repository tools are required. Both modes take a few seconds or less.
Quick mode reduces lengths, excesses, and shell depths. No limit is tested.
"""

from collections import Counter
from itertools import combinations
from math import comb

from tools import Checker, evidence_parser


def recover(n, total, carry, residue):
    """Invert the three recorded data, stripping the last gap first."""
    modulus = 3**n
    numerator = modulus * carry + (residue << total) % modulus
    gaps = []
    for i in range(n - 1, 0, -1):
        difference = numerator - 3**i
        if difference <= 0 or difference % 2:
            raise ArithmeticError((n, total, numerator))
        gap = (difference & -difference).bit_length() - 1
        gaps.append(gap)
        total -= gap
        numerator = difference >> gap
    if numerator != 1 or total < 1:
        raise ArithmeticError((numerator, total))
    return (total, *reversed(gaps))


def words(check, length, excess):
    for n in range(1, length + 1):
        modulus = 3**n
        tested = 0
        for r in range(excess + 1):
            total = n + r
            counts = Counter()
            for cuts in combinations(range(1, total), n - 1):
                ends = (0, *cuts, total)
                word = tuple(b - a for a, b in zip(ends, ends[1:]))
                # Compute the residue from the series, the carry by composition.
                residue = (
                    sum(3**i * pow(2, -h, modulus) for i, h in enumerate(ends[1:]))
                    % modulus
                )
                numerator = duration = 0
                for gap in reversed(word):
                    numerator = 3 * numerator + (1 << duration)
                    duration += gap
                low = modulus - 2**n
                if not low <= numerator <= low << r:
                    raise ArithmeticError(('carry bounds', word, numerator))
                if recover(n, total, numerator // modulus, residue) != word:
                    raise ArithmeticError(('recovery', word))
                counts[residue] += 1
                tested += 1
            if max(counts.values()) > 2**r:
                raise ArithmeticError(('multiplicity', n, r))
        check.check(
            f'words of length {n}, excess through {excess}',
            tested == comb(n + excess, n),
            str(tested),
        )
    # These pairs collide when one of the two extra data is omitted.
    check.check(
        'the carry distinguishes (1,7) and (7,1)',
        recover(2, 8, 14, 8) == (1, 7) and recover(2, 8, 0, 8) == (7, 1),
    )
    check.check(
        'the duration distinguishes (1) and (3)',
        recover(1, 1, 0, 2) == (1,) and recover(1, 3, 0, 2) == (3,),
    )


def shells(check, depth):
    for j in range(1, depth + 1):
        modulus = 3**j
        period = 2 * 3 ** (j - 1)
        for t in range(j):
            unit = 3**t
            images = Counter(unit * pow(2, i, modulus) % modulus for i in range(period))
            expected = {x: unit for x in range(unit, modulus, unit) if x % (3 * unit)}
            if images != expected:
                raise ArithmeticError(('valuation shell', j, t))
        check.check(f'period at depth {j}', pow(2, period, modulus) == 1)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    words(check, 4 if args.quick else 7, 6 if args.quick else 10)
    shells(check, 4 if args.quick else 8)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
