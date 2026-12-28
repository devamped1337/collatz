"""Check finite information, guide and restart calculations for L15378.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15378_capacity_of_a_parity_observation/evidence/main.py
from the repository root. Both modes take a few seconds with tools and
integer and rational arithmetic. They test finite channels, the threshold
comparisons and trit transport with raw prefixes of lengths zero to two.
They do not establish the asymptotic entropy or coupling statements.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import product
from math import comb, prod

from tools import Checker, evidence_parser

Word = tuple[int, ...]
BLOCK = 5
DELAY = 2 * BLOCK


def check_rates(checker: Checker) -> None:
    """Compare information costs without approximating logarithms."""
    checker.check('one bit in four or five', 3**2 > 2**3 and 3**5 < 2**8)
    for b in (14, 15):
        sizes = [comb(b, j) for j in range(b + 1)]
        left = prod(n**n for n in sizes)
        right = 3 ** (b * 2 ** (b - 1))
        checker.check(
            f'count cost at b = {b}', left > right if b == 15 else left < right
        )

    # A deterministic report with exactly the critical entropy.
    classes = (11, 2, 0, 7, 0, 2, 2, 5, 3)
    words = [count * 3**j for j, count in enumerate(classes)]
    checker.check(
        'critical partition at b = 15',
        sum(words) == 2**15 and sum(j * n for j, n in enumerate(words)) == 15 * 2**14,
    )
    checker.check(
        'fair strip tail and geometric series',
        (4**8) ** 22 * 2**8 < (3**3 * 5**5) ** 22
        and 3**80 < 2**127
        and 64**22 < 2 * 63**22
        and 128 + 64 <= 256,
    )
    checker.check(
        'one-sided prediction margin and affine correction',
        Fraction(7, 2) * Fraction(24, 25) ** 2 + 1 + Fraction(3, 5) ** 2 < 5
        and Fraction(7, 3) * 2 * 512 < 2**12,
    )


def check_guides(checker: Checker) -> None:
    """Count the two-letter guides directly from their paths."""
    weights = (1, 2, 2, 1)
    pairs = list(product((0, 1), repeat=2))
    growth = []
    for start, weight in enumerate(weights):
        factors = []
        for a, b in pairs:
            value = 0
            for g, h in pairs:
                middle = start + a - g
                end = middle + b - h
                if 0 <= middle <= 3 and 0 <= end <= 3:
                    value += weights[end]
            factors.append(Fraction(value, weight))
        growth.append(prod(factors))
    inner = Fraction(1372, 16)
    checker.check('four pure guide products', growth == [84, inner, inner, 84])
    length = 8192
    checker.check(
        'guide information including final count',
        min(growth) ** 125 > 2**798
        and 3 * (length + 1) < 2**15
        and length + 1 < 2**14
        and 202 * length + 1000 * (15 + 14) < 207 * length
        and 3**500 < 2**793,
    )
    checker.check('spare rate for every 153rd bit', 28**153 > 2**8 * 27**153)

    # Each column of the transition matrix corresponds to a following count.
    for shift in range(-1, 3):
        a, b, c, d = [
            int(shift + new - old in (0, 1)) for old in range(2) for new in range(2)
        ]
        trace = a + b + c + d
        determinant = (a * d - b * c) ** 2
        checker.check(
            f'diameter-one Gram bound at shift {shift}',
            trace <= 2 or (trace, determinant) == (3, 1),
        )


def check_likelihood(checker: Checker) -> None:
    """Test the likelihood union bound for two noisy observations per bit."""
    # Each entry counts outcomes of two independent flips of probability 1/3.
    pairs = list(product((0, 1), repeat=2))
    rows = [[2 ** pair.count(bit) for pair in pairs] for bit in (0, 1)]
    masses = [sum(column) for column in zip(*rows, strict=True)]
    checker.check(
        'joint output masses and subcritical sum of information costs',
        masses == [5, 4, 4, 5] and 3**9 > 2**14,
    )
    inputs = ((0, 0, 0), (0, 1, 1), (1, 1, 1))
    cost = 0
    totals = [0] * len(inputs)
    for output in product(range(4), repeat=3):
        mass = prod(masses[y] for y in output)
        excess = False
        for i, word in enumerate(inputs):
            likelihood = prod(2 * rows[x][y] for x, y in zip(word, output, strict=True))
            totals[i] += likelihood
            excess |= likelihood > 4 * mass
        if excess:
            cost += mass
    checker.check(
        'likelihood sums and nonempty union at ratio above four',
        totals == [18**3] * len(inputs) and 0 < 4 * cost <= len(inputs) * 18**3,
    )


def numerator(word: Word) -> int:
    """Compute the affine numerator at the odd departure positions."""
    return sum(2**i * 3 ** sum(word[i + 1 :]) for i, bit in enumerate(word) if bit)


def reports(word: Word) -> list[tuple[Word, int]]:
    """Report each block count and its noisy first bit, in units of 1/9."""
    result = []
    for a, b in product((0, 1), repeat=2):
        label = (sum(word[:BLOCK]), a, sum(word[BLOCK:]), b)
        mass = (1 + (a == word[0])) * (1 + (b == word[BLOCK]))
        result.append((label, mass))
    return result


def trit_stats(rows: dict[tuple[Word, int], list[int]]) -> tuple[Fraction, Fraction]:
    """Return joint variation from an independent trit and mean squared character."""
    total = 0
    deviation = 0
    energy = Fraction(0)
    for row in rows.values():
        mass = sum(row)
        total += mass
        deviation += sum(abs(3 * n - mass) for n in row)
        energy += Fraction(3 * sum(n * n for n in row) - mass**2, 2 * mass)
    if total != 2**DELAY * 9:
        raise ArithmeticError('incomplete noisy observation law')
    return Fraction(deviation, 6 * total), energy / total


@cache
def suffix_stats(k: int) -> tuple[Fraction, Fraction]:
    """Condition the suffix offset on its reports and count plus k low trits."""
    rows = defaultdict(lambda: [0, 0, 0])
    for word in product((0, 1), repeat=DELAY):
        base = 3 ** (k + sum(word))
        offset = numerator(word) * pow(2**DELAY, -1, 3 * base) % (3 * base)
        for label, mass in reports(word):
            rows[label, offset % base][offset // base] += mass
    return trit_stats(rows)


def check_restart(checker: Checker, q: int, c: int) -> None:
    """Check the delayed observation on a complete translated period."""
    width = 2 ** (c + DELAY)
    first = -(width // 2) - 5
    predicted = [defaultdict(lambda: [0, 0, 0]) for _ in range(2**c)]
    actual = [defaultdict(lambda: [0, 0, 0]) for _ in range(2**c)]
    losses = [0] * 2**c
    seen = set()
    for start in range(first, first + width):
        site = start
        bits = []
        for _ in range(c + DELAY):
            bits.append(site % 2)
            site = (3 * site + q) // 2 if site % 2 else site // 2
        word = tuple(bits)
        seen.add(word)
        base = 3 ** sum(word)
        offset = q * numerator(word)
        if width * site != base * start + offset:
            raise ArithmeticError('affine endpoint mismatch')

        # Take the representative above the scaled left edge, then invert.
        edge = -((-base * first) // width)
        guess = edge + (offset * pow(width, -1, base) - edge) % base
        lift, remainder = divmod(width * guess - offset, base)
        if remainder:
            raise ArithmeticError('nonintegral predicted input')
        prefix = sum(bit << i for i, bit in enumerate(bits[:c]))
        losses[prefix] += int(site != guess)
        for label, mass in reports(word[c:]):
            predicted[prefix][label, guess][lift % 3] += mass
            actual[prefix][label, site][start % 3] += mass

    checker.check(
        f'period and prediction at q = {q}, raw length {c}',
        len(seen) == width
        and sum(losses) * 6 ** (c + DELAY) <= width * 5 * 5 ** (c + DELAY),
    )
    for prefix in range(2**c):
        tv, energy = trit_stats(predicted[prefix])
        distance, _ = trit_stats(actual[prefix])
        checker.check(
            f'noisy trit at q = {q}, raw length {c}, prefix {prefix}',
            (tv, energy) == suffix_stats(prefix.bit_count())
            and tv**2 <= energy < 1
            and distance <= tv + Fraction(2 * losses[prefix], 2**DELAY),
        )


def main() -> int:
    """Run the full set of finite checks in either mode."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    check_rates(checker)
    check_guides(checker)
    check_likelihood(checker)
    for q in (-1, 1, 5, 7):
        for c in range(3):
            check_restart(checker, q, c)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
