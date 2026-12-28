"""Check finite identities and the first-occurrence construction for L15351.

From the repository root run
nice -n 19 uv run --no-sync python wiki/theory/g2_divergence/L15351_partition_cost_of_algebraic_parity_words/evidence/main.py

Allow a few seconds. Python integers and fractions, standard library and tools.
Check all binary words through length 9 (quick 6), every split, and all legal
repeated-factor test lengths and tile widths. Also check finite prefixes from
a square root of 17 at two. These test steps of (a) to (d), not the Subspace
Theorem, independence of sequences, or any asymptotic claim.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import pairwise, product
from math import gcd

from tools import Checker, evidence_parser


def intercept(word: str, q: int) -> Fraction:
    """Read the inverse intercept by composing the branches backwards."""
    z = Fraction(0)
    for bit in reversed(word):
        z = (2 * z + 1) / q if bit == '1' else 2 * z
    return z


def strip(n: int, base: int) -> int:
    """Remove the prime divisors of base from a positive integer."""
    while (common := gcd(n, base)) > 1:
        n //= common
    return n


def first_pieces(word: str, width: int) -> list[str]:
    """Copy the subdivision of the union of first occurrences to the tiles."""
    intervals = []
    for i in range(0, len(word), width):
        tile = word[i : i + width]
        start = word.index(tile)
        intervals.append((start, start + len(tile)))
    cuts = sorted({point for pair in intervals for point in pair})
    return [
        word[a:b]
        for start, end in intervals
        for a, b in pairwise(cuts)
        if start <= a < b <= end
    ]


def check_partitions(chk: Checker, words: list[str]) -> None:
    """Include overlaps and shorter final tiles."""
    count = 0
    tight = 0
    for word in words:
        n = len(word)
        for m in range(2, n):
            p = len({word[i : i + m] for i in range(n - m + 1)})
            if p == n - m + 1:
                continue
            for width in range(1, m // 2 + 1):
                pieces = first_pieces(word, width)
                cost = sum(map(len, set(pieces)))
                if ''.join(pieces) != word or cost > p + 2 * width - 2:
                    chk.check(f'partition {word}, m={m}, width={width}', False)
                    return
                count += 1
                tight += cost == p + 2 * width - 2
    chk.check(f'{count} first-occurrence partitions, {tight} tight', tight > 0)


def check_words(chk: Checker, words: list[str], q: int, c: int) -> None:
    """Compare inverse composition, the gap sum, and actual forward steps."""
    values = {word: intercept(word, q) for word in ['', *words]}
    splits = 0
    for word in words:
        n = len(word)
        z = values[word]
        ones = [i for i, bit in enumerate(word) if bit == '1']
        k = len(ones)
        numerator = sum(2**s * q ** (k - 1 - j) for j, s in enumerate(ones))
        if q**k * z != numerator or numerator >= q**n:
            chk.check(f'gap numerator {word}, q={q}', False)
            return
        if numerator and strip(numerator, 2 * q) != strip(z.numerator, 2 * q):
            chk.check(f'stripped numerator {word}, q={q}', False)
            return
        for i in range(n + 1):
            left = word[:i]
            slope = Fraction(2**i, q ** left.count('1'))
            if z != values[left] + slope * values[word[i:]]:
                chk.check(f'split {word} at {i}, q={q}', False)
                return
            splits += 1
        # Start at the canonical residue, then keep a signed lift as well.
        residue = -c * z.numerator * pow(z.denominator, -1, 2**n) % (2**n)
        d = 7
        for y in (d * residue, d * residue - 2**n):
            start = y
            for bit in word:
                if y % 2 != int(bit):
                    chk.check(f'parity {word}, q={q}, c={c}', False)
                    return
                y = (q * y + c * d) // 2 if y % 2 else y // 2
            if q**k * start + c * d * numerator != 2**n * y:
                chk.check(f'endpoint {word}, q={q}, c={c}', False)
                return
    chk.check(f'q={q}, c={c}, {len(words)} words and {splits} splits', splits > 0)


def check_algebraic(chk: Checker, n: int, q: int, c: int) -> None:
    """Lift the root congruent to 1 modulo four, then read its parities."""
    x = 1
    for i in range(2, n):
        if (x * x - 17) % 2 ** (i + 2):
            x += 2**i
    chk.check(f'root modulo 2^{n + 1}', (x * x - 17) % 2 ** (n + 1) == 0)
    y = x
    word = ''
    for i in range(1, n + 1):
        word += str(y % 2)
        y = (q * y + c) // 2 if y % 2 else y // 2
        z = intercept(word, q)
        if (x * z.denominator + c * z.numerator) % 2**i:
            chk.check(f'root prefix {i}, q={q}, c={c}', False)
            return
    chk.check(f'q={q}, c={c}, {n} root prefixes with both bits', set(word) == set('01'))


def main() -> int:
    """Run every finite check."""
    args = evidence_parser(__doc__ or 'Check L15351.').parse_args()
    chk = Checker()
    limit = 6 if args.quick else 9
    words = [
        ''.join(bits) for n in range(1, limit + 1) for bits in product('01', repeat=n)
    ]
    check_partitions(chk, words)
    for q, c in ((3, 1), (5, -1), (15, -3)):
        check_words(chk, words, q, c)
        check_algebraic(chk, 32 if args.quick else 128, q, c)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
