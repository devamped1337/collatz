"""Test the inclusive threshold and the two parity partitions exactly.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15695_three_densities_from_two_odd_counts/evidence/main.py
from the repository root with Python and the shared tools. A full run
takes a few seconds for dates 2 to 55 and suffix words of length 12.
Use --quick for dates through 30 plus two longer paths and length
eight. This tests finite identities, not asymptotic classification.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction

from tools import Checker, evidence_parser


def compare_paths(checker: Checker, dates: int, largest: int) -> None:
    """Test selection at every possible input through the last date."""
    checker.check('complete upper cutoff', 4**dates < 3**dates * (largest + 1) ** 2)
    counts = Counter()
    for x in range(1, largest + 1):
        b = 0
        while 3**b * x**2 > 4**b:
            b += 1
        y = z = x
        score = x**16
        t = 0
        odds = [0]
        correction = mark = Fraction(1)
        # Keep examples with equal counts and a cut at the final date.
        last = 55 if x in (73, 91) else dates
        for n in range(1, last + 1):
            odds.append(odds[-1] + y % 2)
            if y % 2:
                correction *= Fraction(3 * y + 1, 3 * y)
                y = (3 * y + 1) // 2
            else:
                y //= 2
            candidate = y**16 << n
            if candidate < score:
                t, z, score, mark = n, y, candidate, correction
            if n < 2:
                continue
            selected = odds[n - 2] <= b <= odds[n]
            s, d = n - t, 2 * odds[t] - t
            k = odds[n] - odds[t]
            if (n - d - s) % 2 or 15 * s > 32 * k:
                raise ArithmeticError(f'suffix at {x}, {n}')
            if selected:
                counts['selected'] += 1
                counts['short'] += s < 2
                counts['lower'] += odds[n - 2] == b < odds[n]
                counts['upper'] += odds[n - 2] < b == odds[n]
            # Compare exp(2 F_s) to exp(2 chi) after clearing denominators.
            a = (n - s - 2 * k - d) // 2
            width = 1 + odds[n] - odds[n - 2]
            lhs = (z * mark.denominator) ** 2 * 4 ** max(a, 0) * 3 ** max(-a - d, 0)
            rhs = mark.numerator**2 * 4 ** max(-a, 0) * 3 ** max(a + d, 0)
            if (lhs <= rhs and lhs * 4**width > rhs * 3**width) != selected:
                raise ArithmeticError(f'mark interval at {x}, {n}')
            counts['intervals'] += 1
            counts['two even'] += selected and s >= 2 and odds[n] == odds[n - 2]

    checker.check('short suffixes occur', counts['short'] > 0)
    checker.check('both even departures can be selected', counts['two even'] > 0)
    checker.check(
        'both single equalities occur', min(counts['lower'], counts['upper']) > 0
    )
    print(dict(counts))


def compare_partitions(checker: Checker, size: int) -> None:
    """Test every suffix word with no assumptions on parity frequency."""
    tests = 0
    for word in range(1 << size):
        # Remove the common constant and measure F_s in units of c/2.
        levels = [0]
        for i in range(size):
            levels.append(levels[-1] - (3 if word & (1 << i) else 1))
        for parity in range(2):
            ends = levels[parity::2]
            for mark in range(ends[-1] - 1, ends[0] + 2):
                hits = sum(
                    lo <= mark < hi for lo, hi in zip(ends[1:], ends[:-1], strict=True)
                )
                if hits != int(ends[-1] <= mark < ends[0]):
                    raise ArithmeticError(f'partition at {word}, {parity}, {mark}')
                tests += 1
    checker.check('both parity classes tested', tests >= 2 * (1 << size))
    print(f'{tests} mark comparisons')


def main() -> int:
    """Run the selected finite ranges."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    dates, largest, size = (30, 128, 8) if args.quick else (55, 2800, 12)
    compare_paths(checker, dates, largest)
    compare_partitions(checker, size)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
