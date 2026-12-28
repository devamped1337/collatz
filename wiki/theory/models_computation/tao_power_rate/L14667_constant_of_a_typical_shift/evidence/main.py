"""Check the finite steps of the proof for typical shifts and print estimates.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14667_constant_of_a_typical_shift/evidence/main.py
Allow three minutes. With --quick the run takes a few seconds.

With exact arithmetic the program checks:

- for x and k uniform on dyadic ranges, that x and x + k are independent and
  uniform on their cells whenever the cells differ by 1, ..., 2^p - 1, and
  that the other pairs of cells have total probability 2^-p;
- for single shifts, that the mean square of the count gap is the mean number
  of moves, and the bound for the mean square difference between the sum of
  squared block increments and the number of moves;
- along every word of a fixed length, the lower bound for the normalized
  intercept that keeps the collapse date late.

The limits in the claim are not reached by a finite check. The program prints
seeded estimates for random shifts: the rate of moves, the mean gap at the
collapse date against sqrt(r/(gamma pi)), and the departures that follow the
collapse date. No check reads them.
"""

from __future__ import annotations

import math
import random
from collections import Counter
from fractions import Fraction
from itertools import pairwise

from tools import Checker, evidence_parser

Pair = tuple[int, int]

GAMMA = 1 - math.log2(3) / 2


def shortcut(x: int) -> int:
    """Apply the shortcut map to any integer."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def successors(pair: Pair) -> tuple[Pair, Pair]:
    """Return the pairs after one step for lower parity 0 and 1."""
    a, i = pair
    if i % 2 == 0:
        return ((a, i // 2), (a, (3 * i + 1 - 3**a) // 2))
    if a >= 1:
        return ((a + 1, (3 * i + 1) // 2), (a - 1, (i - 3 ** (a - 1)) // 2))
    return ((1, (3 * i + 1) // 2), (1, (1 - 3 * i) // 2))


def check_cells(chk: Checker) -> None:
    """Check independence of the two starts inside their cells."""
    uniform = True
    remaining = True
    for r, p, n in ((5, 2, 6), (6, 3, 7), (7, 2, 7)):
        side = 2 ** (r - p)
        table: dict[tuple[int, int], Counter[tuple[int, int]]] = {}
        for x in range(2**n):
            for k in range(2**r):
                y = x + k
                cell = (x // side, y // side)
                table.setdefault(cell, Counter())[(x % side, y % side)] += 1
        other = 0
        for (low, high), counts in table.items():
            if 1 <= high - low <= 2**p - 1:
                uniform = uniform and len(counts) == side**2
                uniform = uniform and set(counts.values()) == {1}
            else:
                other += sum(counts.values())
        remaining = remaining and other * 2**p == 2 ** (n + r)
    chk.check('the two starts are independent and uniform on their cells', uniform)
    chk.check('the remaining pairs of cells have probability 2^-p', remaining)


def check_blocks(chk: Checker, dates: int) -> None:
    """Check the second moments of the gap over blocks for single shifts."""
    isometry = True
    bound = True
    for k in (1, 7, 64, 100, 3**7, 2**11 + 1):
        for blocks in (1, 2, 3, 4):
            grid = [i * dates // blocks for i in range(blocks + 1)]
            squares = moves_total = error = 0
            for u in range(2**dates):
                x, y, gap, moves = u, u + k, 0, 0
                path = [0]
                for _ in range(dates):
                    change = y % 2 - x % 2
                    gap += change
                    moves += change != 0
                    x, y = shortcut(x), shortcut(y)
                    path.append(gap)
                variation = sum((path[t] - path[s]) ** 2 for s, t in pairwise(grid))
                squares += gap * gap
                moves_total += moves
                error += (variation - moves) ** 2
            lengths = [t - s for s, t in pairwise(grid)]
            isometry = isometry and squares == moves_total
            bound = bound and error <= 2 * sum(v * v for v in lengths) * 2**dates
    chk.check('the mean square gap equals the mean number of moves', isometry)
    chk.check('the block sums approximate the number of moves in mean square', bound)


def check_lower_chain(chk: Checker, depth: int) -> None:
    """Check rho_t >= 3^-(ties left) P_t - Z_t along every word."""
    ok = True
    half = Fraction(1, 2)
    for k in (99991, 2**15, 3**9 + 2):
        # pair, product of the multipliers times k, additive part, ties left
        layer = {((0, k), Fraction(k), Fraction(0), 0)}
        for _ in range(depth):
            following = set()
            for pair, main, extra, left in layer:
                leaving = pair[0] == 0 and pair[1] % 2 == 1
                for bit, image in enumerate(successors(pair)):
                    factor = Fraction(3**bit, 2)
                    state = (
                        image,
                        factor * main,
                        factor * extra + half,
                        left + leaving,
                    )
                    ratio = Fraction(abs(image[1]), 3 ** image[0])
                    ok = ok and ratio >= state[1] / 3 ** state[3] - state[2]
                    following.add(state)
            layer = following
    chk.check('the normalized intercept obeys the lower bound along words', ok)


def mean_walk(m: int) -> float:
    """Return the mean of |S_m| for the simple symmetric walk."""
    q = (m + 1) // 2
    log = math.lgamma(2 * q + 1) - 2 * math.lgamma(q + 1) - 2 * q * math.log(2)
    return 2 * q * math.exp(log)


def run_pair(
    k: int, rng: random.Random, dates: int, target: int, after: int
) -> tuple[int, int, int, int]:
    """Follow one pair to its collapse date.

    Returns the moves before the given number of dates, the departures from a
    tie before collapse, the departures among the first ``target`` steps of
    the same walk, and the departures in ``after`` steps past collapse.
    """
    gap, beta, power = 0, k, 1
    moves = ties = date = 0
    moves_early = ties_target = -1
    remaining = after
    collapse = False
    ties_collapse = 0
    while True:
        if not collapse and abs(beta) <= 5 * power:
            collapse = True
            ties_collapse = ties
        if date == dates:
            moves_early = moves
        if moves == target and ties_target < 0:
            ties_target = ties
        if collapse and date >= dates and moves >= target and remaining <= 0:
            break
        if collapse:
            remaining -= 1
            if gap == 0 and beta == 0:
                if moves_early < 0:
                    moves_early = moves
                # the pair has coalesced: continue the free walk by itself
                height = 0
                for _ in range(target - moves):
                    if height == 0:
                        ties += ties_target < 0
                        height = 1
                    else:
                        height += 1 - 2 * rng.getrandbits(1)
                if ties_target < 0:
                    ties_target = ties
                break
        bit = rng.getrandbits(1)
        if beta % 2 == 0:
            beta = (3 * beta + 1 - power) // 2 if bit else beta // 2
        else:
            moves += 1
            if gap == 0:
                ties += 1
                beta = (1 - 3 * beta) // 2 if bit else (3 * beta + 1) // 2
                gap, power = 1, 3
            elif bit:
                gap -= 1
                power //= 3
                beta = (beta - power) // 2
            else:
                beta = (3 * beta + 1) // 2
                gap += 1
                power *= 3
        date += 1
    return (moves_early, ties_collapse, ties_target, ties - ties_collapse)


def observe(quick: bool) -> None:
    """Print seeded estimates for random shifts of r binary digits."""
    plan = (
        ((64, 500), (128, 300)) if quick else ((64, 20000), (256, 8000), (1024, 5000))
    )
    print('  random shifts with r binary digits (no check):')
    for r, runs in plan:
        rng = random.Random(14667 + r)
        dates = int(0.9 * r / GAMMA)
        target = round(r / (2 * GAMMA))
        rates = []
        shifts = []
        for _ in range(runs):
            k = rng.getrandbits(r - 1) | 1 << (r - 1)
            early, ties, reference, _ = run_pair(k, rng, dates, target, 0)
            rates.append(early / dates)
            shifts.append(ties - reference)
        # the departures of the walk at a fixed number of steps have a known
        # mean and serve as control variate
        change = sum(shifts) / runs
        error = (sum((s - change) ** 2 for s in shifts) / runs / runs) ** 0.5
        mean = mean_walk(target) + change
        leading = math.sqrt(r / (GAMMA * math.pi))
        print(
            f'    r={r}: moves per step before 0.9 r/gamma'
            f' {sum(rates) / len(rates):.4f}, mean gap at collapse {mean:.2f}'
            f' (standard error {error:.2f}), sqrt(r/(gamma pi)) {leading:.2f},'
            f' ratio {mean / leading:.3f}'
        )
    r, runs, after = (64, 200, 1024) if quick else (64, 5000, 4096)
    rng = random.Random(4667)
    late = []
    for _ in range(runs):
        k = rng.getrandbits(r - 1) | 1 << (r - 1)
        late.append(run_pair(k, rng, 0, 0, after)[3])
    mean = sum(late) / runs
    error = (sum((s - mean) ** 2 for s in late) / runs / runs) ** 0.5
    print(
        f'    r={r}: departures from a tie in {after} steps after collapse'
        f' {mean:.2f} (standard error {error:.2f})'
    )


def main() -> int:
    """Run every finite check, then print the observations."""
    args = evidence_parser(__doc__ or 'Check typical shifts.').parse_args()
    chk = Checker()
    check_cells(chk)
    check_blocks(chk, 8 if args.quick else 12)
    check_lower_chain(chk, 8 if args.quick else 12)
    observe(args.quick)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
