"""Check the attachment of windows to orbit times on finite segments.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/div/L14637_lifetime_window_counts_of_both_exit_types/evidence/main.py
Allow half a minute; --quick takes a few seconds. Integer arithmetic only.

No divergent orbit is known, so no instance of the claim can be tested.
The program tests the step of the proof that is about windows, on finite
segments of distinct values, where the same argument applies:

- at every level the exits of both types together number at most the
  visits to the block, and equal the number of completed runs of odd
  points in the block, counted separately;
- a window with a down-exit that closes inside the segment returns to
  the block without passing over it. At each level, the odd dates after
  down-exits through their first returns (or the segment end) are disjoint
  and all their values are below the upper edge of the block;
- the counts at three levels of the segment that starts at 27.

It also decides the comparison of 2^(0.94996 j + 4.13) with 2^j / j^4 at
the levels 862 and 863, which the proof uses for the display of L537.

Two controls show what the argument needs. On laps of the odd-part
map for 3x - 1 through 17 the values repeat and the windows of one level
have no bound. Pairs of windows of one level, which have no injective
attachment to visits, outnumber the visits on the segment from 199.
"""

from __future__ import annotations

import random

from tools import Checker, evidence_parser

# level, visits, down-exits and up-exits on the segment from 27
WITNESS = [(5, 8, 3, 1), (7, 11, 2, 2), (9, 10, 2, 2)]


def segment(x: int) -> list[int]:
    """Return the shortcut orbit of x before its first repeated value."""
    seen: set[int] = set()
    values = []
    while x not in seen:
        seen.add(x)
        values.append(x)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return values


def level(x: int) -> int:
    """Return j with 2^j <= x < 2^(j+1)."""
    return x.bit_length() - 1


def exits(odd: list[int]) -> dict[int, list[tuple[int, str]]]:
    """List the exits of every level as pairs (index, type)."""
    found: dict[int, list[tuple[int, str]]] = {}
    for i in range(len(odd) - 1):
        j = level(odd[i])
        if odd[i + 1] < 2**j:
            found.setdefault(j, []).append((i, 'down'))
        elif odd[i + 1] >= 2 ** (j + 1):
            found.setdefault(j, []).append((i, 'up'))
    return found


def completed_runs(odd: list[int]) -> dict[int, int]:
    """Count the maximal runs of odd points in one block, except the last."""
    counts: dict[int, int] = {}
    i = 0
    while i < len(odd):
        j = level(odd[i])
        k = i
        while k < len(odd) and level(odd[k]) == j:
            k += 1
        if k < len(odd):
            counts[j] = counts.get(j, 0) + 1
        i = k
    return counts


def visits(values: list[int]) -> dict[int, int]:
    """Count the values in each block."""
    counts: dict[int, int] = {}
    for x in values:
        counts[level(x)] = counts.get(level(x), 0) + 1
    return counts


def examine(x: int) -> tuple[bool, bool, bool, bool]:
    """Test the count, the runs, the returns and the down-window dates."""
    values = segment(x)
    odd = [v for v in values if v % 2]
    found, seen = exits(odd), visits(values)
    count = all(len(items) <= seen[j] for j, items in found.items())
    runs = {j: len(items) for j, items in found.items()} == completed_runs(odd)
    returns = disjoint = True
    for j, items in found.items():
        last = -1
        for i, kind in items:
            if kind == 'down':
                k = i + 1
                while k < len(odd) and odd[k] < 2**j:
                    k += 1
                returns &= k == len(odd) or level(odd[k]) == j
                last_date = min(k, len(odd) - 1)
                disjoint &= i >= last and max(odd[i + 1 : last_date + 1]) < 2 ** (j + 1)
                last = last_date
    return count, runs, returns, disjoint


def check_segments(chk: Checker, starts: int, runs: int) -> None:
    """Run the four tests on small starts and on seeded large starts."""
    draw = random.Random(37)
    pool = list(range(1, starts)) + [draw.getrandbits(400) | 1 for _ in range(runs)]
    results = [examine(x) for x in pool]
    chk.check(
        f'exits of both types number at most the visits on {len(pool)} segments',
        all(r[0] for r in results),
    )
    chk.check('exits equal completed runs at every level', all(r[1] for r in results))
    chk.check('down-windows return without passing over', all(r[2] for r in results))
    chk.check(
        'down-windows at one level use disjoint dates below the upper edge',
        all(r[3] for r in results),
    )


def check_witness(chk: Checker) -> None:
    """Pin the counts of the segment from 27 at three levels."""
    values = segment(27)
    found, seen = exits([v for v in values if v % 2]), visits(values)
    table = []
    for j in (5, 7, 9):
        kinds = [kind for _, kind in found[j]]
        table.append((j, seen[j], kinds.count('down'), kinds.count('up')))
    chk.check(
        'the segment from 27 has the recorded counts at levels 5, 7, 9',
        table == WITNESS,
        f'(level, visits, down, up) = {table}',
    )


def check_controls(chk: Checker, laps: int) -> None:
    """Show that repeated values and pairs of windows escape the bound."""
    cycle = [17, 25, 37, 55, 41, 61, 91]
    chk.check(
        'the seven odd values form a cycle of the map with 3x - 1',
        all(odd_part(3 * x - 1) == y for x, y in zip(cycle, cycle[1:] + cycle[:1])),
    )
    found = exits(cycle * laps + cycle[:1])
    windows = sum(kind == 'down' for _, kind in found[6])
    chk.check(
        f'{laps} laps have one down-window per lap at level 6, above 17.43 * 2^6',
        windows == laps and windows * 100 > 1743 * 2**6,
    )
    values = segment(199)
    count = len(exits([v for v in values if v % 2])[7])
    pairs, seen = count * (count - 1) // 2, visits(values)[7]
    print(f'  segment from 199, level 7: {pairs} pairs of windows, {seen} visits')
    chk.check('pairs of windows outnumber the visits there', (pairs, seen) == (15, 14))


def check_display(chk: Checker) -> None:
    """Compare the two bounds in the display of L537 at two levels."""
    # 0.05004 j - 4.13 >= 4 log2 j, multiplied by 25000
    holds = [2 ** (1251 * j - 103250) >= j**100000 for j in (862, 863)]
    chk.check(
        '2^(0.94996 j + 4.13) <= 2^j/j^4 holds at 863 and fails at 862',
        holds == [False, True],
    )


def odd_part(x: int) -> int:
    """Divide out every factor of two."""
    while x % 2 == 0:
        x //= 2
    return x


def main() -> int:
    """Run every check and return a nonzero exit code on failure."""
    args = evidence_parser(__doc__ or 'Check the window counts.').parse_args()
    chk = Checker()
    check_segments(chk, 2**10 if args.quick else 2**16, 20 if args.quick else 200)
    check_witness(chk)
    check_controls(chk, 2000)
    check_display(chk)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
