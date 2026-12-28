"""Check unit collisions, three-piece carries, and fixed-total laws.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15737_entropy_across_the_gap_threshold/evidence/main.py
from the repository root with Python and the shared tools.
The full check takes a few seconds. Use --quick for smaller ranges.
Integer tests of proof identities do not establish the asymptotic bounds.
"""

from __future__ import annotations

from collections import Counter
from itertools import combinations, product
from math import comb, prod

from tools import Checker, evidence_parser


def collisions(checker: Checker, depth: int) -> None:
    """Count unit solutions to the common-prefix collision equation."""
    pairs = hits = 0
    for b in range(1, depth + 1):
        modulus = 3**b
        order = 2 * 3 ** (b - 1)
        powers = [pow(2, j, modulus) for j in range(order)]
        units = {x for x in range(modulus) if x % 3}
        checker.check(
            f'unit cycle at {b}', set(powers) == units and powers.count(1) == 1
        )
        for difference in units:
            counts = Counter(difference * c % modulus for c in powers)
            for noise in range(modulus):
                if counts[noise] != int(noise % 3 != 0):
                    raise ArithmeticError(f'collision at {b}, {difference}, {noise}')
                pairs += 1
                hits += counts[noise]
        for masses in product(range(6), repeat=3):
            total = sum(masses)
            distinct = total**2 - sum(x * x for x in masses)
            slack = order * total**2 - modulus * distinct
            if slack < 0 or (slack == 0) != (len(set(masses)) == 1):
                raise ArithmeticError(f'noise at {b}, {masses}')
    checker.check('difference and noise pairs', pairs == (9 ** (depth + 1) - 9) // 12)
    checker.check('unit solutions', 3 * hits == 2 * pairs)
    print(f'{pairs} pairs, {hits} unit solutions')


def numerator(word: tuple[int, ...]) -> int:
    """Return the numerator over two to the total duration."""
    value = 0
    for i, gap in enumerate(word):
        value = (value << gap) + 3**i
    return value


def split_checks(word: tuple[int, ...], record: int) -> int:
    """Compare the three-piece transformed output with its two contributions."""
    splits = 0
    for m, j in combinations(range(1, len(word)), 2):
        first, middle, last = word[:m], word[m:j], word[j:]
        a, b = sum(first), sum(middle)
        low, high = 3**j, 3 ** len(last)
        top, bottom = divmod(record, low)
        u = numerator(first) * pow(2, -a, low) % low
        x, remainder = divmod(numerator(first) - (u << a), low)
        carry, residue = divmod(
            ((u - bottom) << (a + b)) + 3**m * numerator(middle), low
        )
        tail = numerator(last) * pow(2, -sum(last), high)
        if remainder or residue or ((top << (a + b)) - carry - (x << b) - tail) % high:
            raise ArithmeticError(f'transformed block at {word}, {m}, {j}')
        splits += 1
    return splits


def compositions(checker: Checker, limit: int) -> None:
    """Test all positive compositions, grouped by total and length."""
    words = splits = rows = 0
    for s in range(1, limit + 1):
        for n in range(1, s + 1):
            first = [Counter() for _ in range(n)]
            current = [Counter() for _ in range(n)]
            prefixes = [Counter() for _ in range(n + 1)]
            for cuts in combinations(range(1, s), n - 1):
                ends = (*cuts, s)
                word = tuple(b - a for a, b in zip((0, *cuts), ends, strict=True))
                value = sum(3**i << (s - end) for i, end in enumerate(ends))
                record = value * pow(2, -s, 3**n) % 3**n
                for i in reversed(range(1, n)):
                    diff = value - 3**i
                    if diff <= 0 or diff & -diff != 1 << word[i]:
                        raise ArithmeticError(f'decoding at {word}, {i}')
                    value = diff >> word[i]
                if value != 1:
                    raise ArithmeticError(f'initial numerator at {word}')
                splits += split_checks(word, record)
                tail, remainder = divmod((record << word[0]) - 1, 3)
                if remainder:
                    raise ArithmeticError(f'tail at {word}')
                for i, gap in enumerate(word):
                    first[i][word[0], tail % 3**i] += 1
                    current[i][gap, record % 3**i] += 1
                for i in range(n + 1):
                    prefixes[i][word[:i]] += 1
                words += 1

            size = comb(s - 1, n - 1)
            if first != current or prefixes[0][()] != size:
                raise ArithmeticError(f'conditional record at {s}, {n}')
            # Exponentiate the prefix entropies after multiplying by size.
            powers = [prod(c**c for c in counts.values()) for counts in prefixes]
            for i in range(1, n):
                if powers[i] ** 2 > powers[i - 1] * powers[i + 1]:
                    raise ArithmeticError(f'conditional entropy at {s}, {n}, {i}')
                for prefix, count in prefixes[i].items():
                    if count != comb(s - sum(prefix) - 1, n - i - 1):
                        raise ArithmeticError(f'completions at {s}, {n}, {prefix}')
            rows += n
    checker.check('decoded words', words == (1 << limit) - 1)
    checker.check(
        'splits into three nonempty pieces',
        splits == sum(comb(s - 1, 2) * 2 ** (s - 3) for s in range(3, limit + 1)),
    )
    checker.check('exchangeable rows', rows == comb(limit + 2, 3))
    print(f'{words} words, {splits} splits, {rows} rows')


def main() -> int:
    """Run exact finite checks at the selected depth and duration."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    depth, limit = (4, 9) if args.quick else (6, 13)
    collisions(checker, depth)
    compositions(checker, limit)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
