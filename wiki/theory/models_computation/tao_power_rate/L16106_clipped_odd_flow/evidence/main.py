"""Check finite product maxima, clipping losses, and odd cut prices.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16106_clipped_odd_flow/evidence/main.py
Use exact integers, fractions, and tools. Allow a few seconds.
The checks concern finite identities, without testing the asymptotic inputs.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def check_products(length: int, check: Checker) -> None:
    """Compare the product maximum with its successive expectation increments."""
    bound = (3**length).bit_length()
    denominator = 2**bound
    mean = [Fraction(0)] * (length + 1)
    gain = mean.copy()
    for gaps in product(range(1, bound + 1), repeat=length):
        weight = Fraction(1, 2 ** sum(g - (g == bound) for g in gaps))
        mean[0] += weight
        value = Fraction(1)
        maximum = 0
        for j, g in enumerate(gaps, 1):
            value *= Fraction(3, 2**g)
            maximum = max(maximum, value)
            mean[j] += weight * max(1, maximum)
            # A first gap at the cutoff leaves the positive-time peak
            # below one. Average its scaling over the geometric tail.
            peak = maximum * Fraction(2, 3) if gaps[0] == bound else maximum
            gain[j] += weight * max(0, 1 - peak)
    check.check('collapsed gap cannot set a record', denominator > 3**length)
    check.check('unit mass', mean[0] == 1)
    for j in range(1, length + 1):
        check.check(f'increment {j}', mean[j] - mean[j - 1] == gain[j])


def check_clipping(length: int, check: Checker) -> int:
    """Accumulate the full law of past peaks by forward transport."""
    law = [{Fraction(1): Fraction(1)}]
    live = [Fraction(1)]
    cap = Fraction(5, 4)
    strict = 0
    for date in range(1, length + 1):
        size = 3**date
        period = 2 * (size // 3)
        weights = [defaultdict(Fraction) for _ in range(size)]
        incoming = [Fraction(0)] * size
        for x, paths in enumerate(law):
            for gap in range(1, period + 1):
                y = (3 * x + 1) * pow(2, -gap, size) % size
                factor = Fraction(3 << (period - gap), (1 << period) - 1)
                incoming[y] += factor * live[x]
                for peak, mass in paths.items():
                    weights[y][peak] += factor * mass
        law = []
        live = [min(cap, mass) for mass in incoming]
        for y, paths in enumerate(weights):
            current = sum(paths.values())
            row = defaultdict(Fraction)
            for peak, mass in paths.items():
                row[max(peak, current)] += mass
            law.append(row)
            upper = sum(mass * max(0, 1 - cap / peak) for peak, mass in row.items())
            loss = current - live[y]
            check.check(f'peak bound at {date}, {y}', 0 <= loss <= upper)
            strict += loss < upper
        check.check(f'mean {date}', sum(sum(row.values()) for row in law) == size)
    check.check('conditioning matters', strict > 0)
    return strict


def check_cuts(depth: int, check: Checker) -> int:
    """Compare all antichain prices with capped continuation values."""
    levels = [[1]]
    children = {}
    for _ in range(depth):
        next_level = []
        for y in levels[-1]:
            children[y] = [
                v // 3 for g in range(1, 8) if (v := (y << g) - 1) > 3 and v % 3 == 0
            ]
            next_level.extend(children[y])
        levels.append(next_level)

    unit = {x: Fraction(int(x % 3 != 0), x) for x in levels[-1]}
    cuts = {x: [(x,)] for x in levels[-1]}
    value = {x: Fraction(1, x) for x in levels[-1]}
    for level in reversed(levels[:-1]):
        for y in level:
            row = children[y]
            unit[y] = sum(unit[x] for x in row)
            value[y] = min(Fraction(1, y), sum(value[x] for x in row))
            cuts[y] = [(y,)] + [
                sum(parts, ()) for parts in product(*(cuts[x] for x in row))
            ]
    prices = [(sum(Fraction(1, y) for y in cut), cut) for cut in cuts[1]]
    best = min(price for price, _ in prices)
    check.check('full cut list', len(prices) == {3: 35, 4: 1227}[depth])
    check.check('minimum cut equals maximum flow', best == value[1] > 0)
    for price, cut in prices:
        if price != best:
            continue
        check.check('cut measures the rays', sum(unit[y] for y in cut) == unit[1])
        for j, level in enumerate(levels):
            early = set(cut).intersection(x for sites in levels[:j] for x in sites)
            charge = sum(Fraction(1, y) for y in early)
            surviving = [y for y in level if not blocked(y, j, early)]
            capacity = sum(value[y] for y in surviving)
            check.check(f'continuation {j}', charge + capacity == best)
            for b in (Fraction(1, 3), Fraction(1), Fraction(4)):
                paid = {y: min(Fraction(1, y), b * unit[y]) for y in level}
                for earlier in reversed(levels[:j]):
                    for y in earlier:
                        paid[y] = min(Fraction(1, y), sum(paid[x] for x in children[y]))
                line = charge + b * sum(unit[y] for y in surviving)
                check.check(f'majorant {j}, {b}', paid[1] <= line)
    return len(prices)


def blocked(y: int, j: int, early: set[int]) -> bool:
    """Test for a strictly earlier cut vertex by ordinary forward iteration."""
    for _ in range(j):
        z = 3 * y + 1
        y = z // (z & -z)
        if y in early:
            return True
    return False


def main() -> int:
    """Run all three checks at the selected length."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    length = 3 if args.quick else 4
    check_products(length, check)
    strict = check_clipping(length, check)
    count = check_cuts(length, check)
    print('Depth, strict peak inequalities, cuts', length, strict, count)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
