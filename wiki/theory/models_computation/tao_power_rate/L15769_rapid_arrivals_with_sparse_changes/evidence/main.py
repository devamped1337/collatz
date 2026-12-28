"""Compute inverse block counts and compare with actual short inverse trees.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15769_rapid_arrivals_with_sparse_changes/evidence/main.py
from the repository root. Uses integer arithmetic and the shared tools.
Allow a few seconds. Both modes check both full block certificates.
"""

from __future__ import annotations

from collections import Counter
from itertools import combinations

from tools import Checker, evidence_parser


def block(
    checker: Checker,
    a: int,
    d: int,
    h: int,
    budget: int,
    bits: int,
    exponent: int,
    minimum: int,
) -> None:
    """Compare the doubling recurrence with the entire sum over gaps."""
    modulus = a**d
    reduced = modulus // a
    units = [x for x in range(modulus) if x % a]
    old = {u: [1] * (budget + 1) for u in units}
    comparisons = 0
    for depth in range(1, h + 1):
        new = {u: [0] for u in units}
        for b in range(1, budget + 1):
            for u in units:
                doubled = (2 * u) % modulus
                value = new[doubled][b - 1]
                digit, remainder = divmod(doubled - 1, a)
                if remainder == 0 and digit % a:
                    value += min(old[digit + k * reduced][b - 1] for k in range(a))
                new[u].append(value)
        # Sum over all gaps from each root, reducing only after division.
        lower = {
            x: [
                min(row)
                for row in zip(
                    *(old[u] for u in range(x, modulus, reduced)), strict=True
                )
            ]
            for x in range(reduced)
            if x % a
        }
        for u in units:
            totals = [0] * (budget + 1)
            for g in range(1, budget + 1):
                num = (u << g) - 1
                if num % a == 0 and num % (a * a):
                    children = lower[(num // a) % reduced]
                    for b in range(g, budget + 1):
                        totals[b] += children[b - g]
            if totals != new[u]:
                raise ArithmeticError(f'gap sum at {a}, {depth}, {u}')
            comparisons += len(totals)
        old = new
    result = min(row[-1] for row in old.values())
    checker.check(f'{a} block minimum over {len(units)} classes', result == minimum)
    checker.check(f'{a} distinct word quota', result >= 1 << exponent)
    checker.check(f'{a} strict endpoint slack', 1 << budget < (a**h << bits))
    print(f'{comparisons} entries compared, minimum {result}')


def paths(a: int, c: int, y: int, depth: int, limit: int) -> Counter[int]:
    """Enumerate all short paths by composing affine maps in one step."""
    result = Counter()
    seen = set()
    for h in range(depth, limit + 1):
        for cuts in combinations(range(1, h), depth - 1):
            offset = sum(a ** (depth - 1 - i) << j for i, j in enumerate((0, *cuts)))
            n, rem = divmod((y << h) - c * offset, a**depth)
            if rem or n % a == 0:
                continue
            if n <= 0 or n in seen:
                raise ArithmeticError(f'bad start at {a}, {c}, {y}, {h}, {n}')
            seen.add(n)
            x = n
            for g, end in zip((0, *cuts), (*cuts, h), strict=True):
                numerator = a * x + c
                if numerator & -numerator != 1 << (end - g):
                    raise ArithmeticError(f'wrong gap from {x}')
                x = numerator >> (end - g)
            if x != y:
                raise ArithmeticError(f'wrong target from {n}')
            result[h] += 1
    return result


def short_trees(checker: Checker, a: int, d: int, limit: int) -> None:
    """Compare counts before any lift ambiguity can affect a path."""
    modulus = a**d
    depth = d - 1
    total = 0
    for c in (-1, 1, 7):
        for u in range(1, modulus):
            if u % a == 0:
                continue
            y = (c * u) % modulus + 200 * modulus
            if y % 2 == 0:
                y += modulus
            expected = Counter()
            stack = [(u, 0, 0)]
            while stack:
                x, i, h = stack.pop()
                if i == depth:
                    expected[h] += 1
                    continue
                for g in range(1, limit - h + 1):
                    parent, rem = divmod((x << g) - 1, a)
                    if rem == 0 and parent % a:
                        stack.append((parent, i + 1, h + g))
            actual = paths(a, c, y, depth, limit)
            if expected != actual:
                raise ArithmeticError(f'short tree at {a}, {c}, {u}')
            total += actual.total()
    checker.check(f'{a} all short paths by exact gap total', total > 0)
    print(f'{total} short paths for multiplier {a}')


def main() -> int:
    """Check both certificates and the residue interpretation."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    block(checker, 3, 4, 32, 113, 63, 38, 286961330835)
    block(checker, 5, 3, 16, 142, 105, 27, 135078377)
    limit = 8 if args.quick else 16
    short_trees(checker, 3, 4, limit)
    short_trees(checker, 5, 3, limit)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
