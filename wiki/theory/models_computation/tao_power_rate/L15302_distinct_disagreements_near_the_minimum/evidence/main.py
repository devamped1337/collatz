"""Check the disjoint descent paths and the strict cutoff obstruction for L15302.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15302_distinct_disagreements_near_the_minimum/evidence/main.py
Both modes take a few seconds or less. Use the repository checker, Python
integers and fractions. The finite checks cover the binary partition, the
odd departure formulas and all permitted branches to depth 54. Invariance,
extension to arbitrary depths and the first-exit argument are on paper.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations

from tools import Checker, evidence_parser

# Binary leaves (length, residue), grouped by subtraction list.
ROWS = {
    '': [
        (1, 0),
        (2, 1),
        (4, 3),
        (5, 11),
        (5, 23),
        (7, 59),
        (7, 7),
        (8, 219),
        (8, 123),
        (8, 39),
        (10, 423),
        (12, 1703),
        (15, 2727),
        (18, 109223),
    ],
    'A': [
        (4, 15),
        (7, 103),
        (8, 91),
        (8, 251),
        (10, 167),
        (12, 3751),
        (13, 6823),
        (15, 19111),
        (16, 10919),
        (18, 240295),
        (20, 961191),
        (23, 4893351),
        (26, 61516455),
    ],
    'B': [(7, 27)],
    'AC': [(7, 71), (12, 679)],
    'AD': [
        (10, 935),
        (15, 27303),
        (18, 43687),
        (20, 436903),
        (21, 1747623),
        (23, 699047),
        (24, 2796199),
        (26, 27962023),
        (27, 111848103),
    ],
    'ACE': [(20, 174759), (23, 6990503), (26, 11184807)],
    'ACEG': [(27, 44739239)],
}

# A triple (t,d,b) stands for (d*y+b)/2^t.
MARKS = {
    'A': (1, 3, 1),
    'B': (4, 27, 23),
    'C': (4, 27, -13),
    'D': (7, 243, -5),
    'E': (12, 6561, -4615),
    'G': (20, 1594323, -1494181),
}
LOWER = 10**6
RATIO = Fraction(101364, 100000)


def check_paths(check: Checker) -> None:
    """Propagate the affine numerators on each prescribed binary class."""
    rows = [row for group in ROWS.values() for row in group]
    check.check(
        '43 binary classes cover exactly once',
        len(rows) == 43
        and all(1 <= n <= 27 and 0 <= a < 2**n for n, a in rows)
        and sum(2 ** (27 - n) for n, a in rows) == 2**27
        and all((a - b) % 2 ** min(n, k) for (n, a), (k, b) in combinations(rows, 2)),
    )
    check.check('final ratio', RATIO * 963 < 1000)
    forms = set()
    for word, group in ROWS.items():
        for n, a in group:
            marked = [MARKS[key] for key in word]
            valid = len(marked) <= 4 and all(0 <= t < n for t, _, _ in marked)
            positions = []
            used = []
            d, b, odd = 1, 0, 0
            for t in range(n):
                value, remainder = divmod(d * a + b, 2**t)
                valid &= remainder == 0
                if any(date == t for date, _, _ in marked):
                    valid &= value % 6 == 5 and d % 3 == 0
                    positions.append((t, d, b))
                    used.append((t, d, b))
                    b -= 2 ** (t + 1)
                if value % 2:
                    positions.append((t, d, b))
                    odd += 1
                    d, b = 3 * d, 3 * b + 2**t
            valid &= used == marked
            valid &= len(positions) == len(set(positions)) == odd + len(marked)
            valid &= odd <= 17 and 1000 * d < 963 * 2**n
            valid &= 0 < 1000 * (d * LOWER + b) < 963 * LOWER * 2**n
            check.check(f'path on {a} modulo 2^{n}', valid)
            forms.update(positions)

    intervals = {}
    bounded = True
    for t, d, b in forms:
        slope = Fraction(d, 2**t)
        offset = Fraction(b, LOWER * 2**t)
        low = slope + min(0, offset)
        high = slope * RATIO + max(0, offset)
        intervals[t, d, b] = low, high
        bounded &= (t, d, b) == (0, 1, 0) or low > RATIO
        bounded &= slope + max(0, offset) <= Fraction(2187, 512)
    check.check('range of 64 odd departure formulas', len(forms) == 64 and bounded)
    for label, (t, d, b) in MARKS.items():
        check.check(
            f'subtraction bounds for {label}',
            (t, d, b) in forms
            and 3 * 2**t <= 2 * d
            and 128 * d <= 243 * 2**t
            and (3 * LOWER + 1) * 2**t <= 2 * (d * LOWER + b)
            and 128 * (d * LOWER + b) <= (243 * LOWER - 5) * 2**t,
        )
    failures = []
    same = 0
    for p, q in combinations(sorted(forms), 2):
        low, high = intervals[p]
        left, right = intervals[q]
        t, d, b = p
        u, e, c = q
        if (t, d) == (u, e):
            same += 1
            if (b - c) % d == 0:
                failures.append((p, q))
        elif not (high < left or right < low):
            failures.append((p, q))
    check.check(
        'separation of all departure formulas',
        same == 46 and not failures,
        str(failures),
    )


def check_strict_cutoff(check: Checker) -> None:
    """Keep every permitted branch as an affine function of a nonnegative integer."""
    a, step = 12101446198998951, 3 * 2**54
    states = {(a, step)}
    branches = []
    equal = []
    for t in range(54):
        following = set()
        valid = True
        for u, d in sorted(states):
            valid &= d % 6 == 0
            if u % 2 == 0:
                following.add((u // 2, d // 2))
                continue
            following.add(((3 * u + 1) // 2, 3 * d // 2))
            if u % 6 != 5:
                continue
            if 128 * u < 243 * a - 5:
                valid &= 128 * d <= 243 * step and u - 2 > a and d >= step
                branches.append(t)
                following.add(((3 * u - 5) // 2, 3 * d // 2))
            else:
                valid &= 128 * d >= 243 * step
                if 128 * u == 243 * a - 5:
                    valid &= 128 * d == 243 * step
                    equal.append(t)
        valid &= all(u > a and d >= step for u, d in following)
        check.check(f'strict cutoff at date {t}', valid)
        states = following
    check.check('strict choices and equality', branches == [1, 4] and equal == [7])
    check.check(
        'one common value above twice the start, with odd slope',
        states == {(33609451403534258, 3 * 50031545098999707)}
        and all(u > 2 * a and d >= 2 * step and d % 2 == 1 for u, d in states),
    )


def main() -> int:
    """Run both certificates without a search for witnesses."""
    evidence_parser(__doc__ or 'Check L15302.').parse_args()
    check = Checker()
    check_paths(check)
    check_strict_cutoff(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
