"""Exact parity lists for families of affine starts with one shared input.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16221_simultaneous_parity_counts_for_affine_starts/evidence/main.py
Allow two seconds. The finite checks exercise the separate steps of the proof.
"""

from __future__ import annotations

from collections import Counter
from itertools import combinations
from math import comb

from tools import Checker, collatz_t, evidence_parser


def word(x: int, n: int) -> int:
    """Store the next n parities starting with the low bit."""
    result = 0
    for i in range(n):
        result |= (x % 2) << i
        x = collatz_t(x)
    return result


def likelihood(words: list[list[int]], n: int) -> bool:
    """Compare the likelihood identities with sums over the common input."""
    for first in words:
        if len(set(first)) != 2**n:
            return False
        tilted = Counter()
        for w in first:
            tilted[w.bit_count()] += 3 ** w.bit_count()
        if any(tilted[k] != comb(n, k) * 3**k for k in range(n + 1)):
            return False
    for left, right in combinations(words, 2):
        # Integrate the square root divided by the single-step factors.
        score = sum(
            3 ** (u & v).bit_count() << (u ^ v).bit_count()
            for u, v in zip(left, right, strict=True)
        )
        if score != 4**n:
            return False
    return True


def collisions(b: int, a: int, t: int) -> bool:
    """Directly count equal words given each possible prefix of the input."""
    length = 3 * b
    n = t + length
    slopes = range(2**b + 1, 2 ** (b + 1), 2)
    rows = [[word(1 + (v % 3) + a * v * z, n) for z in range(2**n)] for v in slopes]
    if not likelihood(rows, n):
        return False
    for z0 in range(2**t):
        columns = [row[z0 :: 2**t] for row in rows]
        initial = [(col[0] % (1 << t)).bit_count() for col in columns]
        speeds = [a * v * 3**k for v, k in zip(slopes, initial, strict=True)]
        for i, j in combinations(range(len(slopes)), 2):
            jump = abs(speeds[i] - speeds[j])
            spacing = jump & -jump
            if spacing and spacing < 2**b:
                equal = sum(
                    x >> t == y >> t
                    for x, y in zip(columns[i], columns[j], strict=True)
                )
                if equal not in (0, spacing):
                    return False
        for col in columns:
            if sum(9 ** (w >> t).bit_count() for w in col) != 10**length:
                return False
    return True


def main() -> int:
    """Check parity, changes of law, collisions, and entropy."""
    evidence_parser(__doc__ or 'Check affine starts.', quick=False).parse_args()
    checker = Checker()
    for a in (1, 9):
        checker.check(
            f'Common slope factor {a}', all(collisions(3, a, t) for t in range(4))
        )
    checker.check('Entropy bound', 100**300 < (1 << 25) * 99**297)
    checker.check('Exponential savings', 2 * 3**3 < 4**3 and 5**3 < 2**7)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
