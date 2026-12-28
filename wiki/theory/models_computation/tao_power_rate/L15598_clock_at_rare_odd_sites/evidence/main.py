"""Check reversal, stopping, the likelihood correction and finite gap sums.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15598_clock_at_rare_odd_sites/evidence/main.py
from the repository root. Requires Python and the repository tools.
The full check takes a few seconds. Use --quick for smaller ranges.
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Iterator
from fractions import Fraction
from itertools import combinations
from math import comb

from tools import Checker, evidence_parser


def compositions(q: int, h: int) -> Iterator[tuple[int, ...]]:
    """Enumerate ordered positive gaps of total h."""
    for cuts in combinations(range(1, h), q - 1):
        yield tuple(b - a for a, b in zip((0, *cuts), (*cuts, h), strict=True))


def forward(q: int, limit: int, largest: int) -> dict[int, tuple[int, int]]:
    """Compute the actual duration and endpoint for each displayed input."""
    arrivals = {}
    for n in range(1, largest << limit, 2):
        a, b = n, 3**q
        h = 0
        for _ in range(q):
            b //= 3
            a += b
            g = (a & -a).bit_length() - 1
            h += g
            a >>= g
        if h <= limit and a <= largest:
            arrivals[n] = h, a
    return arrivals


def reversed_deposit(word: tuple[int, ...]) -> int:
    """Compute 3^q V_q by the partial sums of the reversed word."""
    h = deposit = 0
    for g in reversed(word):
        deposit = 3 * deposit + (1 << h)
        h += g
    return deposit


def word_checks(checker: Checker, depth: int, limit: int) -> None:
    """Compare forward paths and the reversed formula for every terminal."""
    largest = 17
    count = excluded = small = zero = 0
    for q in range(1, depth + 1):
        inverse = {}
        den = 3**q
        for h in range(q, limit + 1):
            deposits = [reversed_deposit(word) for word in compositions(q, h)]
            if len(set(deposits)) != comb(h - 1, q - 1):
                raise ArithmeticError(f'deposit spacing at {q}, {h}')
            for y in range(1, largest + 1, 2):
                row = 0
                for deposit in deposits:
                    n = (y << h) - deposit
                    if n <= 0:
                        excluded += 1
                        continue
                    if n in inverse:
                        raise ArithmeticError(f'repeated input at {q}, {n}')
                    inverse[n] = h, y
                    count += 1
                    small += n <= 1
                    row += 1
                zero += row == 0
                if (y << h) <= den - 2**q and row:
                    raise ArithmeticError(f'finite lower edge at {q}, {y}, {h}')
        if inverse != forward(q, limit, largest):
            raise ArithmeticError(f'forward and inverse rows disagree at {q}')
    checker.check(
        'reversal includes unit numerator and empty rows', count > small > 0 and zero > 0
    )
    checker.check('positivity excludes inverse words', excluded > 0)
    print(f'{count} inputs, {excluded} excluded words, {zero} empty rows')


def stop_checks(checker: Checker, depth: int, limit: int) -> None:
    """Test the stopped affine product and first crossing with later returns."""
    crossings = late = recross = 0
    for y, level in ((3, 2), (9, 4), (17, 8), (81, 32)):
        cuts = Counter()
        for q in range(1, depth + 1):
            for h in range(q, limit + 1):
                hits = 0
                for word in compositions(q, h):
                    x = Fraction(y)
                    correction = Fraction(1)
                    stop = None
                    for t, g in enumerate(word, 1):
                        x = ((1 << g) * x - 1) / 3
                        if stop is not None:
                            recross += x > level
                            continue
                        correction *= 1 + 1 / (3 * x)
                        if x <= level:
                            if not 2 * level - 1 < 3 * x <= 3 * level:
                                raise ArithmeticError(f'overshoot at {word}, {y}')
                            stop = t
                            hits += 1
                            if t == q:
                                cuts[q, h] += 1
                                late += 1
                            clock = sum(word[:t])
                            if x * correction * 3**t != y << clock:
                                raise ArithmeticError(f'correction at {word}, {y}')
                    if 3**q >= y << h and stop is None:
                        raise ArithmeticError(f'missing crossing at {word}, {y}')
                expanded = cuts[q, h] + sum(
                    count * comb(h - k - 1, q - t - 1)
                    for (t, k), count in cuts.items()
                    if t < q and h - k >= q - t
                )
                if expanded != hits:
                    raise ArithmeticError(f'stopped mass at {q}, {h}, {y}')
                crossings += hits
    checker.check('exact stopped clock product', crossings > late > 0)
    checker.check('include later climbs above the level', recross > 0)
    print(f'{crossings} crossings, {late} final, {recross} later sites above the level')


def finite_gaps(checker: Checker, depth: int, limit: int) -> None:
    """Compare the truncated tilted and ordinary clocks to success counts."""
    rows = 0
    for p in (Fraction(1, 2), Fraction(3, 4)):
        for q in range(1, depth + 1):
            mass = Fraction(0)
            for h in range(q, limit + 1):
                mass += comb(h - 1, q - 1) * p**q * (1 - p) ** (h - q)
                successes = sum(
                    comb(h, i) * p**i * (1 - p) ** (h - i) for i in range(q, h + 1)
                )
                if mass != successes:
                    raise ArithmeticError(f'gap sums at {p}, {q}, {h}')
                rows += 1
    checker.check('both cumulative gap laws', rows > 0)
    print(f'{rows} cumulative probabilities')


def main() -> int:
    """Run exact finite checks at the selected depth and duration."""
    args = evidence_parser(__doc__).parse_args()
    depth, limit = (4, 8) if args.quick else (6, 12)
    checker = Checker()
    word_checks(checker, depth, limit)
    stop_checks(checker, depth, limit)
    finite_gaps(checker, depth, limit)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
