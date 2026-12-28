"""Check first crossings, inverse-gap counts, and refinement identities.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16118_conditional_low_rows/evidence/main.py
Use exact integers and the shared evidence tools. Full and quick modes
check crossing clocks through 10 and 7, offset depths through 12 and 8,
and edge refinements through 6 and 5. Allow a few seconds.
These are finite arithmetic checks, not estimates of asymptotic rates.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from itertools import pairwise, product
from math import comb, isqrt

from tools import Checker, evidence_parser


def state(x: int, t: int) -> tuple[int, int]:
    """Return the shortcut endpoint and number of odd departures."""
    count = 0
    for _ in range(t):
        count += x % 2
        x = (3 * x + 1 if x % 2 else x) // 2
    return x, count


def lift(y: int, i: int) -> int:
    """Iterate the positive lift directly."""
    for _ in range(i):
        y = 3 * y + (y & -y)
    return y


def crossings(b: int, check: Checker) -> tuple[int, int]:
    """For Q=1 group first downward crossings from rows of tags four to six."""
    total = groups = 0
    for x in range(1 << b, 2 << b):
        hits: dict[int, set[int]] = defaultdict(set)
        for a in range(4, 7):
            radius = 1 << (2 * a - 8)
            for c in range(-radius, radius + 1):
                y, count = 3**a * x + c, a
                for t in range(1, b + 1):
                    count += y % 2
                    y = (3 * y + 1 if y % 2 else y) // 2
                    if 2 * count - t <= 4:
                        offset = (y << t) - 3**count * x
                        check.check(
                            'crossing interval',
                            2 * count == t + 4
                            and t >= 2 * a - 4
                            and -(1 << t) <= offset < 4 << t,
                        )
                        hits[t].add(y)
                        total += 1
                        break
        for sites in hits.values():
            check.check('bounded states', len(sites) <= 5)
            groups += len(sites)
    return total, groups


def residues(a: int) -> dict[int, Counter[int]]:
    """Count the least gap sums for each terminal residue using all gap tuples."""
    modulus = 3**a
    period = 2 * 3 ** (a - 1)
    counts: dict[int, Counter[int]] = defaultdict(Counter)
    for gaps in product(range(1, period + 1), repeat=a):
        t = c = 0
        for i, gap in enumerate(gaps):
            t += gap
            c += 3**i * pow(2, -t, modulus)
        counts[c % modulus][t] += 1
    return counts


def inverse_counts(depth: int, check: Checker) -> int:
    """Compare residue quasipolynomials with forward counts over four blocks."""
    tables = {a: residues(a) for a in (1, 2, 3)}
    tests = 0
    for h in range(depth + 1):
        actual = Counter(state(j, h) for j in range(1, 4 << h))
        for a, table in tables.items():
            period = 2 * 3 ** (a - 1)
            for c in range(1, 4 * 3**a):
                if c % 3 == 0:
                    continue
                sums = table[c % 3**a]
                predicted = sum(
                    n * comb(a + (h - s) // period, a) for s, n in sums.items()
                )
                check.check(
                    f'inverse row {h}, {a}, {c}',
                    sums.total() == period ** (a - 1)
                    and predicted == actual[c, a]
                    and predicted >= comb(h // 4, a),
                )
                tests += 1
    return tests


def grids(m: int, depth: int, check: Checker) -> tuple[int, int, int]:
    """Compare two consecutive levels while conditioning on the original edge."""
    n = 3 * m // 2
    retained = pairs = transports = 0
    start = (1 << (2 * m)) + isqrt(2 << (2 * n))
    for x in range(start, start + (1 << (depth + 2))):
        if state(x, n) == state(x + 1, n):
            continue
        retained += 1
        parents = {state(u, m): lift(u, m) for u in (x, x + 1)}
        low = min(parents, key=lambda z: z[1])
        previous = set()
        for h in range(depth + 1):
            colors = [state((x << h) + j, m + h) for j in range((1 << h) + 1)]
            current = set()
            for j, z in enumerate(colors):
                if z == low:
                    current.add(j)
                if z in parents:
                    check.check(
                        'lift transport', lift((x << h) + j, m) == parents[z] << h
                    )
                    transports += 1
            if h:
                check.check(
                    'persistent points',
                    {j // 2 for j in current if not j % 2} == previous,
                )
            if h >= 3 and set(colors) == set(parents):
                exceptions = sum(state(j, 3)[1] >= 2 for j in current)
                changes = sum(a != b for a, b in pairwise(colors))
                check.check(
                    'incidence error',
                    abs(changes - 2 * len(previous) + 1) <= 2 * exceptions,
                )
                pairs += 1
            previous = current
    return retained, pairs, transports


def main() -> int:
    """Run the selected arithmetic checks."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    b, upper, m, depth = (7, 8, 128, 5) if args.quick else (10, 12, 128, 6)
    counts = crossings(b, check), inverse_counts(upper, check), grids(m, depth, check)
    expected = (
        ((66, 50), 936, (58, 14, 2524))
        if args.quick
        else ((1695, 793), 1352, (113, 30, 8710))
    )
    check.check('all three scans', counts == expected)
    print('Crossings and classes, inverse rows, parents, grids and transports', counts)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
