"""Check finite thresholds, a three-level gain, and weighted cuts for L16024.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16024_initial_credit_on_the_odd_inverse_tree/evidence/main.py
Both modes use integers and fractions and take seconds. Add --quick
for smaller trees and fewer starts. The finite tests do not determine
the limiting credit, head weights, or delay series.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from itertools import pairwise

from tools import Checker, evidence_parser


def children(y: int, cutoff: int) -> list[int]:
    """Return all odd children through the gap cutoff, including leaves."""

    result = []
    for gap in range(1, cutoff + 1):
        x, rem = divmod((y << gap) - 1, 3)
        if not rem and x > 1:
            result.append(x)
    return result


def gain(check: Checker) -> None:
    """Enclose all rows for the strict comparison, including omitted gaps."""

    def bounds(y: int, depth: int) -> tuple[Fraction, Fraction]:
        sites = [y]
        for _ in range(depth):
            sites = [x for v in sites for x in children(v, 28)]
        lower = sum((Fraction(1, x) for x in sites), Fraction())
        return lower, lower + Fraction(depth * 4**depth, y << 28)

    m = Fraction(3, 10)
    rows = [bounds(1, depth) for depth in (1, 2, 3)]
    fixed = max(k * m - sum(lo for lo, _ in rows[:k]) for k in range(4))
    branch = bounds(85, 1)[1] - bounds(85, 2)[0]
    adaptive = 2 * m - rows[0][1] - (rows[1][1] + rows[2][1] + branch) / 2
    check.check('common horizon upper bound', fixed < Fraction(37435, 10**6))
    check.check('branch weight lower bound', adaptive > Fraction(40475, 10**6))


def allocation(
    y: int, levels: int, cutoff: int, allowance: Fraction, check: Checker
) -> tuple[list[Fraction], int, int]:
    """Compare dual costs with feasible primal splits at and between knots."""

    sites = children(y, cutoff)
    reward = (1 - allowance) / y
    limits = []
    nodes = 1
    tests = 0
    for x in sites:
        if x % 3:
            reward += allowance / x
            if levels > 1:
                knots, count, cases = allocation(
                    x, levels - 1, cutoff, allowance, check
                )
                limits.append(knots)
                nodes += count
                tests += cases
        elif x % 12 == 3:
            reward += Fraction(1, x)

    # Keep costs in units of 1/y, so child thresholds add without rescaling.
    totals = [sum(group, Fraction()) for group in zip(*limits, strict=True)]
    ratios = [(reward + sum(totals[:k])) / (k + 1) for k in range(levels)]
    costs = [Fraction()] + [k * min(ratios[k - 1 :]) for k in range(1, levels + 1)]
    slopes = [b - a for a, b in pairwise(costs)]
    check.check(f'slopes at {y}', slopes[1:] == [max(slopes[0], t) for t in totals])

    # Fill children through each marginal price before paying a higher one.
    grid = sorted({Fraction(), *slopes, *totals, slopes[-1] + 1})
    for mass in [*grid, *((a + b) / 2 for a, b in pairwise(grid))]:
        paid = Fraction()
        if limits:
            split = [Fraction() for _ in limits]
            left = mass
            for k in range(levels - 1):
                for i, knots in enumerate(limits):
                    amount = min(left, knots[k] - split[i])
                    split[i] += amount
                    left -= amount
            split[0] += left
            for assigned, knots in zip(split, limits, strict=True):
                paid += sum(max(Fraction(), assigned - knot) for knot in knots)
        primal = max(Fraction(), mass + paid - reward)
        dual = max(k * mass - cost for k, cost in enumerate(costs))
        check.check(f'credit at {y}, {mass}', primal == dual)
        tests += 1
    return slopes, nodes, tests


def cuts(bound: int, power: int, check: Checker) -> tuple[int, int, int]:
    """Compare direct weighted rows with recombination through each strict cut."""

    paths = {}
    for x in range(1, bound, 2):
        if not x % 3:
            continue
        y = x
        path = []
        for date in range(500):
            if y % 2:
                path.append((y, date))
            if y == 1:
                break
            y = (3 * y + 1) // 2 if y % 2 else y // 2
        else:
            raise ValueError(f'finite test did not reach one from {x}')
        for i, (v, start) in enumerate(path):
            paths[v] = [(z, time - start) for z, time in path[i:]]

    rows = defaultdict(Fraction)
    strict = defaultdict(lambda: defaultdict(Fraction))
    suffixes = []
    heads = {}
    for x, path in paths.items():
        scores = [y**power << time for y, time in path]
        head = path[scores.index(min(scores))][0]
        heads[x] = head

        # A mixed residue weight and a separate fractional share at the head.
        mass = Fraction(x % 60, 60 * x)
        for depth, (y, _) in enumerate(path):
            rows[y, depth] += mass * Fraction(1 + head % 7, 7)
            if all(value > scores[depth] for value in scores[:depth]):
                strict[y][depth] += mass
            if scores[0] == min(scores[: depth + 1]):
                suffixes.append((x, y, depth))

    combined = defaultdict(Fraction)
    for v, y, depth in suffixes:
        for i, mass in strict[v].items():
            combined[y, i + depth] += mass * Fraction(1 + heads[v] % 7, 7)
    check.check(f'weighted row partition at 1/{power}', rows == combined)

    delays = defaultdict(Fraction)
    for z in set(heads.values()):
        delays[len(paths[z]) - 1] += Fraction(1, z)
    total = sum(delays.values())
    for j in range(13):
        target = total * j / 12
        left = target
        cost = Fraction()
        for delay, mass in sorted(delays.items()):
            take = min(left, mass)
            cost += delay * take
            left -= take
        dual = max(
            sum(min(n, delay) * mass for delay, mass in delays.items())
            - n * (total - target)
            for n in range(max(delays) + 1)
        )
        check.check(f'delay at 1/{power}, share {j}/12', left == 0 and cost == dual)
    return len(paths), len(rows), len(delays)


def main() -> int:
    """Run both tilt choices and the finite credit tests."""

    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    levels, cutoff, bound = (3, 8, 128) if args.quick else (5, 9, 1024)
    gain(check)
    for a in (Fraction(), Fraction(2, 3), Fraction(1)):
        _, nodes, tests = allocation(1, levels, cutoff, a, check)
        expected = (8, 48) if args.quick else (77, 463)
        check.check(f'node and allocation counts at {a}', (nodes, tests) == expected)
        print('Allowance, nodes, allocations', a, nodes, tests)
    for power in (16, 8):
        counts = cuts(bound, power, check)
        expected = (85, 1169, 8) if args.quick else (589, 7013, 21)
        check.check(
            f'cut coverage at 1/{power}',
            counts == (*expected[:2], 1 if power == 16 else expected[-1]),
        )
        print('Tilt denominator, sites, rows, delays', power, *counts)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
