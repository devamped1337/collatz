"""Check the strict transform and the exact partition by minimum labels.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15597_smooth_counts_and_the_minimum_law/evidence/main.py
from the repository root. Use --quick for shorter tables. Only Python
and the repository tools are needed. All calculations use integers or
fractions. The finite tests check the boundary row left by subtraction
and the assignment of multiples of three. They do not estimate a limit.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction as Q

from tools import Checker, evidence_parser

Row = Counter[tuple[int, Q]]


def step(x: int) -> int:
    """Apply one shortcut departure."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def rows(z: int, depth: int) -> list[Row]:
    """Generate the strict offset rows by adjoining all possible parents."""
    result = []
    layer = [(z, 0)]
    for t in range(depth + 1):
        row: Row = Counter()
        children = []
        for x, h in layer:
            scale = Q(3**h, 1 << t)
            row[h, z - x * scale] += scale
            children.append((2 * x, h))
            if x % 3 == 2:
                y = (2 * x - 1) // 3
                if y**16 > (z**16 << (t + 1)):
                    children.append((y, h + 1))
        result.append(row)
        layer = children
    return result


def transform(z: int, table: list[Row], w: int) -> tuple[Q, bool]:
    """Integrate against the signed errors, retaining the previous offset."""
    total = Q()
    negative = False
    for t, row in enumerate(table):
        error = row.copy()
        if t:
            for (h, u), mass in table[t - 1].items():
                error[h, u] -= mass / 2
                error[h + 1, u] -= mass / 2
        for (h, u), mass in error.items():
            negative |= mass < 0
            total += mass * Q(3**h, 1 << t) ** w / (1 - u / z) ** (w + 1)
    return total, negative


def visits(z: int, depth: int) -> list[list[int]]:
    """Scan forward from every possible start through the given time."""
    result: list[list[int]] = [[] for _ in range(depth + 1)]
    for x in range(z, (z << depth) + 1):
        path = [x]
        for t in range(depth + 1):
            if path[-1] == z:
                if all(
                    y**16 > (z**16 << i) for i, y in enumerate(reversed(path[:-1]), 1)
                ):
                    result[t].append(x)
                break
            if path[-1] > z << (depth - t):
                break
            path.append(step(path[-1]))
    return result


def minimum(x: int) -> tuple[int, int]:
    """Compare sixteenth powers. Later scores exceed the score at time zero."""
    t, z = 0, x
    for i in range(1, 16 * x.bit_length()):
        x = step(x)
        if (x**16 << i) < (z**16 << t):
            t, z = i, x
        if x == 1:
            break
    return t, z


def partition(checker: Checker, limit: int) -> None:
    """Check strict prefixes and the assignment before and after regrouping."""
    labels: dict[int, list[int]] = defaultdict(list)
    strict = True
    seeds = (626331, 1993215, 3732423)
    sample = set(range(1, limit + 1))
    for seed in seeds:
        for i in range(6):
            sample.update(range((seed << i) - 2, (seed << i) + 3))
    for x in sorted(sample):
        t, z = minimum(x)
        labels[z].append(x)
        for i in range(t, 0, -1):
            strict &= x**16 > (z**16 << i)
            x = step(x)
        strict &= x == z and z % 2 == 1 and minimum(z) == (0, z)
    checker.check('strict prefixes and least minimizing date', strict)
    assigned = []
    exact = True
    for v, starts in labels.items():
        if v % 3:
            continue
        copies = []
        x = v
        while x <= max(sample):
            if x in sample:
                copies.append(x)
            x *= 2
        exact &= starts == copies
        y = step(v)
        t, z = minimum(y)
        assigned.append((v, y, t, z))
    checker.check(
        'all and only the doubling copies',
        exact and set(seeds) <= {v for v, *_ in assigned},
    )
    checker.check(
        'tilted bounds after assignment to a head',
        {1, 704623, 3542887} <= {z for _, _, _, z in assigned}
        and all(
            z % 3 != 0
            and (z**16 << t) <= y**16
            and y <= 2 * v
            and v**16 <= (z**16 << (t + 1))
            for v, y, t, z in assigned
        ),
    )


def main() -> int:
    """Keep the terminal correction even when the multiplier is one."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    depth = 6 if args.quick else 11
    for z in (1, 2, 3, 5, 8, 15, 17):
        table = rows(z, depth)
        starts = visits(z, depth)
        for w in (0, 1, 2, 4):
            actual, negative = transform(z, table, w)
            final = sum((Q(z, x) ** (1 + w) for x in starts[-1]), Q())
            previous = sum(
                (Q(z, x) ** (1 + w) for row in starts[:-1] for x in row), Q()
            )
            multiplier = (Q(1, 2) ** w + Q(3, 2) ** w) / 2
            checker.check(
                f'signed transform at target {z}, exponent {w}',
                negative and actual == final + (1 - multiplier) * previous,
            )
    partition(checker, 128 if args.quick else 4096)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
