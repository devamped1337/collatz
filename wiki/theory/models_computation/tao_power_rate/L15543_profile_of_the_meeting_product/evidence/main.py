"""Check changes in the product and two power sums by exact integration.

Run from the repository root with uv run --no-sync python and this file.
Use the standard library and tools with integers and rational fractions.
The full run covers lists through depth six in a few seconds, --quick
through depth four. No computation here verifies a limiting assertion.
"""

from collections import Counter
from fractions import Fraction
from math import prod

from tools import Checker, evidence_parser


def extend(row, n):
    """Propagate the previous maxima forward through every candidate gap."""
    modulus = 3 ** (n + 1)
    result = {}
    for g in range(1, n + 4):
        inverse = pow(1 << g, -1, modulus)
        for x, offset in row.items():
            y = ((3 * x + 1) * inverse) % modulus
            value = (3 * offset + 1) / (1 << g)
            result[y] = max(result.get(y, 0), value)
    return result


def gain(row, y):
    # Two classes in three are units.
    return y / (y - row[y % (3 * len(row) // 2)])


def totals(row, targets):
    values = [gain(row, y) for y in targets]
    normalized = [1 - 1 / value for value in values]
    return prod(values), sum(normalized), sum(x * x for x in normalized)


def integrate(before, after, targets):
    """Sweep in exp(t), using exact interval ratios for log integrals."""
    events = Counter()
    for y in targets:
        events[gain(before, y)] += 1
        events[gain(after, y)] -= 1
    previous = Fraction(1)
    count = linear = square = 0
    product = Fraction(1)
    for bound, delta in sorted(events.items()):
        product *= (bound / previous) ** count
        left = 1 - 1 / previous
        right = 1 - 1 / bound
        linear += count * (right - left)
        square += count * (right**2 - left**2)
        count += delta
        if count < 0:
            raise ValueError('negative interval count')
        previous = bound
    if count:
        raise ValueError('unclosed intervals')
    return product, linear, square


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    depth = 4 if args.quick else 6
    row = {1: Fraction(0), 2: Fraction(0)}
    old = (1, 0, 0)
    for n in range(1, depth + 1):
        new = extend(row, n)
        q = 6 * 3**n
        sites = [y for y in range(1, q, 2) if y % 3]
        check.check(f'depth {n} covers one period', len(new) == len(sites) == q // 3)
        check.check(
            f'depth {n} includes one and the all-ones gap word',
            gain(new, 1) == Fraction(4, 3) ** n
            and new[q // 2 - 1] == Fraction(3, 2) ** n - 1,
        )
        product, linear, square = totals(new, sites)
        ratio, first, second = integrate(row, new, sites)
        extra = totals(row, [y for y in sites if y >= q // 3])
        check.check(f'depth {n} product change', product == old[0] * ratio * extra[0])
        check.check(f'depth {n} linear change', linear == old[1] + first + extra[1])
        check.check(f'depth {n} square change', square == old[2] + second + extra[2])
        check.check(
            f'depth {n} Haar normalization includes multiples of three',
            sum(y * (1 - 1 / gain(new, y)) for y in sites) * 2 / q
            == sum(new.values()) / 3 ** (n + 1),
        )
        old = (product, linear, square)
        row = new
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
