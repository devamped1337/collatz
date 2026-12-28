"""Check the posterior weights and the two duration laws with fractions.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15780_inverse_gap_classes/evidence/main.py
at repository root with Python and the shared tools. Allow a few seconds.
Use --quick for shorter words. The checks do not establish asymptotic bounds.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, pairwise
from math import comb

from tools import Checker, evidence_parser


@cache
def distribution(length: int, p: Fraction) -> tuple[Fraction, ...]:
    """Sum geometric weights by the first gap, using a full unit period."""
    if length == 0:
        return (Fraction(1),)
    modulus = 3**length
    period = 2 * 3 ** (length - 1)
    residual = distribution(length - 1, p)
    table = [Fraction()] * modulus
    mass = p / (1 - (1 - p) ** period)
    for gap in range(1, period + 1):
        for y, weight in enumerate(residual):
            table[((1 + 3 * y) * pow(2, -gap, modulus)) % modulus] += mass * weight
        mass *= 1 - p
    if sum(table) != 1:
        raise ArithmeticError('residue mass')
    return tuple(table)


def posterior(word: tuple[int, ...], target: int, p: Fraction) -> Fraction:
    """Check each local residue and multiply the posterior probabilities."""
    weight = Fraction(1)
    for start in range(0, len(word), 3):
        block = word[start : start + 3]
        length = len(block)
        numerator = 0
        for i, gap in enumerate(block):
            numerator = (numerator << gap) + 3**i
        duration = sum(block)
        modulus = 3**length
        y = target % modulus
        target, remainder = divmod((target << duration) - numerator, modulus)
        if remainder:
            raise ArithmeticError(f'wrong local residue at {start} in {word}')
        weight *= (
            p**length * (1 - p) ** (duration - length) / distribution(length, p)[y]
        )
    return weight


def binomial(m: int, i: int, p: Fraction) -> Fraction:
    """Evaluate the mass at an attainable binomial count."""
    return comb(m, i) * p**i * (1 - p) ** (m - i)


def layer(s: int, n: int, exact: bool) -> tuple[int, int, int]:
    """Enumerate both class sizes and the marginal on each half."""
    p = Fraction(n, s)
    classes = Counter()
    weights = Counter()
    cut = n // 2
    halves = (Counter(), Counter())
    for positions in combinations(range(s), n):
        if exact and positions[0] != 0:
            continue
        times = (0, *(s - x for x in reversed(positions)))
        gaps = tuple(b - a for a, b in pairwise(times))
        value = sum((1 << x) * 3 ** (n - 1 - i) for i, x in enumerate(positions))
        y = value * pow(2, -s, 3**n) % 3**n
        weights[y] += posterior(gaps, y, p)
        classes[y] += 1
        halves[0][gaps[:cut]] += 1
        halves[1][gaps[cut:]] += 1
    total = comb(s - exact, n - exact)
    if classes.total() != total or max(weights.values()) > 1:
        raise ArithmeticError(f'class counts or weights at {s}, {n}, {exact}')
    denominator = binomial(s - exact, n - exact, p)
    for half in halves:
        for word, count in half.items():
            d, j = sum(word), len(word)
            ratio = Fraction(count, total) / (p**j * (1 - p) ** (d - j))
            if ratio * denominator != binomial(s - d - exact, n - j - exact, p):
                raise ArithmeticError(f'marginal at {s}, {n}, {word}, {exact}')
    return total, len(classes), sum(len(half) for half in halves)


def main() -> int:
    """Test exact and bounded duration independently on the selected layers."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    limit = 11 if args.quick else 13
    for exact in (True, False):
        words = records = ratios = 0
        for s in range(3, limit + 1):
            for n in range((5 * s + 7) // 8, s):
                size, count, marginals = layer(s, n, exact)
                words += size
                records += count
                ratios += marginals
        label = 'exact' if exact else 'bounded'
        checker.check(f'{label} duration has collisions', records < words)
        checker.check(f'{label} duration has repeated half words', ratios < 2 * words)
        print(f'{label}: {words} words, {records} records, {ratios} marginal ratios')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
