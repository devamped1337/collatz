"""Check the combined margin bound from the 40-bit floor.

Run uv run --no-sync python wiki/theory/g0_cycles/L15502_cycles_and_escaping_components/evidence/main.py
from the repository root. Uses the project environment and the standard
library. The full integer and rational calculation over all 519 shells
takes a few seconds. The flag --quick checks only the first eight word
lengths and the separate elementary inequalities. Neither run verifies
the descent certificate or the infinite argument.
"""

from bisect import bisect_left
from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser

FLOOR = 2**40
UNIT = 1024
DEPTH = 519
POTENTIAL = {
    r: c
    for c, residues in (
        (11 * UNIT, (2, 17, 20, 26)),
        (25 * UNIT // 4, (8, 11)),
        (6 * UNIT, (1, 4, 10, 13, 19, 22)),
        (3 * UNIT, (5, 7, 14, 16, 23, 25)),
    )
    for r in residues
}
MINIMUM = {
    2: 3 * FLOOR // 2,
    17: 9 * FLOOR // 4,
    20: 27 * FLOOR // 16,
    26: 27 * FLOOR // 8,
}
BOUND = Fraction(94887314728, 10**12)


def successor(r, bit):
    return (3**bit * r + bit) * 14 % 27


def word_sums(depth):
    """Sum the majorant in units of 1/(3*UNIT), one result per shell."""
    base = {r: c - 1 for r, c in POTENTIAL.items()}
    grid = sorted(
        set(base.values()) | {24 * j * 2**e for j in range(128, 256) for e in range(21)}
    )
    # Each row counts words with rounded value strictly below each grid point.
    # The last entry is the row total, for the threshold at infinity.
    rows = {r: [int(x > start) for x in grid] + [1] for r, start in base.items()}
    splits = [
        (bisect_left(grid, (x + 1) // 2), bisect_left(grid, (3 * (x + UNIT) + 1) // 2))
        for x in grid
    ]
    first = {r: grid.index(start) + 1 for r, start in base.items()}
    cost = [max(0, 36 * UNIT - 2 * x) for x in grid]
    differences = [
        (i, cost[i - 1] - cost[i]) for i in range(1, len(cost)) if cost[i - 1]
    ]
    for m in range(1, depth + 1):
        yield sum(weight * rows[17][i] for i, weight in differences)
        if m == depth:
            break
        next_rows = {}
        for r, offset in first.items():
            even = rows[successor(r, 0)]
            odd = rows[successor(r, 1)]
            next_rows[r] = (
                [0] * offset + [even[i] + odd[j] for i, j in splits[offset:]] + [2**m]
            )
        rows = next_rows


def shell_weight(m):
    """Maximize the reciprocal sum over the 27 possible low residues."""
    size = 2**m
    sums = [Fraction(0)] * 27
    for r, minimum in MINIMUM.items():
        for b in range(54, 108):
            if (b + 1) * size > minimum:
                sums[(r - b * size) % 27] += Fraction(1, b)
    return max(sums)


def exact_cost(r, word):
    """Test every nonempty prefix without grid rounding."""
    alpha = Fraction(1)
    beta = 0
    cost = 12
    for bit in word:
        beta += bit * alpha
        alpha *= Fraction(2, 3**bit)
        r = successor(r, bit)
        cost = min(cost, 11 + beta - alpha * Fraction(POTENTIAL[r] - 1, UNIT))
    return max(0, cost)


def controls(check, sums):
    check.check('potential domain', set(POTENTIAL) == {r for r in range(27) if r % 3})
    check.check('product correction', 11 * DEPTH * UNIT < 3 * FLOOR)
    for r, c in POTENTIAL.items():
        check.check(f'even step at {r}', c <= 2 * POTENTIAL[successor(r, 0)])
        if r not in MINIMUM:
            check.check(
                f'odd step at {r}',
                (UNIT + c) * (3 * FLOOR + 1) <= 2 * FLOOR * POTENTIAL[successor(r, 1)],
            )
    for m, upper in enumerate(sums[:8], 1):
        total = 0
        for suffix in product((0, 1), repeat=m - 1):
            costs = {exact_cost(r, (1, *suffix)) for r in MINIMUM}
            if len(costs) != 1:
                raise ArithmeticError(f'active residues differ for suffix {suffix}')
            total += costs.pop()
        check.check(f'word bound at length {m}', 0 < total <= Fraction(upper, 3 * UNIT))
    check.check('floor excludes low shell', shell_weight(33) == 0 < shell_weight(34))
    check.check('full residue period', shell_weight(40) == shell_weight(58))


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    sums = list(word_sums(8 if args.quick else DEPTH))
    controls(check, sums)
    if args.quick:
        print('Quick mode omits the full shell sum.')
    else:
        check.check('all shell lengths', len(sums) == DEPTH)
        total = sum(
            Fraction(value, 3 * UNIT * 2**m) * shell_weight(m)
            for m, value in enumerate(sums, 1)
        )
        total += Fraction(2400, 2**26)
        check.check('odd reciprocal bound including the tail', total <= 3 * BOUND)
    partial = sum(Fraction(2, j * 3**j) for j in (1, 3, 5))
    check.check('natural margin', BOUND < Fraction(94888, 10**6))
    check.check('binary margin', BOUND < partial * Fraction(136923, 10**6))
    check.check(
        'all reciprocals', (4 + Fraction(1, FLOOR)) * BOUND < Fraction(379550, 10**6)
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
