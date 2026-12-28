"""Check the terminal sum argument and constants in L16051.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L16051_occupation_of_disconnected_bands/evidence/main.py
Quick mode (--quick) uses seven odd returns. Full mode adds eight returns.
Both check finite binary moments and compare logarithms using Python integers,
fractions and tools in a few seconds or less. No nontrivial positive cycle,
analytic moment bound or asymptotic window estimate is tested.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb

from tools import Checker, evidence_parser


def logarithm(x: F) -> tuple[F, F]:
    """Enclose the natural logarithm for x greater than one."""
    r = (x - 1) / (x + 1)
    low = sum((2 * r**j / j for j in range(1, 120, 2)), F(0))
    return low, low + 2 * r**121 / (121 * (1 - r**2))


def constants(check: Checker) -> None:
    """Check both sides of the reduced denominator comparison."""
    lower, upper = logarithm(F(2))
    theta = logarithm(F(3))[0] / upper
    check.check('rotation', theta > F('1.584962'))
    cost = F('0.4901') * F('1.0005') / theta
    eta = F(2, 10**6)
    bound = F('0.31')
    check.check('elementary range', cost + 2 * eta < bound)
    for k, h, cap, gap in [(3, 6, '2.148251', '0.6647'), (4, 10, '2.504739', '0.7750')]:
        weight = logarithm(F(4**h, comb(2 * h, h)))[1] / lower
        check.check(f'central coefficient {h}', weight < F(cap))
        check.check(
            f'reduced block {k}',
            cost * F(cap) + 4 * h * eta < F(gap) < 1 - 3 * eta - bound,
        )
        bound = F(gap) / k
    check.check('contradiction', bound < F(19, 98))
    check.check('exception encoding', 738 * (5 * 10**8) ** 2 < 2**70)


def sums(check: Checker, n: int, height: int, bits: int) -> tuple[int, ...]:
    """Compare pairs with identical level multiplicities at every date."""
    classes = defaultdict(dict)
    paths = dyadic = 0
    for start in range(1, 2**bits, 2):
        x = start
        levels = []
        steps = []
        for _ in range(n):
            level = x.bit_length() - 1
            levels.append(level)
            value = 3 * x + 1
            gap = (value & -value).bit_length() - 1
            x = value >> gap
            steps.append(gap + x.bit_length() - 1 - level)
        if x >= 2 ** (height + 1):
            continue
        paths += 1
        dyadic += max(levels) > height
        classes[tuple(steps)][x] = levels

    check.check(f'terminal size {n}', 2 ** (height + 2) < 3**n)
    pairs = collisions = 0
    for steps, rows in classes.items():
        seen = {}
        for x, y in combinations_with_replacement(rows, 2):
            key = tuple(tuple(sorted(column)) for column in zip(rows[x], rows[y]))
            value = (x << (height + 1 - x.bit_length())) + (
                y << (height + 1 - y.bit_length())
            )
            if key in seen:
                collisions += 1
                check.check(
                    f'terminal equality {n}, {steps}, {x}, {y}', seen[key] == value
                )
            seen[key] = value
            pairs += 1
    return len(classes), paths, dyadic, pairs, collisions


def binary_moments(check: Checker) -> None:
    """Count equal sums of ordered tuples on full and restricted cubes."""
    cube = list(product(range(2), repeat=3))
    for rows in (cube, cube[:5], cube[::2]):
        counts = Counter({(0, 0, 0): 1})
        for h in range(1, 11):
            next_counts = Counter()
            for (a, b, c), number in counts.items():
                for x, y, z in rows:
                    next_counts[a + x, b + y, c + z] += number
            counts = next_counts
            if h in (6, 10):
                left = 4 ** (3 * h) * sum(v * v for v in counts.values())
                right = len(rows) ** (2 * h) * comb(2 * h, h) ** 3
                check.check(
                    f'binary moment {h}, {len(rows)}',
                    left == right if rows == cube else left > right,
                )


def main() -> int:
    """Check every declared finite grid and the analytic margins."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    constants(check)
    binary_moments(check)
    cases = [(7, 8, 13, (16, 2011, 1844, 1828, 1))]
    if not args.quick:
        cases.append((8, 10, 14, (19, 5123, 4472, 18272, 79)))
    for n, height, bits, expected in cases:
        actual = sums(check, n, height, bits)
        check.check(f'coverage {n}', actual == expected)
        print('returns, classes, paths, dyadic paths, pairs, collisions', n, *actual)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
