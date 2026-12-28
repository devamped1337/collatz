"""Compare forward columns and inverse rows and separate finite inverse trees.

Run from the repository root with the repository environment.
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15475_two_shifts_on_the_positive_indices/evidence/main.py
Use integers and exact fractions. Full mode uses eight steps and six trits,
quick mode four steps and three trits. Each takes a few seconds or less.
Finite trees and columns do not certify infinite operator properties.
"""

from fractions import Fraction
from functools import cache

from tools import Checker, evidence_parser


def children(y):
    yield 2 * y
    if y % 3 == 2:
        yield (2 * y - 1) // 3


@cache
def inverse(y, n, alpha):
    """Iterate the corrected row and its uncorrected counterpart."""
    if not n:
        return 1, 1
    p = 1 / (1 + Fraction(3) ** (alpha + 1))
    a, b = inverse(2 * y, n - 1, alpha)
    a *= (1 - p) * Fraction(2 * y + 1, 2 * y + 2) ** alpha
    b *= 1 - p
    if y % 3 == 2:
        c, d = inverse((2 * y - 1) // 3, n - 1, alpha)
        a += 3 * p * c
        b += 3 * p * d
    return a, b


def columns(check, start, depth, alpha):
    """Sum exact squared column weights by iterating all possible sources."""
    limit = 48
    t = Fraction(3) ** (-alpha)
    q = 3 / (3 + t)
    radius_squared = Fraction(2) ** alpha / q
    tests = 0
    for n in range(depth + 1):
        actual = [0] * (limit + 1)
        plain = [0] * (limit + 1)
        for x in range(start, (limit << n) + 1):
            y = x
            j = 0
            for _ in range(n):
                j += y % 2
                y = (3 * y + 1) // 2 if y % 2 else y // 2
                if y < start:
                    break
            if start <= y <= limit:
                actual[y] += Fraction(x + 1, y + 1) ** alpha / radius_squared**n
                plain[y] += q**n * t**j
        for y in range(start, limit + 1):
            if (actual[y], plain[y]) != inverse(y, n, alpha):
                check.check('column comparison', False, str((start, alpha, y, n)))
                return
            tests += 1
    check.check(f'columns from {start}, exponent {alpha}', True, f'{tests} comparisons')


def separate(check, start, k):
    """Build unordered child signatures without seeing the parity of a child."""
    labels = {}

    @cache
    def signature(y, depth):
        if not depth:
            return 0
        key = tuple(sorted(signature(x, depth - 1) for x in children(y)))
        return labels.setdefault(key, len(labels) + 1)

    for j in range(1, k + 1):
        classes = {}
        for y in range(start, start + 3**j):
            key = signature(y, 3 * j)
            value = y if y % 3 else 0
            if classes.setdefault(key, value) != value:
                check.check('unit separation', False, str((start, j, y, classes[key])))
                return
    check.check(f'unit separation from {start} through {k} trits', True)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    for start in (1, 3):
        for alpha in (-2, 0, 1):
            columns(check, start, 4 if args.quick else 8, alpha)
        separate(check, start, 3 if args.quick else 6)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
