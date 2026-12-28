"""Check the gap averages and finite discounted flow identities of L16157.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16157_discounted_energy_on_the_odd_inverse_tree/evidence/main.py
Add --quick for shorter words and a smaller tree. Both modes take seconds
and use integers and fractions. These tests do not reach the limiting law.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def gap_test(k: int, windows: int, cap: int, check: Checker) -> tuple[int, int]:
    """Compare odd starts with independent gaps and check the overlap bound."""

    length = k + windows - 1
    bits = cap * length
    counts = Counter()
    for x in range(1, 2 ** (bits + 1), 2):
        y = x
        gaps = []
        for _ in range(length):
            y = 3 * y + 1
            gap = (y & -y).bit_length() - 1
            if gap > cap:
                break
            y >>= gap
            gaps.append(gap)
        else:
            counts[tuple(gaps)] += 1

    # With each gap restricted to 1,...,cap the mass numerator is 2^(cap-gap).
    alphabet = range(1, cap + 1)
    modulus = 3**k
    normalizer = 2**cap - 1
    offsets = Counter()
    images = {}
    for word in product(alphabet, repeat=k):
        total = value = 0
        for j, gap in enumerate(word):
            total += gap
            value += 3**j * pow(2**total, -1, modulus)
        images[word] = value % modulus
        offsets[value % modulus] += 2 ** (cap * k - total)
    law = [Fraction(offsets[r], normalizer**k) for r in range(modulus)]
    test = [min(Fraction(2), modulus * p) for p in law]
    mean = sum(p * t for p, t in zip(law, test, strict=True))
    variance = sum(p * (t - mean) ** 2 for p, t in zip(law, test, strict=True))

    # Recompute the offset from forward affine steps on complete binary blocks.
    observed = square = Fraction()
    for word, count in counts.items():
        check.check(f'gap weight {word}', count == 2 ** (bits - sum(word)))
        state = 1
        sample = Fraction()
        for j, gap in enumerate(word, 1):
            state = (3 * state + 1) * pow(2**gap, -1, modulus) % modulus
            if j >= k:
                recent = tuple(reversed(word[j - k : j]))
                check.check(
                    f'reversed offsets at {j} for {word}', state == images[recent]
                )
                sample += test[state] / windows
        observed += count * sample
        square += count * (sample - mean) ** 2
    check.check(f'all words at {k}', len(counts) == cap**length)
    check.check(f'total weight at {k}', counts.total() == normalizer**length)
    check.check(f'clipped expectation at {k}', observed == counts.total() * mean)
    check.check(
        f'overlap variance at {k}',
        0 < windows * square <= (2 * k - 1) * variance * counts.total(),
    )
    return len(counts), counts.total()


def flows(depth: int, cap: int, s: int, check: Checker) -> tuple[int, int]:
    """Test the finite drift, the weighted shifts, and the quadratic optimum."""

    levels = [[1]]
    children = {}
    for _ in range(depth):
        next_level = []
        for y in levels[-1]:
            units = []
            for g in range(1, cap + 1):
                x, rem = divmod((y << g) - 1, 3)
                if not rem and x > 1 and x % 3:
                    units.append(x)
            children[y] = units
            next_level.extend(units)
        levels.append(next_level)

    # In flow coordinates the quadratic cost at x is x^(1-s) times the square.
    weight = {x: Fraction(x, x**s) for level in levels for x in level}
    cost = weight.copy()
    for y in reversed(children):
        cost[y] += 1 / sum(1 / cost[x] for x in children[y])

    optimum = {1: Fraction(1)}
    other = {1: Fraction(1)}
    for y, units in children.items():
        for x in units:
            optimum[x] = optimum[y] * (cost[y] - weight[y]) / cost[x]
            other[x] = other[y] / len(units)
        check.check(
            f'conservation at {y}', sum(optimum[x] for x in units) == optimum[y]
        )
    energy = sum(w * optimum[x] ** 2 for x, w in weight.items())
    uniform = sum(w * other[x] ** 2 for x, w in weight.items())
    difference = sum(w * (other[x] - optimum[x]) ** 2 for x, w in weight.items())
    check.check(
        'quadratic cost', energy == cost[1] and uniform - energy == difference > 0
    )

    def step(x: int) -> int:
        y = 3 * x + 1
        return y // (y & -y)

    # The last level has no incoming terms in the finite drift identity.
    nu = {x: value / x**s for x, value in optimum.items()}
    drift = sum(
        value * (Fraction(x, step(x)) ** s - 1) for x, value in nu.items() if x > 1
    )
    check.check('discounted drift', drift == 1 - sum(nu[x] for x in levels[-1]))
    for j in range(1, depth + 1):
        original = sum(
            nu[x] * (x % 27) for level in levels[: depth + 1 - j] for x in level
        )
        shifted = lower = Fraction()
        for level in levels[j:]:
            for x in level:
                y = x
                for _ in range(j):
                    y = step(y)
                shifted += optimum[x] * (y % 27) / y**s
                lower += nu[x] * (y % 27) / 2 ** (s * j)
        check.check(f'test shifted {j} times', original == shifted and shifted > lower)
    return len(optimum), len(levels[-1])


def main() -> int:
    """Run finite gap and flow comparisons for the requested mode."""

    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    digits, windows, cap = (2, 3, 2) if args.quick else (3, 4, 3)
    for k in range(1, digits + 1):
        print('Digits, gap lists, starts', k, *gap_test(k, windows, cap, check))
    depth, limit = (3, 8) if args.quick else (5, 9)
    for s in (1, 2):
        counts = flows(depth, limit, s, check)
        check.check(f'tree at {s}', counts == ((22, 14) if args.quick else (231, 154)))
        print('Discount, sites, terminal sites', s, *counts)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
