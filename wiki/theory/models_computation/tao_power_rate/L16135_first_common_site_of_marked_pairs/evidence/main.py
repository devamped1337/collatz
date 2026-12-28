"""Check the path subtraction and fair clock operations of L16135.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16135_first_common_site_of_marked_pairs/evidence/main.py
Exact rational arithmetic, a few seconds. Add --quick to restrict
the pairs and trial lengths. This does not test any limit.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from math import comb

from tools import Checker, evidence_parser


def path(x: int) -> list[tuple[int, int]]:
    """Record odd sites and shortcut durations up to one."""
    sites = [(x, 0)]
    elapsed = 0
    while x > 1:
        if elapsed > 1000:
            raise ValueError('Exceeded finite path coverage')
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        elapsed += 1
        if x % 2:
            sites.append((x, elapsed))
    return sites


def meetings(limit: int, check: Checker) -> None:
    """Compare first intersection with subtracting the shared child."""
    paths = {x: path(x) for x in range(1, limit + 1, 2)}
    direct = Counter()
    difference = Counter()
    for x, first in paths.items():
        for y, second in paths.items():
            weight = Fraction(1, x * y)
            second_dates = {v: (t, m) for t, (v, m) in enumerate(second)}
            for s, (v, duration) in enumerate(first):
                if v in second_dates:
                    t, m = second_dates[v]
                    direct[len(first), len(second), v, s, t, duration, m] += weight
                    break
            for i, ((v, duration), (w, m)) in enumerate(
                zip(reversed(first), reversed(second))
            ):
                if v != w:
                    break
                s = len(first) - 1 - i
                t = len(second) - 1 - i
                difference[len(first), len(second), v, s, t, duration, m] += weight
                if i:
                    h = (3 * v + 1) & -(3 * v + 1)
                    gap = h.bit_length() - 1
                    parent = (3 * v + 1) >> gap
                    key = (
                        len(first),
                        len(second),
                        parent,
                        s + 1,
                        t + 1,
                        duration + gap,
                        m + gap,
                    )
                    difference[key] -= weight
    check.check('shared child gives the entire overlap', difference == direct)
    total = sum(Fraction(1, x) for x in paths)
    check.check('full product mass', sum(direct.values()) == total**2)
    print('Ordered pairs and distinct clock cells', len(paths) ** 2, len(direct))


def mass(order: int, date: int) -> Fraction:
    """Return the fair waiting mass at the zero-based date."""
    return Fraction(comb(date, order - 1), 2 ** (date + 1))


def clocks(limit: int, check: Checker) -> None:
    """Check the fair wait and the odd-date and duration sum shifts."""
    for length in range(1, limit + 1):
        atoms = Counter(w.bit_count() for w in range(2**length) if w >> (length - 1))
        for i in range(1, length + 1):
            check.check(
                f'wait {i} {length}',
                Fraction(atoms[i], 2**length) == mass(i, length - 1),
            )
    for total in range(2, limit + 1):
        for a in range(1, total):
            for duration in range(2 * limit + 1):
                joint = sum(
                    mass(a, i) * mass(total - a, duration - i)
                    for i in range(duration + 1)
                )
                check.check(
                    f'combined {a} {total} {duration}',
                    joint == mass(total, duration + 1),
                )


def main() -> int:
    """Run both finite comparisons."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    meetings(63 if args.quick else 127, check)
    clocks(8 if args.quick else 12, check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
