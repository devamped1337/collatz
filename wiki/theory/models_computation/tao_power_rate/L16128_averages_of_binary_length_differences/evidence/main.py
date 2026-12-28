"""Test the count comparisons and the capped averages in exact integers.

Run uv run --no-sync python with this file from the repository root.
Full and --quick use at most 8 and 5 count bits, respectively, with
the repository harness. Each takes a few seconds or less. These are
finite identities and inequalities, not tests of limiting distributions.
"""

from __future__ import annotations

from collections import Counter
from itertools import pairwise, product
from math import comb

from tools import Checker, evidence_parser


def count(y: int, steps: int) -> int:
    """Read the shortcut odd count."""
    j = 0
    for _ in range(steps):
        if y % 2:
            j += 1
            y = 3 * y + 1
        y //= 2
    return j


def crossing(bits: int, shifts: tuple[int, ...]) -> bool:
    """Compare shared-input and independent gaps by threshold variances."""
    n = 2**bits
    m = len(shifts)
    binomial = [comb(bits, j) for j in range(bits + 1)]
    independent = sum(
        abs(i - j) * a * b
        for i, a in enumerate(binomial)
        for j, b in enumerate(binomial)
    )
    common = variance = 0
    frequencies: Counter[int] = Counter()
    for u in range(n, 2 * n):
        row = [count(u + k, bits) for k in shifts]
        frequencies.update(row)
        common += sum(abs(i - j) for i, j in product(row, repeat=2))
        for j in range(bits):
            cdf = sum(i <= j for i in row)
            variance += (n * cdf - m * sum(binomial[: j + 1])) ** 2
    return all(frequencies[j] == m * b for j, b in enumerate(binomial)) and (
        n * m**2 * independent - n**2 * common == 2 * variance
    )


def ordered(bits: int, extra: int, u: int) -> bool:
    """Compare true patterns with a common increment on one prefix."""
    shifts = sorted((0, 1, 2, 5), key=lambda k: count(u + k, bits))
    before = [count(u + k, bits) for k in shifts]
    errors: Counter[tuple[bool, ...]] = Counter()
    for level in range(bits + extra):
        errors.clear()
        inversions = 0
        for suffix in range(2**extra):
            x = u + (suffix << bits)
            actual = tuple(count(x + k, bits + extra) > level for k in shifts)
            errors[actual] += 1
            inversions += sum(a and not b for a, b in pairwise(actual))
        for gain in range(extra + 1):
            common = tuple(c + gain > level for c in before)
            errors[common] -= comb(extra, gain)
        if sum(map(abs, errors.values())) > 4 * inversions:
            return False
    return True


def contrasts(x: int) -> list[tuple[int, ...]]:
    """Read the full range of contrasts for each of four shifts."""
    rows = list(range(x, x + 5))
    data = []
    for j in range(1, 14):
        rows = [3 * y + (y & -y) for y in rows]
        if j >= 11:
            data.append([y.bit_length() - rows[0].bit_length() for y in rows[1:]])
    return list(zip(*data))


def endpoints(x: int, total: int, cap: int) -> tuple[int, int]:
    """Check trimmed endpoints by enumerating allocations and dates."""
    values = contrasts(x)
    left = sorted(min(v) for v in values)
    right = sorted((max(v) for v in values), reverse=True)
    first = sum(left[i // cap] for i in range(total))
    last = sum(right[i // cap] for i in range(total))

    sums = set()
    for weights in product(range(cap + 1), repeat=4):
        if sum(weights) != total:
            continue
        for choices in product(*values):
            sums.add(sum(w * d for w, d in zip(weights, choices)))
    if (min(sums), max(sums)) != (first, last):
        raise ValueError(f'endpoint failure at {x}, {total}, {cap}')
    return first, last


def main() -> int:
    """Verify the complete finite grids and check both signs."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    limit = 5 if args.quick else 8
    laws = ((0, 1), (0, 1, 1, 3, 7), (1, 4, 8, 9))
    check.check(
        'conditional cdf variance, including repeated shifts',
        all(crossing(bits, shifts) for bits in range(1, limit + 1) for shifts in laws),
    )
    check.check(
        'ordered threshold error at every level',
        all(
            ordered(bits, extra, u)
            for bits in range(1, limit - 1)
            for u in range(2**bits, 2 ** (bits + 1))
            for extra in range(1, 5)
        ),
    )

    intervals = [
        endpoints(x, total, cap)
        for x in range(1, 17 if args.quick else 49)
        for total, cap in ((4, 1), (5, 2), (8, 3))
    ]
    check.check(
        'positive, negative, and mixed trimmed intervals',
        any(a > 0 for a, b in intervals)
        and any(b < 0 for a, b in intervals)
        and any(a < 0 < b for a, b in intervals),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
