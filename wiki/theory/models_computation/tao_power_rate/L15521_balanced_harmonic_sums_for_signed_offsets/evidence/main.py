"""Check the signed expansion by odd count and exact terminal site.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15521_balanced_harmonic_sums_for_signed_offsets/evidence/main.py
Both modes take a few seconds or less with the repository tools. Use --quick
for smaller ranges. Integer and rational calculations test (1) and the
reflection of the balanced row, without testing the limits or tail estimates.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from math import comb

from tools import Checker, evidence_parser


def orbit(q, x, n):
    """Return the parity word in chronological bit order and the last site."""
    word = 0
    for i in range(n):
        if x % 2:
            word += 2**i
            x = 3 * x + q
        x //= 2
    return word, x


def direct(q, n, twice_x):
    """Sum the start weights for every count and terminal site."""
    rows = Counter()
    limit = twice_x // 2
    for x in range(-limit, limit + 1):
        if x:
            word, y = orbit(q, x, n)
            rows[word.bit_count(), y] += Fraction(1, abs(x))
    return rows


def expansion(q, n, twice_x):
    """Accumulate (1) over the possible numbers of free odd branches."""
    rows = Counter()
    for k in range(n + 1):
        bound = twice_x * 3**k // 2 ** (n + 1)
        for y in range(1, bound + 1):
            weight = Fraction(comb(n, k), 2**n * y)
            rows[k, y] += weight
            rows[k, -y] += weight

    for j in range(n):
        t = n - 1 - j
        for r in range(t + 1):
            # At this correction k - J_j(y) = r + 1. Floor twice the
            # cutoff so that both boundaries are exact integer tests.
            cutoff = twice_x * 3 ** (r + 1) // 2 ** (n - j)
            bound = (cutoff + q) // 2
            factor = Fraction(comb(t, r), 2 ** (t + 1))
            for y in range(-bound, bound + 1):
                if not y:
                    continue
                word, z = orbit(q, y, j)
                key = r + 1 + word.bit_count(), z
                shift = 2 * y - q
                if shift % 3 == 0 and abs(shift) <= cutoff:
                    rows[key] += factor * Fraction(6, abs(shift))
                if 2 * abs(y) <= cutoff:
                    rows[key] -= factor / abs(y)
    return rows


def reflection(n):
    """Compare the two positive representatives of each balanced word."""
    words = set()
    for x in range(1, 2**n):
        word, _ = orbit(1, x, n)
        if word.bit_count() == n // 2:
            reflected, _ = orbit(-1, 2**n - x, n)
            if word != reflected:
                return False
            words.add(word)
    return len(words) == comb(n, n // 2)


def main():
    """Check each entire table, including cancellations outside its support."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    offsets = (1, 7) if args.quick else (1, 5, 7, 25)
    depth = 4 if args.quick else 7
    count = 0
    for q in offsets:
        for n in range(depth + 1):
            for twice_x in (1, 3, 26, 2 ** (n + 1)):
                check.check(
                    f'signed expansion at q={q}, N={n}, 2X={twice_x}',
                    direct(q, n, twice_x) == expansion(q, n, twice_x),
                )
                count += n + 1
    check.check('all count rows', count == (120 if args.quick else 576), str(count))
    for n in range(2, 2 * depth + 1, 2):
        check.check(f'reflection of all balanced words at length {n}', reflection(n))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
