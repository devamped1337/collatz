"""Check the endpoint inequalities and count collisions at finite heights.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L16227_integer_spacing_and_the_mean_reciprocal/evidence/main.py

Allow one second. Integers and rational arithmetic suffice. These tests
do not establish uniform distribution or the asymptotic estimate.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction

from tools import Checker, evidence_parser


def check_windows(m: int) -> bool:
    """Group odd paths by their gaps and terminal levels."""
    r = 0
    while 3**r < m:
        r += 1
    groups: dict[tuple[tuple[int, ...], int], set[int]] = defaultdict(set)
    for x in range(m | 1, 2 * m, 2):
        gaps = []
        h = 0
        for _ in range(r):
            y = 3 * x + 1
            e = (y & -y).bit_length() - 1
            x = y >> e
            if x < m:
                break
            level = (x // m).bit_length() - 1
            a = level - h + e
            if a not in (1, 2) or (a == 1 and 2 * x < 3 * (m << level)):
                return False
            h = level
            gaps.append(e)
        else:
            groups[tuple(gaps), h].add(x)
    return bool(groups) and all(
        len(ends) <= 2**h and len({x % 3**r for x in ends}) == 1
        for (_, h), ends in groups.items()
    )


def main() -> int:
    """Verify the two limiting rows and the strict exponent comparison."""
    evidence_parser(__doc__ or 'Check the reciprocal bound.', quick=False).parse_args()
    checker = Checker()
    u = Fraction(3, 4)
    checker.check('Carry one', 5 + 7 * u**3 < 8 and 14**2 * u**9 < 8**2)
    checker.check('Carry two', 16 * u**6 < 2 * (1 + 8 * u**4 / 5) and 32 * u**6 < 7)
    mean = 1 + 4 * (u**4 + u**6) / 5
    checker.check('Chord average', mean == Fraction(1429, 1024) < Fraction(7, 5))
    checker.check('Exponent', 3**5 < 2**8 and 4**12 * 7**6 < 3**17 * 5**6)
    for m in (3**6 - 1, 3**6, 3**6 + 1, 3**9):
        checker.check(f'Windows at {m}', check_windows(m))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
