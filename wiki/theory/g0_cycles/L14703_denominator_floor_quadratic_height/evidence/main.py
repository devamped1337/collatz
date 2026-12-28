#!/usr/bin/env python3
"""Exact checks for L14703 (the denominator floor of L13575 with a quadratic height).

Notation is that of L13575: a primitive binary word w of length n and
weight K, Delta = 2^n - 3^K, the states x_s = rho(sigma^s w)/Delta, the
reduced denominator q(w), the height H(w) = max |x_s|, the one-sided
staircase discrepancy D_+(w), the separation l_sep(w) =
max (L + theta b) over pairs of rotations, g = gcd(n, K) and k = K/g.

What is checked:

 1. The constants. (1 + 8230/ln 2)/2 < 5938, log2 5938 < 12.54,
    16 (1 + 8230/ln 2) < 189992 < 2^17.54, and
    log2(4 (1 + 2^-53)) + 53 + 2 < 57.01.
 2. Words. For every primitive word of length n <= 14 and weight
    1 <= K < n, of either sign of Delta: the states form a cycle of the
    shortcut map, H(w) < 5938 2^(D_+(w)) k^2 and
    H(w) < 2^(D_+(w) + 53) k^(31/6), and at every pair of rotations
    with common forward prefix L and backward ones b,
    q(w) 5938 2^(D_+(w)) k^2 > 2^L 3^b, which is the floor
    log2 q(w) > l_sep(w) - D_+(w) - 2 log2 k - 12.54.
 3. Unit seam moves. For coprime 18 <= n <= 44 and 1 <= K < n, the
    balanced word and every primitive word obtained from it by moving
    one of its ones by +1 or -1 with the order kept satisfy
    (q 189992 K^2)^(r + 1) > 2^n, with r = 0 and r = 1, whenever
    r + 1 <= n/(2 log2 K + 17.54). That is the floor of clause (3).

With --quick, check 2 stops at n <= 10 and check 3 at n <= 26.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L14703_denominator_floor_quadratic_height/evidence/main.py

The full run takes under a minute and the quick run about a second. The
program uses Python integers and fractions and the repository checker,
reads no input and writes no file. Exit status 0 means every check
passed. Logarithms are enclosed between two rationals by the series of
2 atanh(1/3) for ln 2.

Check 1 holds the constants the proof uses. Checks 2 and 3 test the
statement on small words; the proof does not use them.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from itertools import product
from math import gcd

from tools import Checker, evidence_parser

WORD_LENGTH = 14
QUICK_WORD_LENGTH = 10
SEAM_START = 18
SEAM_END = 44
QUICK_SEAM_END = 26
LOG_BITS = 256
HEIGHT = 5938
SEAM = 189992


def atanh_enclosure(base: int, bits: int) -> tuple[int, int]:
    """Enclose 2^bits * 2 atanh(1/base) between two integers."""
    scale = 2**bits
    lower = 0
    terms = 0
    power = base
    while power <= 4 * scale:
        lower += 2 * scale // ((2 * terms + 1) * power)
        power *= base * base
        terms += 1
    return lower, lower + terms + 1


def ln2_enclosure(bits: int) -> tuple[Fraction, Fraction]:
    """Return rational bounds (ln 2 low, ln 2 high)."""
    low, high = atanh_enclosure(3, bits)
    return Fraction(low, 2**bits), Fraction(high, 2**bits)


def check_constants(checker: Checker, ln2_low: Fraction) -> None:
    """Check 1: the constants of clauses (1) and (3)."""
    ceiling = 1 + 8230 / ln2_low
    checker.check(
        '(1 + 8230/ln 2)/2 < 5938', ceiling / 2 < HEIGHT, f'{float(ceiling / 2):.4f}'
    )
    checker.check('log2 5938 < 12.54, that is 5938^50 < 2^627', HEIGHT**50 < 2**627)
    checker.check(
        '16 (1 + 8230/ln 2) < 189992', 16 * ceiling < SEAM, f'{float(16 * ceiling):.2f}'
    )
    checker.check('189992 < 2^17.54, that is 189992^50 < 2^877', SEAM**50 < 2**877)
    checker.check(
        'log2(4 (1 + 2^-53)) + 53 + 2 < 57.01, that is (1 + 2^-53)^100 < 2',
        (2**53 + 1) ** 100 < 2 ** (5300 + 1),
    )


def rho(positions: list[int]) -> int:
    """Return rho(w) = sum 3^(K-1-r) 2^(P_r)."""
    size = len(positions)
    return sum(3 ** (size - 1 - r) << place for r, place in enumerate(positions))


def is_primitive(word: tuple[int, ...]) -> bool:
    """Return whether no proper rotation of the word equals it."""
    length = len(word)
    return all(word[s:] + word[:s] != word for s in range(1, length))


def states(word: tuple[int, ...]) -> list[int] | None:
    """Return the numerators rho(sigma^s w), or None if they fail the cycle law."""
    length = len(word)
    weight = sum(word)
    delta = 2**length - 3**weight
    current = rho([i for i, bit in enumerate(word) if bit])
    numerators = []
    for bit in word:
        numerators.append(current)
        if bit == 0:
            if current % 2:
                return None
            current //= 2
        else:
            if (3 * current + delta) % 2:
                return None
            current = (3 * current + delta) // 2
    return numerators if current == numerators[0] else None


def discrepancy(word: tuple[int, ...]) -> Fraction:
    """Return D_+(w) = max (P_(i+j) - P_i - j n/K)."""
    length = len(word)
    places = [i for i, bit in enumerate(word) if bit]
    weight = len(places)
    extended = places + [p + length for p in places]
    return max(
        Fraction(extended[i + j] - extended[i]) - Fraction(j * length, weight)
        for i in range(weight)
        for j in range(1, weight + 1)
    )


def pairs(word: tuple[int, ...]) -> list[tuple[int, int]]:
    """Return (L, b) for every pair of rotations s < s'."""
    length = len(word)
    doubled = word + word
    result = []
    for s in range(length):
        for t in range(s + 1, length):
            forward = 0
            while forward < length and doubled[s + forward] == doubled[t + forward]:
                forward += 1
            ones = 0
            step = 1
            while (
                step <= length
                and doubled[s + length - step] == doubled[t + length - step]
            ):
                ones += doubled[s + length - step]
                step += 1
            result.append((forward, ones))
    return result


def check_words(checker: Checker, quick: bool) -> None:
    """Check 2: the height ceilings and the master floor on small words."""
    limit = QUICK_WORD_LENGTH if quick else WORD_LENGTH
    count = 0
    signs = set()
    holds = True
    worst = Fraction(0)
    for length in range(2, limit + 1):
        for word in product((0, 1), repeat=length):
            weight = sum(word)
            if not 1 <= weight < length or not is_primitive(word):
                continue
            numerators = states(word)
            if numerators is None:
                holds = False
                continue
            delta = 2**length - 3**weight
            signs.add(delta > 0)
            size = abs(delta)
            top = max(abs(x) for x in numerators)
            height = Fraction(top, size)
            denominator = size // gcd(size, numerators[0])
            excess = discrepancy(word)
            a, b = excess.numerator, excess.denominator
            reduced = weight // gcd(length, weight)
            # H < 5938 2^(a/b) k^2 and H < 2^(a/b + 53) k^(31/6), by b-th and 6b-th powers
            holds = holds and (height / (HEIGHT * reduced**2)) ** b < 2**a
            holds = holds and height ** (6 * b) < 2 ** (6 * a + 318 * b) * reduced ** (
                31 * b
            )
            for forward, ones in pairs(word):
                left = (denominator * HEIGHT * reduced**2) ** b * 2**a
                right = (2**forward * 3**ones) ** b
                holds = holds and left > right
                worst = max(worst, Fraction(right, left))
            count += 1
    checker.check(
        f'H < 5938 2^D k^2, H < 2^(D + 53) k^(31/6) and the floor on all {count} primitive words, n <= {limit}',
        holds and signs == {True, False},
        f'largest (2^L 3^b / (q 5938 2^D k^2))^(den D) = {float(worst):.3g}',
    )


def seam_words(length: int, weight: int) -> list[tuple[int, tuple[int, ...]]]:
    """Return (r, word) for the balanced word (r = 0) and its unit seam moves (r = 1)."""
    places = [i * length // weight for i in range(weight)]
    result = [(0, tuple(1 if i in places else 0 for i in range(length)))]
    for i in range(weight):
        for move in (-1, 1):
            moved = [*places[:i], places[i] + move, *places[i + 1 :]]
            extended = [*moved, moved[0] + length]
            if all(extended[j] < extended[j + 1] for j in range(weight)):
                spots = {p % length for p in moved}
                word = tuple(1 if i in spots else 0 for i in range(length))
                if is_primitive(word):
                    result.append((1, word))
    return result


def check_seams(checker: Checker, quick: bool) -> None:
    """Check 3: the floor of clause (3) on unit seam moves of balanced words."""
    end = QUICK_SEAM_END if quick else SEAM_END
    count = 0
    holds = True
    for length in range(SEAM_START, end + 1):
        for weight in range(1, length):
            if gcd(length, weight) != 1:
                continue
            for moves, word in seam_words(length, weight):
                # r + 1 <= n/(2 log2 K + 17.54) iff 2^(n/(r + 1)) >= K^2 2^17.54
                if 2 ** (100 * length) < (weight**200 * 2**1754) ** (moves + 1):
                    continue
                numerators = states(word)
                if numerators is None:
                    holds = False
                    continue
                size = abs(2**length - 3**weight)
                denominator = size // gcd(size, numerators[0])
                holds = (
                    holds
                    and (denominator * SEAM * weight**2) ** (moves + 1) > 2**length
                )
                count += 1
    checker.check(
        f'(q 189992 K^2)^(r + 1) > 2^n on all {count} seam words in range, {SEAM_START} <= n <= {end}',
        holds and count > 0,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    ln2_low, _ = ln2_enclosure(LOG_BITS)
    check_constants(checker, ln2_low)
    check_words(checker, args.quick)
    check_seams(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
