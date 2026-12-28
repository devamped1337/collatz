"""Certify the terminal collision bounds of L15362.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/L15362_terminal_collisions_for_mahler_words/evidence/main.py

Both modes use Python integers and tools to check all rows at depth 63.
Allow a few seconds. Direct collision examples run through length 10
(8 with --quick). The modular limit and the graph comparison are on paper.
"""

from __future__ import annotations

from collections import Counter
from itertools import product

from tools import Checker, evidence_parser

DEPTH = 63
DEN = 10**14
LOWER = 257222225720195
UPPER = 257222225722566

Pair = tuple[int, int]
Table = list[Pair]
Rows = list[list[int]]


def endpoint() -> list[int]:
    """Generate the expansion of 1 with remainder numerator over 2**j."""
    digits = []
    remainder = 1
    for j in range(1, DEPTH + 1):
        digit, remainder = divmod(3 * remainder, 2**j)
        digits.append(digit)
    return digits


def outer_table(digits: list[int]) -> Table:
    """Track all matching suffix lengths, including the empty suffix."""
    table = []
    for j in range(DEPTH):
        matches = [i for i in range(j + 1) if digits[:i] == digits[j - i : j]]
        zero = one = 0
        for i in matches:
            if digits[i] == 0:
                one = -1
                if i + 1 < DEPTH:
                    zero = i + 1
            elif one >= 0 and i + 1 < DEPTH:
                one = i + 1
        table.append((zero, one))
    return table


def check_reader(checker: Checker, digits: list[int], table: Table) -> None:
    """Check the forward table and the signs of the first-return polynomial."""
    expected = [(0, j + 1) if d else (j + 1, -1) for j, d in enumerate(digits[:-1])]
    checker.check('outer transitions', table == [*expected, (0, -1)])
    checker.check('last reset at length 54', digits[53:] == [1] + [0] * 9)
    lengths = [j + 1 for j, (a, _) in enumerate(table) if a == 0]
    for p, q in ((3, 2), (150000000001, 10**11)):
        gap = sum(q**i * p ** (DEPTH - i) for i in lengths) - p**DEPTH
        checker.check(f'return sign at {p}/{q}', gap > 0 if q == 2 else gap < 0)


def energy_rows(table: Table) -> Rows:
    """Join ordered pairs of transitions with the same digit sum."""
    pairs = {}
    for x in range(len(table)):
        for y in range(x, len(table)):
            by_sum: list[list[Pair]] = [[], [], []]
            for a, i in enumerate(table[x]):
                for b, j in enumerate(table[y]):
                    if min(i, j) >= 0:
                        by_sum[a + b].append((min(i, j), max(i, j)))
            pairs[x, y] = by_sum

    states = [((0, 0), (0, 0))]
    indices = {states[0]: 0}
    rows = []
    for left, right in states:
        row = []
        for first, second in zip(pairs[left], pairs[right], strict=True):
            for u, v in product(first, second):
                child = (min(u, v), max(u, v))
                if child not in indices:
                    indices[child] = len(states)
                    states.append(child)
                # Keep repeated edges from distinct choices of four bits.
                row.append(indices[child])
        rows.append(row)
    return rows


def examples(checker: Checker, table: Table, limit: int) -> list[int]:
    """Prepend digits, checking every suffix by the strict backward test."""
    words = [0]
    counts = []
    for n in range(1, limit + 1):
        # The backward value at the new head is 2*C/3**n.
        values = [d * 3 ** (n - 1) + 2 * c for d in (0, 1) for c in words]
        words = [c for c in values if 2 * c < 3**n]
        sums = Counter(a + b for a in words for b in words)
        residues: Counter[int] = Counter()
        for value, count in sums.items():
            residues[value % (2**n)] += count
        exact = sum(v * v for v in sums.values())
        modular = sum(v * v for v in residues.values())
        # Compare with the ceiling map on one period of starting floors.
        starts = []
        for x in range(2**n):
            state, y = 0, x
            for _ in range(n):
                state = table[state][y % 2]
                if state < 0:
                    break
                y = (3 * y + 1) // 2
            else:
                starts.append(x)
        pairs = Counter((a + b) % (2**n) for a in starts for b in starts)
        checker.check(
            f'length {n} modular count from floors',
            len(starts) == len(words) and sum(v * v for v in pairs.values()) == modular,
        )
        checker.check(
            f'length {n} modular lower bounds',
            modular > exact and modular * 2**n >= len(words) ** 4,
        )
        counts.append(exact)
    return counts


def check_rows(checker: Checker, rows: Rows, exact: list[int], *, inner: bool) -> None:
    """Compare A**180 times the ones vector with its immediate predecessor."""
    label = 'inner' if inner else 'outer'
    checker.check(f'{label} reachable rows', len(rows) == (6034 if inner else 8505))
    current = [1] * len(rows)
    for step in range(1, 181):
        previous = current
        current = [sum(previous[i] for i in row) for row in rows]
        if step <= len(exact):
            checker.check(
                f'{label} length {step} exact count', current[0] == exact[step - 1]
            )
    checker.check(f'{label} positive vector', min(previous) > 0)
    if inner:
        margins = [DEN * a - LOWER * b for a, b in zip(current, previous)]
    else:
        margins = [UPPER * b - DEN * a for a, b in zip(current, previous)]
    checker.check(f'{label} strict row inequalities', min(margins) > 0)


def main() -> int:
    """Reconstruct both graphs and check the rational bounds."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    digits = endpoint()
    outer = outer_table(digits)
    check_reader(checker, digits, outer)
    inner = [*outer[:53], (0, -1)]
    exact = examples(checker, outer, 8 if args.quick else 10)
    check_rows(checker, energy_rows(inner), exact, inner=True)
    check_rows(checker, energy_rows(outer), exact, inner=False)
    checker.check('uniform rate below lower endpoint', 81 * DEN < 32 * LOWER)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
