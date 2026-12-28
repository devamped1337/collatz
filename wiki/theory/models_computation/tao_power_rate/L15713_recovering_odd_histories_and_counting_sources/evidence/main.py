"""Check inverse weights, scaled sources, and common parity prefixes.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15713_recovering_odd_histories_and_counting_sources/evidence/main.py
from the repository root with Python and the shared tools.
The full run takes a few seconds. Use --quick for smaller samples.
All gap sums here are finite, with an explicit gap cap.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from itertools import accumulate, product

from tools import Checker, evidence_parser

Word = tuple[int, ...]


def inverse(y: int, word: Word) -> int | None:
    """Test eligibility by actual integer divisions."""
    for g in word:
        y, rem = divmod((y << g) - 1, 3)
        if rem:
            return None
    return y


def offsets(word: Word) -> tuple[Fraction, Fraction]:
    """Compute both factors directly from partial gap sums."""
    terms = [Fraction(3**i, 1 << t) for i, t in enumerate(accumulate(word))]
    return 3 * terms[-1], sum(terms, Fraction())


def models(checker: Checker, k: int) -> None:
    """Compare the direct marginal with the shifted price on the parent."""
    words = list(product(range(1, 6), repeat=k))
    rows: dict[int, list[Word]] = defaultdict(list)
    for w in words:
        _, u = offsets(w)
        residue = (u.numerator * pow(u.denominator, -1, 3**k)) % 3**k
        rows[residue].append(w)

    comparisons = 0
    empty = 0
    for y in range(1, 2 * 3**k, 2):
        legal = [w for w in words if inverse(y, w) is not None]
        if legal != rows[y % 3**k]:
            raise ArithmeticError(y)
        for t in (0, 2, 5):
            mass: dict[int, Fraction] = defaultdict(Fraction)
            for w in legal:
                m, u = offsets(w)
                mass[w[0]] += m / ((1 << t) + u)
            for g in range(1, 6):
                parent = inverse(y, (g,))
                if parent is None:
                    continue
                price = Fraction(1 + (1 << (t + g)), 3)
                total = Fraction()
                for tail in product(range(1, 6), repeat=k - 1):
                    if inverse(parent, tail) is not None:
                        m, u = offsets(tail)
                        total += m / (price + u)
                if total != mass[g]:
                    raise ArithmeticError((y, t, g, total, mass[g]))
                empty += total == 0
                comparisons += 1
    checker.check(
        'unique legal residue per word', sum(map(len, rows.values())) == len(words)
    )
    checker.check('parent with no continuation', 0 < empty < comparisons)
    print(f'{len(words)} words, {comparisons} marginals, {empty} empty')


def shortcut(x: int) -> int:
    """Advance one parity letter."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def sources(checker: Checker, limit: int) -> None:
    """Count near matches at every possible exponent and by prefix cells."""
    hits = 0
    ties = 0
    for v in range(1, limit, 2):
        p = v.bit_length() - 1
        direct = set()
        for k in range(1, p // 2 + 1):
            y, rem = divmod(v, 4**k)
            j = y.bit_length() - 1
            if y % 2 and j >= 2 and rem * j < 4**k:
                direct.add((k, y))
        prefixes = set()
        for j in range(2, p):
            if (p - j) % 2:
                continue
            y = (v << j) >> p
            if y % 2 and ((v << j) - (y << p)) * j < 1 << p:
                prefixes.add(((p - j) // 2, y))
        if direct != prefixes:
            raise ArithmeticError((v, direct, prefixes))
        hits += len(direct)
        ties += len(direct) > 1
    checker.check('multiple distinct source heights', 0 < ties < hits)
    print(f'{hits} pairs, {ties} targets with multiple matches')


def classes(checker: Checker, h: int) -> None:
    """Check all parity and trit choices over one full block."""
    d, r = 2, 2
    step = 2**d * 3**r
    start = 17 << h
    cells: set[tuple[Word, int]] = set()
    for x in range(start, start + 2**h * 3**r):
        u, v = x, x + step
        bits = []
        for i in range(h):
            bits.append(u % 2)
            u, v = shortcut(u), shortcut(v)
            if i + 1 == d and v - u != 3 ** (sum(bits) + r):
                raise ArithmeticError((x, v, u))
        offset = u - (x >> h) * 3 ** sum(bits)
        if not 0 <= offset <= 2 * 3 ** sum(bits):
            raise ArithmeticError((x, offset))
        cells.add((tuple(bits), x % 3**r))
    checker.check('all word and residue pairs', len(cells) == 2**h * 3**r)
    print(f'{len(cells)} prescriptions')


def main() -> int:
    """Run the finite parts of the two comparisons separately."""
    quick = evidence_parser(__doc__).parse_args().quick
    checker = Checker()
    models(checker, 2 if quick else 3)
    sources(checker, 2048 if quick else 16384)
    classes(checker, 5 if quick else 8)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
