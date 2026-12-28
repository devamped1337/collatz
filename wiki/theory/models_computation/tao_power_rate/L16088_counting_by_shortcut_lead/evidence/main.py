"""Check the inverse segments and the optimization in the lead count.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16088_counting_by_shortcut_lead/evidence/main.py
Use --quick for depth 10 and time budget 16 in place of 20 and 48.
Both modes take a few seconds or less with integers, fractions, and
the repository helpers. Finite trees use heights stopped at the
target. They do not test any escaping component or limiting exponent.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser


def segment(start: int, target: int, length: int, odd: int) -> int:
    """Find both minima on a forward segment and check each incoming suffix."""
    path = [start]
    counts = [0]
    product = Fraction(1)
    for _ in range(length):
        x = path[-1]
        if x % 2:
            product *= Fraction(3 * x + 1, 3 * x)
        path.append((3 * x + 1) // 2 if x % 2 else x // 2)
        counts.append(counts[-1] + x % 2)
    if path[-1] != target or counts[-1] != odd:
        raise ArithmeticError((start, target, length, odd))
    heights = [
        Fraction((1 << (length - t)) * target, 3 ** (odd - r))
        for t, r in enumerate(counts)
    ]
    if heights[0] != start * product:
        raise ArithmeticError((start, target, 'height'))
    cuts = [row.index(min(row)) for row in (path, heights)]
    for t in cuts:
        if not path[t] % 2 or (counts[t] and path[t] % 3 == 0):
            raise ArithmeticError((start, t, 'least site'))
        for i in range(t):
            if (1 << (t - i)) <= 3 ** (counts[t] - counts[i]):
                raise ArithmeticError((start, i, t, 'suffix'))
    return int(cuts[0] != cuts[1])


def inverse(depth: int) -> tuple[int, int]:
    """Enumerate the inverse tree at each target, including mixed minima."""
    total = different = 0
    for y in range(1, 20, 2):
        layer = [(y, 0)]
        for h in range(depth + 1):
            total += len(layer)
            for x, odd in layer:
                different += segment(x, y, h, odd)
            layer = [(2 * x, r) for x, r in layer] + [
                ((2 * x - 1) // 3, r + 1) for x, r in layer if x % 3 == 2
            ]
    return total, different


def rows(limit: int) -> int:
    """Maximize the integer row bounds at budgets with integral optimizers."""
    candidates = []
    budgets = []
    for t in range(1, limit + 1):
        for r in range(t + 1):
            cost = Fraction(1 << t, 3**r)
            if cost < 1:
                continue
            score = Fraction(t**t, r**r * (t - r) ** (t - r) * 3**r)
            candidates.append((t, cost, score if 2 * r <= t else cost))
            if 2 * r == t and t < limit:
                budgets.append((limit, cost, cost))
            if 2 * r <= t <= 4 * r:
                budgets.append((t, cost, score))
            if 4 * r == t:
                budgets.append((t, 1 << t, Fraction(4, 3) ** t))
    for time, size, expected in budgets:
        best = max(q for t, cost, q in candidates if t <= time and cost <= size)
        if best != expected:
            raise ArithmeticError((time, size, best, expected))
    return len(budgets)


def main() -> int:
    """Run the selected finite checks."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    depth, limit = (10, 16) if args.quick else (20, 48)
    total, different = inverse(depth)
    cases = rows(limit)
    expected = (707, 47) if args.quick else (13233, 1092)
    check.check(
        f'{total} segments, {different} distinct cuts', (total, different) == expected
    )
    check.check(f'{cases} budget pairs', cases == (51 if args.quick else 347))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
