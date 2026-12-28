"""Check two lifts, rational phase discrepancy and additive restrictions.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16158_real_dilations_of_orbit_labels/evidence/main.py
Allow a few seconds with repository tools and exact Python integers.
Use --quick for smaller words, denominators and sets of slopes.
Finite checks only. This does not certify any asymptotic estimate.
"""

from __future__ import annotations

from collections import Counter
from itertools import combinations
from math import comb, gcd

from tools import Checker, evidence_parser


def advance(x: int, n: int) -> tuple[int, int]:
    """Iterate the shortcut, returning the final site and odd count."""
    count = 0
    for _ in range(n):
        count += x % 2
        x = 3 * (x // 2) + 2 if x % 2 else x // 2
    return x, count


def check_lifts(check: Checker, n: int) -> None:
    """Check the mean correction and both orientations of the terminal ratio."""
    width = 1 << n
    rows = [advance(u, n) for u in range(width)]
    correction = sum(width * site - u * 3**j for u, (site, j) in enumerate(rows))
    check.check(f'mean correction {n}', 4 * correction == n * width**2)
    for k in range(-2, 3):
        first = 3 ** max(k, 0)
        second = 3 ** max(-k, 0)
        cells = first * second * width
        counts = Counter()
        for i in range(cells):
            # Sample the left endpoints of the common refinement in phi.
            u = second * width * i // cells
            site, count = advance(u, n)
            counts[count] += 1
            for v in (1, 7):
                numerator = first * (v * cells + i)
                x = numerator // cells
                y = numerator * width * second // (cells * first)
                check.check(
                    f'terminal pair {n}, {k}, {i}, {v}',
                    x == first * v + first * i // cells
                    and advance(y, n) == (3**count * second * v + site, count),
                )
        expected = {j: first * second * comb(n, j) for j in range(n + 1)}
        check.check(f'binomial terminal count {n}, {k}', counts == expected)


def check_phases(check: Checker, limit: int) -> int:
    """Measure maximum interval discrepancy directly at all jumps of the count."""
    cases = 0
    for q in range(2, limit + 1):
        modulus = q * q
        for p in range(1, q):
            if gcd(p, q) != 1:
                continue
            for a in (1, 3, 9):
                for sign in (-1, 1):
                    step = a * (p * q + sign)
                    phases = sorted(i * step % modulus for i in range(q))
                    before = [i * modulus - q * z for i, z in enumerate(phases)]
                    # Add one jump to get the discrepancy just after each point.
                    spread = max(before) + modulus - min(before)
                    check.check(
                        f'phase discrepancy {p}/{q}, {a}, {sign}',
                        spread <= 3 * a * modulus,
                    )
                    cases += 1
    return cases


def check_sums(check: Checker, bound: int, max_length: int) -> int:
    """Enumerate all ternary sums and all pairs of retained progression ends."""
    scale = 6 ** (2 * bound)
    slopes = set()
    for b in range(-bound, bound + 1):
        for a in range(-2 * bound, 2 * bound + 1):
            value = 2 ** (2 * bound + a) * 3 ** (2 * bound + b)
            if scale <= value and 2 * value <= 3 * scale:
                slopes.add(value)

    sums = {0}
    for value in slopes:
        sums = {total + digit * value for total in sums for digit in range(3)}
    check.check('distinct ternary sums', len(sums) == 3 ** len(slopes))
    for length in range(2, max_length + 1):
        span = length - 1
        allowed = 2
        while 3 ** (allowed - 1) <= span:
            allowed += 1
        scaled = {span * value for value in slopes}
        for left, right in combinations(sorted(slopes), 2):
            count = sum(
                span * left + i * (right - left) in scaled for i in range(length)
            )
            check.check(f'progression {length}, {left}, {right}', count <= allowed)
    return len(slopes)


def main() -> int:
    """Check each finite identity without sampling a random path."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    maximum, limit, bound, length = (5, 17, 4, 10) if args.quick else (9, 53, 8, 40)
    for n in range(maximum + 1):
        check_lifts(check, n)
    cases = check_phases(check, limit)
    size = check_sums(check, bound, length)
    print(
        'Maximum date, phase grids, slopes, ternary sums', maximum, cases, size, 3**size
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
