"""Match exact source allocations against additive measures on parity words.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15752_cost_of_sources_on_parity_words/evidence/main.py
from the repository root with Python and the shared tools. A few seconds
suffice for the selected prices and singleton tests. Use --quick for fewer
words. Checks finite certificates only.
"""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import combinations, product

from tools import Checker, evidence_parser


def weight(v: str) -> Q:
    """Mass of a chronological parity word."""
    return Q(3 ** v.count('1'), 1 << len(v))


def nodes(depth: int) -> list[str]:
    """All words in increasing order of length, starting with the root."""
    return [''.join(bits) for i in range(depth + 1) for bits in product('01', repeat=i)]


def residual(g: dict[str, Q], b: dict[str, Q], w: str) -> Q:
    """Evaluate one full row without using any cylinder coefficients."""
    return (g['0' + w[:-1]] + 3 * g['1' + w[:-1]]) / 2 + b[w] - g[w]


def certificates(tree: list[str], leaves: list[str], prices: tuple[int, ...]) -> int:
    """Check the price maximum with both a primal allocation and a dual measure."""
    price = dict(zip(leaves, prices, strict=True))
    depth = len(leaves[0])
    demand = {}
    source = {}
    best = {}
    for v in reversed(tree):
        w = max((w for w in leaves if w.endswith(v)), key=price.__getitem__)
        source[v] = w
        demand[v] = weight(v) * price[w]
        children = best[v + '0'] + best[v + '1'] if len(v) < depth else Q(0)
        best[v] = max(children, demand[v])

    # Extend the prices down the full prefix tree.
    mass = {'': best['']}
    for v in tree:
        if len(v) == depth:
            break
        upper = Q(1, 2) * mass[v] if not v else weight(v[0]) * mass[v[1:] + '0']
        mass[v + '0'] = min(upper, mass[v] - best[v + '1'])
        mass[v + '1'] = mass[v] - mass[v + '0']
    for w in leaves:
        if mass[w] < weight(w) * price[w]:
            raise ArithmeticError(f'unpaid demand at {w}, {prices}')
        if mass[w] > weight(w[0]) * (mass[w[1:] + '0'] + mass[w[1:] + '1']):
            raise ArithmeticError(f'dual column at {w}, {prices}')

    # Route a maximizing antichain back to actual sources and test every row.
    stops = []
    b = dict.fromkeys(leaves, Q(0))
    g = dict.fromkeys(leaves, Q(0))
    for v in tree:
        if best[v] == 0 or best[v] != demand[v] or any(v.startswith(u) for u in stops):
            continue
        stops.append(v)
        w = source[v]
        b[w] += weight(v) / weight(w)
        while w != v:
            for leaf in leaves:
                if leaf.startswith(w):
                    g[leaf] += weight(v) / weight(w)
            w = w[1:]
    for w in leaves:
        if residual(g, b, w) != sum(w.startswith(v) for v in stops):
            raise ArithmeticError(f'row mismatch at {w}, {prices}')
    if max(residual(g, b, w) for w in leaves) != 1:
        raise ArithmeticError(f'budget mismatch at {prices}')
    if sum(b[w] * mass[w] for w in leaves) != best['']:
        raise ArithmeticError(f'duality gap at {prices}')

    # Scale into the unit box and add a bonus at every saturated source.
    budget = 1 / max(b.values())
    reward = {w: weight(w) * price[w] + int(b[w] * budget == 1) for w in leaves}
    unpaid = sum(max(0, reward[w] - weight(w) * price[w]) for w in leaves)
    if sum(b[w] * budget * reward[w] for w in leaves) != budget * best[''] + unpaid:
        raise ArithmeticError(f'box reward at {prices}')
    return len(stops)


def singleton(depth: int) -> tuple[int, int]:
    """Compare direct subset enumeration with an independent prefix recursion."""
    count = losses = 0
    for r in range(1, depth + 1):
        for start in range(1 << r):
            x = start
            suffixes = []
            for i in range(r + 1):
                suffixes.append((x % (1 << (r - i)), r - i))
                x = (3 * x + 1) // 2 if x % 2 else x // 2
            w = ''.join(str(y % 2) for y, _ in suffixes[:-1])
            values = [Q(1 << i, 3 ** w[:i].count('1')) for i in range(r + 1)]
            best = max(
                sum(values[i] for i in choice)
                for size in range(1, r + 2)
                for choice in combinations(range(r + 1), size)
                if all(
                    suffixes[i][0] % (1 << suffixes[j][1]) != suffixes[j][0]
                    for i, j in combinations(choice, 2)
                )
            )
            tree = {}
            for v in reversed(nodes(r)):
                demand = weight(v) if w.endswith(v) else Q(0)
                tree[v] = max(demand, tree.get(v + '0', 0) + tree.get(v + '1', 0))
            if tree[''] != weight(w) * best:
                raise ArithmeticError(f'singleton at {r}, {start}')
            losses += best < sum(values[:-1])
            count += 1
    return count, losses


def main() -> int:
    """Compare all nonzero price lists on the stated grids."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    for depth, levels in [(1, 3), (2, 3)] if args.quick else [(1, 3), (2, 4), (3, 2)]:
        tree = nodes(depth)
        leaves = tree[-(1 << depth) :]
        widths = [
            certificates(tree, leaves, prices)
            for prices in product(range(levels), repeat=len(leaves))
            if any(prices)
        ]
        checker.check(
            f'price lists at depth {depth}', len(widths) == levels ** len(leaves) - 1
        )
        checker.check(
            f'full stopping level at depth {depth}', max(widths) == len(leaves)
        )
    depth = 4 if args.quick else 7
    count, losses = singleton(depth)
    checker.check('all singleton starts', count == (2 << depth) - 2)
    checker.check('loss from comparable suffixes', 0 < losses < count)
    print(f'{count} singletons, {losses} below the sum over nonempty suffixes')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
