"""Check the strict block recurrence and the two cuts on finite inverse trees.

Run from the repository root with uv run --no-sync python and this file.
All comparisons use integers. The quick run reduces the heights and targets.
"""

from collections import Counter
from functools import cache

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1 if x % 2 else x) // 2


def paths(y, height):
    """List paths from the target back to the start."""
    if not height:
        yield (y,)
        return
    for path in paths(y, height - 1):
        z = path[-1]
        yield (*path, 2 * z)
        if z % 3 == 2:
            yield (*path, (2 * z - 1) // 3)


def strict(path):
    return all(x**16 > path[0] ** 16 << i for i, x in enumerate(path[1:], 1))


def ones(path):
    return sum(x % 2 for x in path[1:])


def blocks(y, height):
    """Choose complete blocks without looking at the remaining steps."""
    for path in paths(y, height):
        if strict(path) and all(
            path[-1] ** 16 <= x**16 << (height - i) for i, x in enumerate(path[1:], 1)
        ):
            yield path


@cache
def error(y, height, numerator):
    """Scale the strict row difference at bias numerator/5 by 5**height."""
    q = 5 - numerator
    row = Counter()
    if height == 0:
        row[0] = 1
        return row
    for length in [height, height - 1]:
        for path in paths(y, length):
            if strict(path):
                k = ones(path)
                weight = (3 * numerator) ** k * q ** (length - k)
                if length == height:
                    row[k] += weight
                else:
                    row[k] -= q * weight
                    row[k + 1] -= numerator * weight
    return row


def convolve(y, height, numerator):
    """Solve one recurrence step with every possible first block."""
    q = 5 - numerator
    row = Counter({0: -q, 1: -numerator}) if height == 1 else Counter()
    for d in range(1, height + 1):
        for block in blocks(y, d):
            k = ones(block)
            weight = (3 * numerator) ** k * q ** (d - k)
            for j, value in error(block[-1], height - d, numerator).items():
                row[k + j] += weight * value
    return row


def first_minimum(path):
    """Find the first minimum before entry, scanning in forward time."""
    forward = path[::-1]
    first_visit = forward.index(path[0])
    if forward[0] in (1, 2):
        return None
    end = first_visit
    if path[0] in (1, 2):
        end = next(i for i, z in enumerate(forward) if z in (1, 2)) - 1
    cut = min(range(end + 1), key=lambda i: forward[i] ** 16 << i)
    return len(path) - 1 - cut


def legal_cuts(path):
    """Test each split for a weak suffix followed in reverse by a strict path."""
    start = 0
    if path[0] in (1, 2):
        while start < len(path) and path[start] in (1, 2):
            start += 1
    for cut in range(start, len(path)):
        if strict(path[cut:]) and all(
            path[cut] ** 16 <= path[i] ** 16 << (cut - i) for i in range(start, cut)
        ):
            yield cut


def compare_cuts(roots, height, check):
    total = first = nonunits = laps = 0
    for y in roots:
        z = y
        for _ in range(200):
            z = step(z)
        check.check(f'root {y} reaches the known cycle', z in (1, 2))
        for h in range(height + 1):
            for path in paths(y, h):
                total += 1
                first += y not in path[1:]
                cut = first_minimum(path)
                choices = list(legal_cuts(path))
                if choices != ([] if cut is None else [cut]):
                    check.check('unique cut', False, str((path, cut, choices)))
                    return
                if cut is not None:
                    nonunits += path[cut] % 3 == 0 and y % 3 != 0
                    laps += y in path[1:]
    print('Visits, first visits, nonunit cuts at units, and off-cycle starts with laps')
    print(total, first, nonunits, laps)
    check.check(
        'cut cases represented', total > first > 0 and nonunits > 0 and laps > 0
    )


def initial_classes(length, modulus):
    """Enumerate one complete period and its translate."""
    period = modulus << length
    seen = set()
    for x in range(1, period + 1):
        y, z = x, x + period
        word = 0
        for _ in range(length):
            if y % 2 != z % 2:
                return False
            word = 2 * word + y % 2
            y, z = step(y), step(z)
        step_size = 3 ** word.bit_count() * modulus
        if not (1 <= y <= step_size and z - y == step_size):
            return False
        seen.add((word, x % modulus))
    return len(seen) == period


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    limit, height = (9, 9) if args.quick else (25, 14)
    roots = range(1, limit + 1)
    compare_cuts(roots, height, check)
    for numerator in [2, 3]:
        for h in range(1, height + 1):
            check.check(
                f'block recurrence at length {h} and bias {numerator}/5',
                all(error(y, h, numerator) == convolve(y, h, numerator) for y in roots),
            )
    for modulus in [1, 3, 5, 9, 15]:
        check.check(
            f'initial word and class modulo {modulus}',
            all(initial_classes(h, modulus) for h in range(height + 1)),
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
