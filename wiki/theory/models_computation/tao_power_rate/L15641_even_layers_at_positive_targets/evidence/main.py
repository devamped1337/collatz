"""Check the positive-target reduction and the extra tail coefficient.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15641_even_layers_at_positive_targets/evidence/main.py
Both modes take a few seconds or less. Python integers count all dates.
The finite grids do not prove the limit in depth, budget, or target.
"""

from functools import cache
from itertools import accumulate

from tools import Checker, evidence_parser


def forward(y, depth, budget):
    """Record every visit from the whole possible range of starts."""
    counts = [[0] * (budget + 1) for _ in range(depth + 1)]
    for x in range(1, (y << depth) + 1):
        d = j = 0
        while d <= depth and j <= budget:
            if x == y:
                counts[d][j] += 1
            if x % 2:
                x = (3 * x + 1) // 2
                j += 1
            else:
                x //= 2
                d += 1
    return [list(accumulate(row)) for row in counts]


@cache
def restricted(y, d, j):
    """Count histories with final even departure by inverse blocks."""
    if d == 0:
        return 1
    v = 2 * y + 1
    total = restricted(v - 1, d - 1, j)
    while j and v % 3 == 0:
        j -= 1
        v = 2 * v // 3
        total += restricted(v - 1, d - 1, j)
    return total


def split(y, d, j):
    """Sum over the possible trailing odd runs."""
    total = restricted(y, d, j)
    while j and (y + 1) % 3 == 0:
        j -= 1
        y = 2 * (y + 1) // 3 - 1
        total += restricted(y, d, j)
    return total


@cache
def single_steps(residue, d, j):
    """Use j trits of the target and undo only one step at a time."""
    if not j:
        return 1
    total = single_steps(2 * residue % 3**j, d - 1, j) if d else 1
    if residue % 3 == 2:
        total += single_steps((2 * residue - 1) // 3, d, j - 1)
    return total


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    limit, depth, budget = (8, 5, 3) if args.quick else (24, 8, 6)
    check.check('height at last unused level', 2**62 < 3**40 and 2**25 < 3**16)
    check.check('extra numerator', 609 * 6 == 3654 and 400 <= 609)
    check.check('extra coefficient', 1000 * 3654 < 9 * 437223)
    check.check('two payments', 40 * (116 + 9) <= 5000 and 5 * (780 + 9) <= 4000)
    small = large = 0
    for y in range(1, limit + 1):
        rows = forward(y, depth, budget)
        if y == 1:
            check.check('early failure', (rows[2][3], rows[3][3]) == (3, 6))
        for d, row in enumerate(rows):
            for j, expected in enumerate(row):
                count = single_steps(y % 3**j, d, j)
                check.check(
                    f'forward and inverse at {y}, {d}, {j}',
                    count == split(y, d, j) == expected,
                )
                small += 1
    for j in range(budget + 1):
        for residue in range(3**j):
            for d in (40, 64, 65):
                left = single_steps(residue, d, j)
                right = single_steps(residue, d + 1, j)
                check.check(f'ratio at {residue}, {d}, {j}', 8 * right <= 15 * left)
                large += 1
    print('Direct comparisons, residue comparisons', small, large)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
