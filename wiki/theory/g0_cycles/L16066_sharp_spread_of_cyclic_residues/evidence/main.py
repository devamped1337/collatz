"""Test the short-interval classification and the carry criterion.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L16066_sharp_spread_of_cyclic_residues/evidence/main.py
The integer graph check covers all 217 windows in both modes. Full
mode tests words through length 13 and multipliers through 100, quick
mode through 8 and 9. Both take a few seconds or less with standard
Python and repository helpers. Cycle exclusion is not tested in general.
"""

from __future__ import annotations

from itertools import product

from tools import Checker, evidence_parser

CELLS = 300
WIDTH = 84
CYCLE = (72, 36, 54, 81, 32, 48)
Word = tuple[int, ...]
Edge = tuple[int, int, int]


def labels(word: Word, sites: Word, d: int) -> tuple[tuple[int, int], ...]:
    """Recover the slope numerator and the signed translation for each step."""
    result = []
    for i, digit in enumerate(word):
        slope = 3**digit
        shift, error = divmod(2 * sites[(i + 1) % len(word)] - slope * sites[i], d)
        if error:
            raise ArithmeticError((word, sites, i))
        result.append((slope, shift))
    return tuple(result)


def edges(i: int) -> list[Edge]:
    """Intersect the half-open affine images with target cells."""
    result = []
    for slope, shifts in ((1, (0, 1)), (3, (-2, -1, 0, 1))):
        for shift in shifts:
            low = slope * i + CELLS * shift
            high = low + slope
            for j in range(max(0, low // 2), min(CELLS, (high + 1) // 2)):
                result.append((j, slope, shift))
    return result


def components(first: int, graph: list[list[Edge]]) -> list[set[int]]:
    """Find mutual reachability within one window by transitive closure."""
    window = range(first, first + WIDTH)
    rows = {i: 1 << i for i in window}
    for i in window:
        for j, _, _ in graph[i]:
            if j in window:
                rows[i] |= 1 << j
    for j in window:
        flag = 1 << j
        targets = rows[j]
        for i in window:
            if rows[i] & flag:
                rows[i] |= targets
    # Identical rows mean mutual reachability because rows include the diagonal.
    groups: dict[int, set[int]] = {}
    for i in window:
        groups.setdefault(rows[i], set()).add(i)
    return list(groups.values())


def phase_test(
    group: set[int],
    graph: list[list[Edge]],
    target: tuple[tuple[int, int], ...],
) -> bool:
    """Require every internal step to match one phase assignment."""
    # The unique zero in the six-step target fixes a phase at an internal zero.
    start = next(
        i for i in group if any(slope == 1 and j in group for j, slope, _ in graph[i])
    )
    phase = {start: 0}
    todo = [start]
    while todo:
        i = todo.pop()
        next_phase = (phase[i] + 1) % len(target)
        for j, slope, shift in graph[i]:
            if j not in group:
                continue
            if (slope, shift) != target[phase[i]]:
                return False
            if j not in phase:
                phase[j] = next_phase
                todo.append(j)
            elif phase[j] != next_phase:
                return False
    return set(phase) == group


def windows() -> tuple[int, int]:
    """Classify components admitting a zero and at least two distinct centers."""
    word = (0, 1, 1, 1, 1, 1)
    direct = labels(word, CYCLE, 179)
    mirror = labels(word, tuple(179 - x for x in CYCLE), 179)
    graph = [edges(i) for i in range(CELLS)]
    counts = [0, 0]
    for first in range(CELLS - WIDTH + 1):
        for group in components(first, graph):
            pairs = {
                (slope, shift)
                for i in group
                for j, slope, shift in graph[i]
                if j in group
            }
            if not any(slope == 1 for slope, _ in pairs):
                continue
            if len({shift if slope == 1 else -shift for slope, shift in pairs}) < 2:
                continue
            if phase_test(group, graph, direct):
                counts[0] += 1
            elif phase_test(group, graph, mirror):
                counts[1] += 1
            else:
                raise ArithmeticError((first, group))
    return counts[0], counts[1]


def residues(word: Word, d: int) -> Word:
    """Compose the numerator maps independently for every rotation."""
    sites = []
    for j in range(len(word)):
        c = 0
        for i, digit in enumerate(word[j:] + word[:j]):
            if digit:
                c = 3 * c + (1 << i)
        sites.append(c % d)
    return tuple(sites)


def carries(limit: int) -> int:
    """Test the spread dichotomy and identify all small zero cases."""
    count = 0
    for n in range(1, limit + 1):
        for word in product(range(2), repeat=n):
            d = 2**n - 3 ** sum(word)
            if d <= 0 or not any(word):
                continue
            sites = residues(word, d)
            labels(word, sites, d)
            trivial = all(word[i] != word[i - 1] for i in range(n))
            spread = max(sites) - min(sites)
            if (spread == 0) != trivial or (sites[0] == 0) != trivial:
                raise ArithmeticError((word, sites))
            if not trivial and 300 * spread <= 83 * d:
                raise ArithmeticError((word, spread, d))
            count += 1
    return count


def main() -> int:
    """Run the graph check, exact witnesses, and finite carry tests."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    check.check(
        '84 cells cover 83/300 and force six phases in both orientations',
        300 * (WIDTH - 1) >= 83 * CELLS and windows() == (6, 6),
    )
    check.check('sharp spread', max(CYCLE) - min(CYCLE) == 49 and 300 * 49 < 83 * 179)
    for b in range(1, 10 if args.quick else 101):
        d = 2 * b + 1
        step = (b + 1) * pow(b, -1, d)
        x = b * step % d
        check.check(f'two-cycle for b={b}', x == b + 1 and x * step % d == b)
    word = (0, 0, 0, 1)
    example = (6, 3, 8, 4)
    labels(word, example, 13)
    check.check(
        'noncanonical counterexample to the general two-fifths floor',
        example != residues(word, 13) and 5 * (max(example) - min(example)) < 26,
    )
    check.check(
        'canonical spread 15/37',
        residues((0, 0, 1, 1, 0, 1), 37) == (18, 9, 23, 16, 24, 12),
    )
    count = carries(8 if args.quick else 13)
    check.check(f'{count} subcritical words', count == (397 if args.quick else 13509))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
