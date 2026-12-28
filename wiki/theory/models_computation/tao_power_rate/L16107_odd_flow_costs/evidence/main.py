"""Check finite budget payments and prediction-based stops on odd inverse trees.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16107_odd_flow_costs/evidence/main.py
Use integers, fractions, and tools. Allow a few seconds. The finite tree
and terminal weights test the identities only, without a limiting law.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction

from tools import Checker, evidence_parser


def tree(depth: int) -> tuple[list[list[int]], dict[int, list[int]], dict[int, int]]:
    """Use gaps up to nine and keep the terminal unit paths."""
    levels = [[1]]
    children = {}
    parent = {}
    for _ in range(depth):
        layer = []
        for y in levels[-1]:
            row = []
            for g in range(1, 10):
                value = (y << g) - 1
                if value > 3 and value % 3 == 0 and value % 9:
                    x = value // 3
                    row.append(x)
                    layer.append(x)
                    parent[x] = y
            children[y] = row
        levels.append(layer)
    return levels, children, parent


def main() -> int:
    """Test a finite analogue of the level and stopped inequalities."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    depth = 5 if args.quick else 7
    levels, children, parent = tree(depth)
    ends = levels[-1]
    check.check('terminal paths', len(ends) == (154 if args.quick else 1389))
    raw = {x: 1 + (1 << (4 * depth)) // x for x in ends}
    total = sum(raw.values())
    mass = {x: Fraction(raw[x], total) for x in ends}
    rate = Fraction(3, 5)
    flow = {x: rate * mass[x] if x % 4 == 1 else 0 for x in ends}
    for level in reversed(levels[:-1]):
        for y in level:
            mass[y] = sum(mass[x] for x in children[y])
            flow[y] = sum(flow[x] for x in children[y])
    check.check('restricted flow', 0 < flow[1] < rate * mass[1])
    height = {y: y * a for y, a in mass.items()}
    relative = {y: flow[y] / a for y, a in mass.items()}

    # Pay unit rewards, without a leaf allowance. At the horizon there
    # are no further payments. Work throughout in mass coordinates.
    credit = dict.fromkeys(ends, 0)
    for level in reversed(levels[:-1]):
        for y in level:
            need = flow[y] + sum(credit[x] for x in children[y]) - Fraction(1, y)
            credit[y] = max(0, need)

    paths = {}
    bound = defaultdict(Fraction)
    for end in ends:
        path = [end]
        while path[-1] != 1:
            path.append(parent[path[-1]])
        paths[end] = path[::-1]
        if not flow[end]:
            continue
        worst = 0
        for y in path[1:]:
            worst = max(0, worst + rate - 1 / height[y])
            bound[y] += mass[end] * worst
    check.check('positive credit', max(credit.values()) > 0)
    for y in mass:
        check.check(f'integrated deficit {y}', 0 <= credit[y] <= bound[y])

    # The chosen depth is fixed at the trigger even when the path
    # takes a different branch before the planned stop.
    best = {y: min(row, key=lambda x: (-mass[x], x)) for y, row in children.items()}
    payoff = {y: flow[y] ** 2 * y for y in mass}
    optimum = payoff.copy()
    for level in reversed(levels[:-1]):
        for y in level:
            optimum[y] = max(payoff[y], sum(optimum[x] for x in children[y]))
    hits = errors = 0
    for start in (1, 2, 4):
        cut = set()
        for end, path in paths.items():
            i = next((j for j, y in enumerate(path) if height[y] >= start), depth)
            prediction = [path[i]]
            while prediction[-1] in best:
                nxt = best[prediction[-1]]
                if height[nxt] < Fraction(start, 2):
                    break
                prediction.append(nxt)
            candidates = [
                j for j, y in enumerate(prediction) if relative[y] >= Fraction(1, 4)
            ]
            j = max(candidates, default=0, key=lambda k: height[prediction[k]])
            chosen = path[i + j]
            cut.add(chosen)
            if len(prediction) > 1:
                if path[i : i + len(prediction)] == prediction:
                    hits += 1
                    if candidates:
                        observed = max(height[path[i + k]] for k in candidates)
                        check.check(f'predicted peak {end}', observed == height[chosen])
                else:
                    errors += 1
        for end, path in paths.items():
            check.check(f'one stop {start}, {end}', len(cut.intersection(path)) == 1)
        check.check(f'full cut {start}', sum(mass[y] for y in cut) == mass[1])
        check.check(f'payoff {start}', sum(payoff[y] for y in cut) <= optimum[1])
    check.check('both prediction outcomes', hits > 0 and errors > 0)
    print('Depth, paths, correct runs, errors', depth, len(ends), hits, errors)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
