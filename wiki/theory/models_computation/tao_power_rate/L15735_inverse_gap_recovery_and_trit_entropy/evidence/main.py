"""Check simultaneous padding, the gap and trit identity, and the signed moments.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15735_inverse_gap_recovery_and_trit_entropy/evidence/main.py
from the repository root with Python and the shared tools.
Use all positive compositions through total 13 (9 with --quick).
Exact integer checks take a few seconds. They do not test the asymptotic bounds.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from itertools import combinations, pairwise

from tools import Checker, evidence_parser


def record(gaps: tuple[int, ...]) -> list[int]:
    """Compute the residues from inverse durations without the forward word."""
    values = [0]
    numerator = 0
    duration = 0
    for i, gap in enumerate(gaps):
        duration += gap
        numerator = (numerator << gap) + 3**i
        modulus = 3 ** (i + 1)
        values.append(numerator * pow(2, -duration, modulus) % modulus)
    return values


def numerator(word: int) -> int:
    """Append the forward bits starting at position zero."""
    value = 0
    for i in range(word.bit_length()):
        if word & (1 << i):
            value = 3 * value + (1 << i)
    return value


def padding(checker: Checker, limit: int) -> None:
    """Compare the entire forward class with competitors at all earlier durations."""
    candidates = defaultdict(list)
    changes = {0: 0}
    shorter = tied = long_error = 0
    for s in range(1, limit + 1):
        classes = defaultdict(set)
        for word in range(1 << s):
            n = word.bit_count()
            classes[n, numerator(word) % (3**n)].add(word)
            if word % 2:
                positions = [s] + [i for i in reversed(range(s)) if word & (1 << i)]
                gaps = tuple(a - b for a, b in pairwise(positions))
                candidates[n, record(gaps)[-1]].append((word, gaps))
        high = 1 << (s - 1)
        previous, changes = changes, {}
        for (n, residue), words in classes.items():
            change = min(words) < high <= max(words)
            for word in words:
                changes[word] = s if change else previous[word % high]
            if not n:
                continue
            a = residue * pow(2, -s, 3**n) % (3**n)
            rivals = {w << (s - sum(g)): g for w, g in candidates[n, a]}
            if rivals.keys() != words:
                raise ArithmeticError(f'class mismatch at {(s, n, residue)}')
            for word in words:
                if not word % 2:
                    continue
                last = changes[word]
                kept = max(0, n - last)
                for other, gaps in rivals.items():
                    if word == other:
                        continue
                    missing = s - sum(gaps)
                    if missing >= last or word >> last != other >> last:
                        raise ArithmeticError(f'padding at {(s, word, other)}')
                    if gaps[:kept] != rivals[word][:kept]:
                        raise ArithmeticError(f'inverse prefix at {(s, word, other)}')
                    shorter += missing > 0
                    tied += missing == 0
                    long_error += missing > n
    checker.check('equal and shorter competitors', shorter > tied > 0)
    checker.check('duration error beyond the number of gaps', long_error > 0)
    print(
        f'{shorter} shorter, {tied} distinct tied, {long_error} shorter by more than the count'
    )


def composition_law(checker: Checker, limit: int) -> None:
    """Use joint atom sizes and compare centered integer sums at all cuts."""
    rows = 0
    for s in range(1, limit + 1):
        for n in range(1, s + 1):
            records = []
            for cuts in combinations(range(1, s), n - 1):
                gaps = tuple(b - a for a, b in zip((0, *cuts), (*cuts, s), strict=True))
                records.append((gaps, record(gaps)))
            for m in range(n):
                r = n - m
                first = Counter((g[0], a[m + 1]) for g, a in records)
                following = Counter((g[m], a[m]) for g, a in records)
                if sorted(first.values()) != sorted(following.values()):
                    raise ArithmeticError(f'exchange at {(s, n, m)}')
                centered = [n * sum(g[m:]) - r * s for g, _ in records]
                variance = len(records) * r * m * s * (s - n)
                third = variance * (n - 2 * r) * (2 * s - n)
                if sum(centered) or (n + 1) * sum(x**2 for x in centered) != variance:
                    raise ArithmeticError(f'mean or variance at {(s, n, m)}')
                if (n + 1) * (n + 2) * sum(x**3 for x in centered) != third:
                    raise ArithmeticError(f'signed third moment at {(s, n, m)}')
                rows += 1
    checker.check(
        'all gap positions on all layers',
        rows == limit * (limit + 1) * (limit + 2) // 6,
    )
    print(f'{rows} joint frequency and centered moment comparisons')


def main() -> int:
    """Check the deterministic steps of the entropy calculation."""
    args = evidence_parser(__doc__).parse_args()
    limit = 9 if args.quick else 13
    checker = Checker()
    padding(checker, limit)
    composition_law(checker, limit)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
