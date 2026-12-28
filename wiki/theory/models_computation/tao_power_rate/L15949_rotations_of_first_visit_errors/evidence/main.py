"""Check rational phase coverage and exact unfolding of a clock row.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15949_rotations_of_first_visit_errors/evidence/main.py
from the repository root with Python and the shared tools.
Use --quick for smaller lists. The checks take a few seconds.
Finite identities do not prove tube estimates or convergence in law.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction

from tools import Checker, evidence_parser

RATIO = Fraction(4, 3)


def visits(n: int, y: int, deadline: int) -> dict[int, Fraction]:
    """List the exact marks, including visits at the cutoff and at zero."""
    marks = {}
    for start in range(1, 2**n + 1):
        x = start
        odds = 0
        product = Fraction(1)
        for t in range(deadline + 1):
            if x == y:
                if product != Fraction(start * 3**odds, y * 2**t):
                    raise ArithmeticError((start, y, t))
                marks[start] = product
                break
            if x % 2:
                product *= Fraction(3 * x, 3 * x + 1)
                odds += 1
                x = (3 * x + 1) // 2
            else:
                x //= 2
    return marks


def reduce_ratio(value: Fraction) -> Fraction:
    """Represent a circular ratio in [1,4/3)."""
    while value >= RATIO:
        value /= RATIO
    while value < 1:
        value *= RATIO
    return value


def optimum(first: list[Fraction], second: list[Fraction], gap: Fraction) -> int:
    """Count unions per first entry by sweep and by testing arc starts."""
    left = Counter()
    right = Counter()
    for a in first:
        intervals = []
        for b in second:
            center = reduce_ratio(b / a)
            for c in (center / RATIO, center, center * RATIO):
                lo = max(Fraction(1), c / gap)
                hi = min(RATIO, c * gap)
                if lo <= hi:
                    intervals.append((lo, hi))
        merged = []
        for lo, hi in sorted(intervals):
            if merged and lo <= merged[-1][1]:
                merged[-1] = (merged[-1][0], max(hi, merged[-1][1]))
            else:
                merged.append((lo, hi))
        for lo, hi in merged:
            left[lo] += 1
            right[hi] += 1
    best = active = 0
    for x in sorted(left.keys() | right.keys()):
        active += left[x]
        best = max(best, active)
        active -= right[x]

    # Start at the left end of a matched arc and go clockwise.
    starts = {reduce_ratio(b / a / gap) for a in first for b in second}
    direct = max(
        sum(
            any(reduce_ratio(s * gap * a / b) <= gap**2 for b in second)
            for a in first
        )
        for s in starts
    )
    if active or best != direct:
        raise ArithmeticError((active, best, direct))
    return best


def lists(checker: Checker, n: int) -> None:
    """Append the suffix to one, and compare short lists with reuse."""
    second = visits(n, 1, 6 * n)
    checker.check('ordinary witnesses', second[1] == second[2] == 1)
    for y in (1, 2, 3, 5, 7, 10):
        first = visits(n, y, 5 * n)
        factor = second[y]
        checker.check(
            f'common rotation for target {y}, {len(first)} entries',
            bool(first) and all(
                reduce_ratio(second[x] / (a * factor)) == 1
                for x, a in first.items()
            ),
        )
        for gap in (Fraction(1), Fraction(101, 100)):
            count = optimum(list(first.values())[:14], list(second.values())[:9], gap)
            checker.check(
                f'closed sweep at {y}, {gap}', 1 <= count <= min(len(first), 14),
            )
    checker.check(
        'one witness can cover both entries',
        optimum([Fraction(1), Fraction(3, 4)], [Fraction(1)], Fraction(1)) == 2,
    )


def rows(checker: Checker, size: int) -> None:
    """Use real visit clocks on a finite circle with several windings."""
    for width in range(3, size + 1):
        for target in (1, 5, 7):
            clock = {}
            for i in range(width):
                x = i + 1
                m = 0
                for _ in range(41):
                    if x == target:
                        clock[i] = m
                        break
                    if x % 2:
                        m -= 1
                        x = (3 * x + 1) // 2
                    else:
                        m += 1
                        x //= 2
            histogram = Counter((i - m) % width for i, m in clock.items())
            for u in range(width):
                lhs = sum(j * histogram[(u + j) % width] for j in range(-6, 7))
                rhs = 0
                for i in range(-46, 47):
                    m = clock.get((u + i) % width)
                    if m is not None and abs(i - m) <= 6:
                        rhs += i - m
                if lhs != rhs:
                    raise ArithmeticError((target, width, u))
        checker.check(
            f'unfolding at width {width}', sum(histogram.values()) == len(clock),
        )


def main() -> int:
    """Check two finite comparisons."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    lists(checker, 6 if args.quick else 8)
    rows(checker, 9 if args.quick else 33)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
