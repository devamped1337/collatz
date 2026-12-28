"""Test moving trit readings and conditional gap sampling.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15712_moving_trits_and_sparse_lists/evidence/main.py
from the repository root with Python and the shared tools.
The full run takes a few seconds. Use --quick for shorter words.
The finite tests do not certify the asymptotic estimates.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import accumulate, product

from tools import Checker, evidence_parser

Word = tuple[int, ...]


def record(word: Word) -> int:
    """Compute the trits directly from partial durations."""
    modulus = 3 ** len(word)
    return (
        sum(3**i * pow(2, -t, modulus) for i, t in enumerate(accumulate(word)))
        % modulus
    )


def windows(checker: Checker, n: int) -> None:
    """Evaluate signed characters and every cut of a finite record."""
    offsets = (1, n // 2, n)
    frequencies = (-2, 1, 3)
    multiplier = sum(a * 3 ** (n - b) for a, b in zip(frequencies, offsets))
    modulus = 3**n
    cuts = 0
    characters = 0
    for word in product(range(1, 4), repeat=n):
        z = record(word)
        phase = sum(
            a * record(word[:b]) * 3 ** (n - b) for a, b in zip(frequencies, offsets)
        )
        if (phase - multiplier * z) % modulus:
            raise ArithmeticError(word)
        characters += 1
        for j in range(1, n):
            a = sum(word[:j])
            numerator = sum(
                3**i * 2 ** (a - t) for i, t in enumerate(accumulate(word[:j]))
            )
            lo = z % 3**j
            shift, rem = divmod(numerator - (lo << a), 3**j)
            high = ((z - lo) // 3**j) << a
            if rem or (high - shift - record(word[j:])) % 3 ** (n - j):
                raise ArithmeticError((word, j))
            cuts += 1
    checker.check('signed character reduction', characters == 3**n)
    checker.check('translated block cuts', cuts == (n - 1) * characters)
    print(f'{characters} signed characters, {cuts} cuts')


def sampling(checker: Checker, r: int) -> None:
    """Resample independent uniform gaps through all state transitions."""
    edges: dict[int, Counter[tuple[int, int]]] = defaultdict(Counter)
    incoming: Counter[int] = Counter()
    for block in product(range(1, 5), repeat=r + 1):
        y = record(block[:r])
        shifted = record(block[1:])
        edges[y][block[0], shifted] += 1
        incoming[shifted] += 1
    checker.check(
        'stationary trit flow', incoming == {y: c.total() for y, c in edges.items()}
    )

    cancellations = 0
    ambiguous = 0
    for start in edges:
        law: dict[tuple[int, Word], Fraction] = {(start, ()): Fraction(1)}
        for _ in range(r):
            lifted: dict[tuple[int, Word], Fraction] = defaultdict(Fraction)
            for (y, word), mass in law.items():
                counts = edges[y]
                gaps: Counter[int] = Counter()
                for (g, _), count in counts.items():
                    gaps[g] += count
                for (g, v), count in counts.items():
                    # Divide each transition by the probability of its gap.
                    lifted[v, (*word, g)] += mass * Fraction(count, gaps[g])
            law = lifted
        sums: dict[Word, Fraction] = defaultdict(Fraction)
        for (_, word), mass in law.items():
            if record(word) != start:
                raise ArithmeticError((start, word))
            sums[word] += mass
        for word, mass in sums.items():
            if not 0 < mass <= 1:
                raise ArithmeticError((start, word, mass))
            cancellations += 1
        ambiguous += len(sums) > 1
    checker.check('multiple compatible words', ambiguous > 0)
    checker.check('cancellation bound', cancellations > len(edges))
    print(f'{len(edges)} states, {cancellations} compatible words')


def main() -> int:
    """Check exact residues and rational conditional weights."""
    quick = evidence_parser(__doc__).parse_args().quick
    checker = Checker()
    windows(checker, 5 if quick else 8)
    sampling(checker, 2 if quick else 4)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
