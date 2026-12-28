"""Test finite inverse lists and ray budgets for L16023.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/evidence/main.py
The tests use integers and fractions and take seconds. Add --quick for
shorter lists and a smaller tree. They do not test the limiting flow,
the almost sure law, or the infinite optimization.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations

from tools import Checker, evidence_parser


def residue_lists(d: int, limit: int, q: int, check: Checker) -> tuple[int, int]:
    """Recover the binary marginal by independent forward and inverse counts."""

    # Split each permissible total into positive gaps, starting at the target.
    inverse = Counter()
    lists = 0
    for stops in combinations(range(1, limit + 1), d):
        gaps = [
            stop - start for start, stop in zip((0, *stops[:-1]), stops, strict=True)
        ]
        endpoints = set()
        binary = set()
        odd = Counter()
        for y in range(1, 2 * 3**d * q, 2):
            x = y
            for gap in gaps:
                x, rem = divmod((x << gap) - 1, 3)
                if rem:
                    break
            else:
                endpoints.add(y % 3**d)
                binary.add(x % 2**d)
                odd[x % q] += 1
        check.check(
            f'mixed classes for {gaps} modulo {q}',
            len(endpoints) == len(binary) == 1 and odd == Counter(range(q)),
        )
        inverse[next(iter(binary))] += 2 ** (limit - stops[-1])
        lists += 1

    # Read all odd classes with the next "one" observable through time limit.
    forward = Counter()
    for x in range(1, 2 ** (limit + 1), 2):
        y = x
        duration = 0
        for _ in range(d):
            y = 3 * y + 1
            gap = (y & -y).bit_length() - 1
            y >>= gap
            duration += gap
        if duration <= limit:
            forward[x % 2**d] += 1
    check.check(f'binary marginal with {d} gaps', forward == inverse)
    return lists, forward.total()


def ray_test(depth: int, cutoff: int, check: Checker) -> tuple[int, int, int]:
    """Build a finite law, compare both payments, then retain solvent rays."""

    levels = [[1]]
    paths = {1: (1,)}
    children = {}
    probability = {1: Fraction(1)}
    reward = {1: Fraction()}
    leaf_payment = {}
    for i in range(1, depth + 1):
        level = []
        for y in levels[-1]:
            if not y % 3:
                continue
            units = []
            leaf_payment[y] = Fraction()
            for gap in range(1, cutoff + 1):
                x, rem = divmod((y << gap) - 1, 3)
                if rem or x == 1:
                    continue
                paths[x] = (*paths[y], x)
                level.append(x)
                v = paths[x][(i - 1) // 2]
                reward[x] = Fraction((x // 2 + v) % 30, 29)
                if x % 3:
                    units.append(x)
                else:
                    leaf_payment[y] += reward[x] / x
            children[y] = units
            for j, x in enumerate(units, 1):
                probability[x] = probability[y] * Fraction(
                    2 * j, len(units) * (len(units) + 1)
                )
        levels.append(level)

    tests = 0
    for i, level in enumerate(levels[1:], 1):
        for earlier in range(i):
            raw = defaultdict(Fraction)
            on_rays = defaultdict(Fraction)
            for x in level:
                v = paths[x][earlier]
                raw[v] += reward[x] / (x * probability[v])
                if x % 3:
                    y = paths[x][-2]
                    payment = (
                        reward[x] / (x * probability[x])
                        + leaf_payment[y] / probability[y]
                    )
                    on_rays[v] += probability[x] * payment / probability[v]
            check.check(f'payments at depth {i} from level {earlier}', raw == on_rays)
            tests += len(raw)

    # At a fixed price select an initial credit separating two terminal paths.
    price = Fraction(1, 3)
    income = {y: (reward[y] / y + leaf_payment[y]) / probability[y] for y in children}
    balances = {}
    for x in levels[-1]:
        if not x % 3:
            continue
        path_balances = [Fraction()]
        for y in paths[x][:-1]:
            path_balances.append(path_balances[-1] + income[y] - price)
        balances[x] = path_balances

    deficits = [-min(row) for row in balances.values()]
    capital = (min(deficits) + max(deficits)) / 2
    check.check(
        'different credit requirements', min(deficits) < capital < max(deficits)
    )
    flow = defaultdict(Fraction)
    credit = defaultdict(Fraction)
    kept = 0
    for x, row in balances.items():
        if min(row) + capital < 0:
            continue
        kept += 1
        for y, amount in zip(paths[x], row, strict=True):
            flow[y] += probability[x] * price
            credit[y] += probability[x] * (amount + capital)
    for y, units in children.items():
        check.check(f'flow at {y}', flow[y] == sum(flow[x] for x in units))
        spent = flow[y] + sum(credit[x] for x in units) - credit[y]
        check.check(
            f'budget at {y}',
            spent == income[y] * flow[y] / price
            and spent - leaf_payment[y] <= reward[y] / y,
        )
    return len(balances), kept, tests


def main() -> int:
    """Run finite mixed-modulus and path tests."""

    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    digits, limit, depth, cutoff = (2, 6, 4, 8) if args.quick else (3, 10, 6, 9)
    expected = (
        ((6, 63), (15, 57)) if args.quick else ((10, 1023), (45, 1013), (120, 968))
    )
    for q in (3, 5, 9, 15):
        for d in range(1, digits + 1):
            coverage = residue_lists(d, limit, q, check)
            check.check(f'list coverage at {d}, {q}', coverage == expected[d - 1])
            print('Modulus, digits, lists, starts', q, d, *coverage)
    cases = ray_test(depth, cutoff, check)
    check.check(
        'ray coverage', cases == ((38, 11, 34) if args.quick else (462, 96, 347))
    )
    print('Terminal paths, retained paths, comparisons', *cases)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
