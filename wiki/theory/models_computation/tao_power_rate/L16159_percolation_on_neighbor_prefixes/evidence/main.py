"""Test the stopped likelihood and finite connection probabilities.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16159_percolation_on_neighbor_prefixes/evidence/main.py
from the repository root. Use --quick to shorten both enumerations.
Allow a few seconds with Python and tools. All arithmetic is exact.
The checks do not test a limiting exponent or an integer label law.
"""

from __future__ import annotations

from fractions import Fraction as Q
from math import prod

from tools import Checker, evidence_parser


def prefixes(checker: Checker, depth: int) -> list[list[int]]:
    """Trace all positive lifts, summing terminal gaps from the last tie."""
    gaps = [[0] * (1 << t) for t in range(depth + 1)]
    killed = [[0] * len(row) for row in gaps]
    size = 1 << depth
    total, square, moves = Q(0), Q(0), Q(0)
    exits = 0
    for w in range(size):
        x, y = size + w, size + w + 1
        j, k = 0, 0
        last_tie = 0
        weight = Q(1)
        started = False
        stopped = False
        end, count = 3, 0
        for t in range(1, depth + 1):
            j += x & 1
            k += y & 1
            x = (3 * x + 1) // 2 if x & 1 else x // 2
            y = (3 * y + 1) // 2 if y & 1 else y // 2
            gap = abs(k - j)
            index = w % (1 << t)
            if w == index:
                gaps[t][index] = gap
            elif gaps[t][index] != gap:
                raise ArithmeticError((w, t, gap))
            if gap == 0:
                last_tie = t

            # Use a=2 from the first gap three through the first exit.
            if started and not stopped:
                weight *= 1 + Q(2 * (gap - end), end)
                if not 0 < weight <= Q(gap**2, 9):
                    raise ArithmeticError((w, t, weight, gap))
                count += gap != end
                end = gap
                if gap < 3:
                    stopped = True
                    exits += 1
            if gap == 3:
                started = True

        for t in range(last_tie + 1, depth + 1):
            killed[t][w % (1 << t)] += abs(j - k)
        total += weight
        square += weight * (end**2 - 9)
        moves += weight * count

    checker.check(
        f'killed terminal sums for all prefixes through {depth} bits',
        all(
            killed[t][w] == gap * (1 << (depth - t))
            for t, row in enumerate(gaps)
            for w, gap in enumerate(row)
        ),
    )
    checker.check(
        'stopped mass and square drift with exits',
        total == size and square == 5 * moves > 0 and exits > 0,
    )
    return gaps


def tree(target: int, rates: list[list[Q]], t: int = 0, w: int = 0) -> tuple[Q, Q]:
    """Return connection probability and least energy for a nonempty target."""
    if t == len(rates):
        return Q(1), Q(1)
    failure = Q(1)
    resistances = []
    for child in (w, w + (1 << t)):
        if not any(
            target & (1 << i) for i in range(child, 1 << len(rates), 1 << (t + 1))
        ):
            continue
        probability, energy = tree(target, rates, t + 1, child)
        p = rates[t][w]
        failure *= 1 - p * probability
        resistances.append(energy / p - 1)
    energy = Q(1)
    if 0 not in resistances:
        energy += 1 / sum(1 / r for r in resistances)
    return 1 - failure, energy


def exhaustive(checker: Checker, name: str, rates: list[list[Q]]) -> None:
    """Enumerate every edge assignment before testing any target."""
    size = 1 << len(rates)
    edges = [p for row in rates for p in row * 2]
    paths = [
        sum(1 << ((1 << t) - 2 + w % (1 << t)) for t in range(1, len(rates) + 1))
        for w in range(size)
    ]
    masses = [0] * (1 << size)
    denominator = prod(p.denominator for p in edges)
    for mask in range(1 << len(edges)):
        mass = 1
        for i, p in enumerate(edges):
            mass *= p.numerator if mask >> i & 1 else p.denominator - p.numerator
        connected = sum(1 << i for i, path in enumerate(paths) if mask & path == path)
        masses[connected] += mass

    # For a uniform target flow compute its second moment from the masks.
    inverse = [
        1 / prod(p for i, p in enumerate(edges) if path >> i & 1) for path in paths
    ]
    sums = [
        sum((value for i, value in enumerate(inverse) if hit >> i & 1), Q(0))
        for hit in range(1 << size)
    ]
    for target in range(1, 1 << size):
        probability, energy = tree(target, rates)
        wins = sum(mass for hit, mass in enumerate(masses) if hit & target)
        second = sum(
            mass * sums[hit & target] ** 2
            for hit, mass in enumerate(masses)
            if hit & target and mass
        )
        uniform = second / (denominator * target.bit_count() ** 2)
        if (
            wins != probability * denominator
            or not 1 <= probability * energy <= 2
            or energy > uniform
        ):
            raise ArithmeticError((name, target, probability, energy, uniform))
    checker.check(
        f'{name}, all {len(masses) - 1} nonempty targets and {1 << len(edges)} edge sets',
        sum(masses) == denominator,
    )


def main() -> int:
    """Run all three retention schedules on the same binary tree."""
    quick = evidence_parser(__doc__).parse_args().quick
    checker = Checker()
    gaps = prefixes(checker, 8 if quick else 12)
    levels = gaps[: 2 if quick else 3]
    exhaustive(checker, 'half', [[Q(1, 2)] * len(row) for row in levels])
    schedule = [Q(2, 3), Q(1), Q(1)]
    exhaustive(
        checker, 'by depth', [[schedule[t]] * len(row) for t, row in enumerate(levels)]
    )
    exhaustive(
        checker,
        'by gap',
        [[Q((1 + g) ** 2, 2 * (1 + (1 + g) ** 2)) for g in row] for row in levels],
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
