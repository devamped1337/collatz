"""Check inverse counts, record cuts, stopping tests, and positive visits.

From the repository root use uv run --no-sync python with this file.
Both modes use integers and fractions and take seconds or less. Add
--quick for shorter words. No limit, tail, or dimension is tested.
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Iterator
from fractions import Fraction

from tools import Checker, evidence_parser


def inverse_rows(
    target: int, depth: int
) -> Iterator[list[tuple[int, tuple[int, ...]]]]:
    """Grow admitted bit words, retaining each prefix's odd count."""
    words = [(target, (0,))]
    for _ in range(depth):
        following = []
        for x, counts in words:
            following.append((2 * x, (*counts, counts[-1])))
            if x % 3 == 2:
                following.append(((2 * x - 1) // 3, (*counts, counts[-1] + 1)))
        yield following
        words = following


def split_rows(target: int, depth: int) -> Counter[tuple[int, int, int, Fraction]]:
    """Choose an inverse record and extend by all strict suffixes."""
    records = [(target, 0, Fraction(1))]
    for n, row in enumerate(inverse_rows(target, depth), 1):
        for x, counts in row:
            power = 3 ** (128 * counts[-1])
            if all(
                power > 3 ** (128 * j) << (127 * (n - i))
                for i, j in enumerate(counts[:-1])
            ):
                records.append((x, n, Fraction(3 ** counts[-1], 2**n)))

    result = Counter()
    for x, cut, weight in records:
        result[cut, x, cut, weight] += 1
        for length, row in enumerate(inverse_rows(x, depth - cut), 1):
            for source, counts in row:
                if all(
                    3 ** (128 * j) < 1 << (127 * i) for i, j in enumerate(counts[1:], 1)
                ):
                    slope = Fraction(3 ** counts[-1], 2**length)
                    result[cut + length, source, cut, weight * slope] += 1
    return result


def check_target(target: int, depth: int, limit: int, check: Checker) -> int:
    """Read actual forward parities and compare thresholds in both orders."""
    visits = set()
    cuts = Counter({(0, target, 0, Fraction(1)): 1})
    tests = {}
    forward = {}
    thresholds = (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4))
    grids = set()
    for n, row in enumerate(inverse_rows(target, depth), 1):
        for x, counts in row:
            if x <= limit:
                visits.add((x, n))
            y = x
            slopes = [Fraction(1)]
            gaps = []
            for i in range(n):
                if y % 2:
                    if i:
                        gaps.append(slopes[-1])
                    y = (3 * y + 1) // 2
                    slopes.append(slopes[-1] * Fraction(3, 2))
                else:
                    y //= 2
                    slopes.append(slopes[-1] / 2)
            slope = slopes[-1]
            cut = min(range(n + 1), key=lambda j: slopes[j] ** 128 * 2**j)
            cuts[n, x, n - cut, slope] += 1
            check.check(f'forward visit from {x} in {n} steps', y == target)
            weights = [Fraction(3**j, 1 << i) for i, j in enumerate(counts)]
            completed = [i for i in range(1, n + 1) if counts[i] != counts[i - 1]]
            if x % 2:
                offset = sum(weights[i] / 3 for i in completed)
                key = n, counts[-1], offset
                check.check(
                    f'offset grid from {x} in {n} steps',
                    key not in grids and offset == target - x * slope,
                )
                grids.add(key)
            for t in thresholds:
                tests[t, 'cap', x, n] = min(weights) >= t
                forward[t, 'cap', x, n] = slope >= t * max(slopes)
                if x % 2:
                    tests[t, 'stop', x, n] = weights[-1] < t and all(
                        weights[i] >= t for i in completed[:-1]
                    )
                    forward[t, 'stop', x, n] = slope < t and slope >= t * max(
                        [*gaps, slope]
                    )

    actual = set()
    for source in range(1, limit + 1):
        y = source
        for n in range(1, depth + 1):
            y = (3 * y + 1) // 2 if y % 2 else y // 2
            if y == target:
                actual.add((source, n))
    check.check(f'physical visits to {target}', visits == actual)
    check.check(f'stopping tests at {target}', tests == forward)
    check.check(f'record cuts at {target}', split_rows(target, depth) == cuts)
    print(f'target {target}, {sum(cuts.values())} words, {len(visits)} visits')
    return sum(cuts.values())


def main() -> int:
    """Run both enumerations at every selected target."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    depth, limit = (7, 64) if args.quick else (12, 512)
    targets = (1, 2, 3, 5, 7, 11, 17)
    sizes = [check_target(target, depth, limit, check) for target in targets]
    expected = (
        [33, 46, 8, 34, 23, 43, 48]
        if args.quick
        else [177, 243, 13, 160, 109, 215, 233]
    )
    check.check('all word counts including empty', sizes == expected)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
