"""Check the five rank thresholds and two weighted residue formulas.

Run from the repository root with
uv run --no-sync python wiki/theory/g2_divergence/L16054_affine_dimension_of_aligned_blocks/evidence/main.py
Allow a few seconds using the repository tools, Python integers, and
fractions. Use --quick for 16 rather than 64 starts in each family.
These finite examples do not test the asymptotics or infinite followers.
"""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import pairwise, product
from math import prod

from tools import Checker, evidence_parser


def thresholds(check: Checker) -> None:
    """Test the five strict affine dimension comparisons by an upper bound on h."""
    check.check('9/8 bound', 9**5473 < 2**17349)
    h = Q(930, 5473)
    rows = ((1, Q('.361'), 3), (1, 9, 6), (4, 62, 12), (100, 120, 19), (None, 28, 19))
    for c, length, count in rows:
        cost = h + (Q(1, 2 * c) if c else 0)
        check.check(
            f'{count} blocks at {length}',
            3 * length - h > (count - 2) * (1 + length) * cost,
        )


def octal(start: int, m: int) -> bool:
    """Test all coefficient vectors on five windows of two consecutive blocks."""
    q = 9**m // 8**m
    modulus = 8 ** (2 * m)
    x = [start]
    for _ in range(6 * m):
        x.append(x[-1] + x[-1] // 8)
    seen = set()
    for u in product(range(q), repeat=5):
        total = sum(a * (x[j * m] - 7) for j, a in enumerate(u))
        if total in seen:
            return False
        seen.add(total)
        carry = 0
        for i in range(2 * m):
            digit = sum(a * (x[j * m + i] % 8) for j, a in enumerate(u))
            carry = 9 * carry + 8**i * digit
        if (9 ** (2 * m) * (total + 7 * sum(u)) - carry) % modulus:
            return False
    return len(seen) == q**5


def shortcut(start: int, m: int) -> int:
    """Recover mixed-radix sums from grouped words on a finite trajectory."""
    n = 5
    x = start
    heights, words = [x + 2**m], []
    for _ in range(18):
        bits = []
        for _ in range(m):
            bits.append(x % 2)
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        words.append(tuple(bits))
        heights.append(x + 2**m)
    selected = []
    for j in sorted(range(len(heights) - n), key=heights.__getitem__):
        if not selected or heights[j] >= 2 * heights[selected[-1]]:
            selected.append(j)
    if len(selected) < 2:
        return 0

    modulus = 2 ** (m * n)
    radices = [heights[b] // heights[a] for a, b in pairwise(selected)]
    if heights[selected.pop()] >= modulus:
        return -1
    deposits = {
        w: sum(bit * 2**s * 3 ** sum(w[s + 1 :]) for s, bit in enumerate(w))
        for w in set(words)
    }
    seen = set()
    counts = [sum(w) for w in words]
    for u in product(*(range(q) for q in radices)):
        total = sum(a * heights[j] for a, j in zip(u, selected))
        if total in seen:
            return -1
        seen.add(total)
        recovered = 2**m * sum(u)
        for i in range(n):
            weights = [sum(counts[j : j + i + 1]) for j in selected]
            high = max(weights)
            groups = dict.fromkeys(deposits, 0)
            for j, a, k in zip(selected, u, weights):
                groups[words[j + i]] += a * 3 ** (high - k)
            recovered -= (
                2 ** (m * i)
                * pow(3, -high, modulus)
                * sum(a * deposits[w] for w, a in groups.items())
            )
        if recovered % modulus != total:
            return -1
    return len(seen) if len(seen) == prod(radices) else -1


def main() -> int:
    """Run the threshold and finite path checks."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    thresholds(check)
    limit = 16 if args.quick else 64
    check.check(
        f'octal sums at {limit} starts',
        all(octal(x, m) for x in range(8, 8 + limit) for m in (6, 10)),
    )
    tests = [shortcut(x, m) for x in range(1, limit + 1) for m in (3, 4, 5)]
    check.check('all mixed sums recovered', min(tests) >= 0)
    expected = (13, 31) if args.quick else (142, 1096)
    check.check(
        'mixed path and coefficient counts',
        (sum(t > 0 for t in tests), sum(tests)) == expected,
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
