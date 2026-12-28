"""Check running credit and stopped budgets on truncated odd first-visit trees.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16100_linear_cap_loss/evidence/main.py
Use exact fractions, integers and tools. Allow a few seconds for depth four
or use --quick for depth three. No limit or asymptotic input is tested.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def main() -> int:
    """Compare backward credit with explicit stopping and path sums."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    n = 3 if args.quick else 4
    levels = [[1]]
    children = {}
    for _ in range(n):
        row = []
        for y in levels[-1]:
            children[y] = [
                v // 3 for r in range(1, 8) if (v := (y << r) - 1) > 3 and v % 3 == 0
            ]
            row.extend(children[y])
        levels.append(row)

    # Carry all charges in reciprocal units. Exhaust all possible sets
    # of active sites by stopping before payment or including the site.
    mass = {y: Fraction(int(y % 3 != 0), y) for y in levels[-1]}
    active = {y: [()] for y in levels[-1]}
    for y, row in reversed(children.items()):
        mass[y] = sum(mass[z] for z in row)
        active[y] = [()] + [
            (y, *sum(parts, ())) for parts in product(*(active[z] for z in row))
        ]
        check.check(f'unit support at {y}', bool(mass[y]) == bool(y % 3))
    check.check('tree size', len(active[1]) == {3: 35, 4: 1227}[n])

    # The terminal unit masses generate the finite reference paths.
    paths = {}
    for z in levels[-1]:
        if mass[z]:
            y = z
            path = []
            for _ in range(n):
                v = 3 * y + 1
                y = v // (v & -v)
                path.append(y)
            paths[z] = tuple(reversed(path))
            check.check(f'forward return of {z}', y == 1)

    cap = Fraction(2)
    stops = []
    for price in (Fraction(1, 2), Fraction(2), Fraction(4), Fraction(8)):
        value = {y: min(cap / y, price * mass[y]) for y in levels[-1]}
        for y, row in reversed(children.items()):
            value[y] = min(cap / y, sum(value[z] for z in row))
        check.check(f'root free at {price}', value[1] < cap)
        crossing = {}
        for z, path in paths.items():
            crossing[z] = next(
                (i for i, y in enumerate(path) if value[y] == cap / y), n
            )
        stops.append(crossing)
    check.check(
        'an interior stop', any(0 < i < n for cut in stops for i in cut.values())
    )
    check.check('terminal survival', any(n in cut.values() for cut in stops))

    # A reward depending on the first trit at the second level gives
    # different optimal prefix lengths on the paths below a shared site.
    branch = {
        y: mass[y] * (2 * (y % 3 == 2) if i == 2 else (2, 0, 1, 1)[i])
        for i in range(n)
        for y in levels[i]
    }
    rewards = [('branch', Fraction(1), branch)]
    for a in (Fraction(0), Fraction(1, 2), Fraction(1)):
        reward = {
            y: (1 - a) * int(y % 3 != 0) / y + a * sum(Fraction(1, z) for z in row)
            for y, row in children.items()
        }
        rewards.append((str(a), (2 + a) / 3, reward))

    strict = 0
    for label, beta, reward in rewards:
        profile = [beta * (2 * i + 1) / n for i in range(n)]
        target = {y: profile[i] * mass[y] for i in range(n) for y in levels[i]}
        reserve = credit(children, levels[-1], target, reward)
        peak = centered = 0
        for z, path in paths.items():
            total = error = high = deviation = 0
            for i, y in enumerate(path):
                rate = reward[y] / mass[y]
                total += profile[i] - rate
                error += beta - rate
                high = max(high, total)
                deviation = max(deviation, abs(error))
            peak += high * mass[z]
            centered += deviation * mass[z]
        check.check(f'path upper bounds {label}', reserve <= peak <= centered)
        strict += reserve < peak

        for b in (Fraction(1, 2), Fraction(1), cap):
            flow = {y: b / y for y in levels[-1]}
            for y, row in reversed(children.items()):
                flow[y] = min(cap / y, sum(flow[z] for z in row))
            cost = credit(children, levels[-1], flow, reward)
            maximum = max(
                sum(flow[y] - reward[y] for y in sites) for sites in active[1]
            )
            check.check(f'exhaustive credit {label}, {b}', cost == maximum)
            error = sum(abs(flow[y] - target[y]) for y in children)
            check.check(
                f'charge replacement {label}, {b}', abs(cost - reserve) <= error
            )
            for cut in stops:
                charged = spent = penalty = 0
                for i in range(n):
                    live = {paths[z][i] for z in paths if cut[z] > i}
                    stopped = {paths[z][i] for z in paths if cut[z] == i}
                    penalty += sum(cap / y for y in stopped)
                    paid = sum(flow[y] for y in live)
                    check.check(f'loss through depth {i}', paid >= flow[1] - penalty)
                    charged += paid
                    spent += sum(reward[y] for y in live)
                check.check(f'stopped budget {label}, {b}', charged <= cost + spent)
    check.check('future information improves a choice', strict > 0)
    print(
        'Depth, terminal unit paths, active sets, strict bounds',
        n,
        len(paths),
        len(active[1]),
        strict,
    )
    return check.finish()


def credit(
    children: dict[int, list[int]],
    terminal: list[int],
    charge: dict[int, Fraction],
    reward: dict[int, Fraction],
) -> Fraction:
    """Calculate the least starting credit by backward recursion."""
    value = dict.fromkeys(terminal, Fraction(0))
    for y, row in reversed(children.items()):
        value[y] = max(Fraction(0), charge[y] + sum(value[z] for z in row) - reward[y])
    return value[1]


if __name__ == '__main__':
    raise SystemExit(main())
