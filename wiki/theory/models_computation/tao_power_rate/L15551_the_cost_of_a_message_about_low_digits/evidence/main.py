"""Check mixed carries, prediction by messages, and fair pair identities.

Run from the repository root with uv run --no-sync python and this file.
Both modes take a few seconds or less. Quick mode reduces the carry grid
and the horizon of the exact pair enumeration. No limit is certified.
"""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import product

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def path(x, n):
    values = [x]
    for _ in range(n):
        values.append(step(values[-1]))
    return values


def carries(max_a, max_b):
    count = 0
    for a, b in product(range(max_a + 1), range(max_b + 1)):
        size = 2**a * 3**b
        total = 0
        for r in range(size):
            values = path(r, a)
            j = sum(x % 2 for x in values[:-1])
            t = values[-1]
            if not 0 <= t < 3 ** (b + j):
                return None
            numerator = (t << a) - 3**j * r
            if numerator < 0 or path(size * 71 + r, a)[-1] != 3 ** (b + j) * 71 + t:
                return None
            total += numerator
            count += 1
        if 4 * total != size * a * 2**a:
            return None
    return count


def visit_five(x):
    for _ in range(512):
        if x in (1, 5):
            return int(x == 5)
        x = step(x)
    raise ArithmeticError(f'unsettled visit test at {x}')


def messages():
    count = 0
    strict = False
    for (a, b), u, q in product(((3, 0), (0, 2), (3, 1)), range(16, 24), (1, 3, 5)):
        size = 2**a * 3**b
        for i in range(q):
            labels = []
            groups = defaultdict(list)
            for r in range(i, size, q):
                labels.append(visit_five(size * u + r))
                values = path(r, a)
                j = sum(x % 2 for x in values[:-1])
                groups[j].append(visit_five(3 ** (b + j) * u + values[-1]))
            mean = Fraction(sum(labels), len(labels))
            loss = sum((x - mean) ** 2 for x in labels)
            refined = 0
            for group in groups.values():
                mean = Fraction(sum(group), len(group))
                errors = sum((x - mean) ** 2 for x in group)
                changes = sum(x != y for x in group for y in group)
                if errors != Fraction(changes, 2 * len(group)):
                    return None
                refined += errors
            if refined > loss:
                return None
            strict |= refined < loss
            count += 1
    return count, strict


@cache
def lazy(n, x):
    # Four to the power n times the terminal mean of the clipped absolute gap.
    if n == 0:
        return min(2, abs(x))
    return lazy(n - 1, x - 1) + 2 * lazy(n - 1, x) + lazy(n - 1, x + 1)


def recover(x, y, active, gap):
    """Decode the second start from its endpoint and active stretches."""
    high, low = (y[-1], x[-1]) if gap >= 0 else (x[-1], y[-1])
    power = 3 ** abs(gap)
    intercept = high - power * low
    value = power * x[-1] + intercept if gap >= 0 else (x[-1] - intercept) // power
    end = len(active)
    while end:
        start = end - 1
        if not active[start]:
            parity = x[start] % 2
            value = (2 * value - parity) // 3**parity
        else:
            while start and active[start - 1]:
                start -= 1
            count = sum(v % 2 for v in y[start:end])
            length = end - start
            numerator = (y[end] << length) - 3**count * y[start]
            if not 0 <= numerator <= len(active) ** 5 << length:
                return None
            rank = numerator // 3**count
            value = (value << length) // 3**count - rank
        end = start
    return value


def fair_pairs(n):
    count = 0
    inactive = 0
    span = 2 ** (n // 2)
    for z in range(-span, span + 1):
        observed = correction = 0
        for start in range(2**n, 2 ** (n + 1)):
            x, y = path(start, n), path(start + z, n)
            active = []
            gap = 0
            for i in range(n):
                change = y[i] % 2 - x[i] % 2
                active.append(gap != 0 or change != 0)
                j = n - 1 - i
                delta = lazy(j, gap + 1) + lazy(j, gap - 1) - 2 * lazy(j, gap)
                term = (2 * abs(change) - 1) * 4**i * delta
                if not active[-1]:
                    if term > 0:
                        return None
                    inactive += term
                correction += term
                gap += change
            if recover(x, y, active, gap) != start + z:
                return None
            observed += 4**n * min(2, abs(gap)) - lazy(n, 0)
            count += 1
        if observed != correction:
            return None
    return count, inactive < 0


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    a, b, n = (5, 2, 5) if args.quick else (9, 3, 8)
    check.check(
        'lift and mean additive term', carries(a, b) == (819 if args.quick else 40920)
    )
    check.check('refining messages and conditional variance', messages() == (216, True))
    check.check(
        'reverse counting and the signed correction to lazy averaging',
        fair_pairs(n) == (288 if args.quick else 8448, True),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
