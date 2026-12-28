"""Check the finite image and occupation argument on six multiplier tables.

Run from the repository root with the repository environment.
uv run --no-sync python wiki/theory/g2_divergence/L16138_images_of_generalized_collatz_maps/evidence/main.py
Both modes use integer arithmetic and take a few seconds or less.
The quick run uses fewer depths. The checks do not verify the asymptotic
exponents or the universal quantifiers over maps and segments.
"""

from __future__ import annotations

from collections import Counter
from math import isqrt
from typing import NamedTuple

from tools import Checker, evidence_parser


class Rule(NamedTuple):
    """A map on positive integers indexed by the residue of a departure."""

    multipliers: tuple[int, ...]
    offsets: tuple[int, ...]

    def step(self, n: int) -> int:
        """Evaluate one branch and require a positive integer output."""
        m = len(self.multipliers)
        i = n % m
        y, rem = divmod(self.multipliers[i] * n + self.offsets[i], m)
        if rem or y < 1:
            raise ValueError('invalid branch output')
        return y

    def orbit(self, n: int, steps: int) -> list[int]:
        """Return the trajectory up to the indicated step."""
        path = [n]
        for _ in range(steps):
            path.append(self.step(path[-1]))
        return path


def digit_check(rule: Rule, r: int) -> bool:
    """Compare words, products and both correction bounds at the top cutoff."""
    m = len(rule.multipliers)
    b, largest = max(map(abs, rule.offsets)), max(rule.multipliers)
    scale, h = m**r, isqrt(r)
    words = Counter()
    total = 0
    for n in range(1, m * scale):
        path = rule.orbit(n, r)
        word = tuple(y % m for y in path[:-1])
        words[word] += 1
        a, correction = 1, 0
        for j, i in enumerate(word):
            a *= rule.multipliers[i]
            correction = rule.multipliers[i] * correction + rule.offsets[i] * m**j
        if scale * path[-1] != a * n + correction or path[-1] >= (m + b) * a:
            return False
        if abs(correction) * (m - 1) > b * (m ** (r - h) * a + scale * largest**h):
            return False
        if scale <= n < 2 * scale:
            total += a**2
    return (
        len(words) == scale
        and max(words.values()) <= m
        and total == sum(a**2 for a in rule.multipliers) ** r
    )


def visit_check(rule: Rule, r: int) -> bool:
    """Test the half-height recurrence on segments and encountered cycles."""
    m = len(rule.multipliers)
    x = m ** (r + 1) - 1
    kappa = m + max(map(abs, rule.offsets))
    bad = set()
    cycles = set()
    segments = []
    for n in range(1, x + 1):
        path = rule.orbit(n, 3 * r)
        if 2 * path[r] >= x:
            bad.add(n)
        seen = {}
        for j, y in enumerate(path):
            if y in seen:
                cycles.update(path[seen[y] : j])
                break
            seen[y] = j
        segments.append(tuple(seen))
    if len(bad) * x > 2 * m * kappa * sum(rule.multipliers) ** r:
        return False
    for segment in segments:
        high = sum(x < 2 * y <= 2 * x for y in segment)
        if high > r + len(bad):
            return False
    return sum(x < 2 * y <= 2 * x for y in cycles) <= len(bad)


def image_check(rule: Rule, r: int) -> bool:
    """Test the root-window recursion at delta=1/2 using t=2."""
    m = len(rule.multipliers)
    kappa = m + max(map(abs, rule.offsets))
    power = sum(a**2 for a in rule.multipliers)
    x = m**r
    elapsed, time_left, budget = 0, 2 * r, 0
    actual = {rule.orbit(n, time_left)[-1] for n in range(1, x + 1)}
    window = r
    while window:
        size = m**window
        time_left -= window
        elapsed += 1
        exceptional = set()
        for n in range(1, size + 1):
            y = rule.orbit(n, window)[-1]
            if y * y >= size:
                exceptional.add(n)
        if len(exceptional) * size > m * kappa**2 * power**window:
            return False
        budget += len(exceptional)
        smaller = {rule.orbit(n, time_left)[-1] for n in range(1, isqrt(size) + 1)}
        if len(actual) > budget + len(smaller):
            return False
        window //= 2
    return (
        time_left >= 0
        and len(actual) <= budget + m
        and budget * x <= elapsed * m * kappa**2 * power**r
    )


def main() -> int:
    """Run the comparisons with exact thresholds and signed offsets."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    rules = [
        Rule((1, 3), (0, 1)),
        Rule((1, 3), (0, -1)),
        Rule((1, 5), (0, 1)),
        Rule((1, 1, 1), (0, 2, 1)),
        Rule((1, 1, 3, 5), (0, 3, -2, -11)),
        Rule((1, 1, 1, 5, 7, 5), (0, 5, 4, -9, -22, -19)),
    ]
    for rule in rules:
        limit = 2 if args.quick else (8 if len(rule.multipliers) == 2 else 4)
        check.check(
            f'words and visits for {rule} through length {limit}',
            all(
                digit_check(rule, r) and visit_check(rule, r)
                for r in range(1, limit + 1)
            ),
        )
        check.check(
            f'images for {rule} through exponent {limit} at powers of two',
            all(image_check(rule, 2**i) for i in range(limit.bit_length())),
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
