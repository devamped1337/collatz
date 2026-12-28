"""Compare the ceiling counts with enumeration of every possible target.

From the repository root use uv run --no-sync python and this file.
The full run checks depths one to five in a few seconds, --quick one to three.
Only integers and rational fractions, the standard library and tools are used.
No check tests a limiting assertion, escape or the existence of an extra cycle.
"""

from bisect import bisect_left
from fractions import Fraction
from functools import cache

from tools import Checker, evidence_parser


def units(stop):
    return (y for y in range(1, stop, 2) if y % 3)


def step(x):
    q = 3 * x + 1
    return q // (q & -q)


def scale(n):
    # The allowed gaps sum to at most 4 + 5 + ... + (n+3).
    return 1 << (n * (n + 7) // 2)


@cache
def offset(n, residue):
    """Return the numerator with denominator scale(n)."""
    if not n:
        return 0
    return max(
        (scale(n - 1) + 3 * offset(n - 1, (q // 3) % 3**n)) << (n + 3 - g)
        for g in range(1, n + 4)
        if (q := residue << g) % 9 in (4, 7)
    )


def row(n, period):
    return [(y, offset(n, y % 3 ** (n + 1))) for y in units(period)]


def ceilings(values, n, period, u):
    a = u.numerator
    b = u.denominator * scale(n)
    # Negate the floor of the negative argument, preserving exact ties.
    return -sum((y * b - a * m) // (period * b) for y, m in values)


def thresholds(n, limit):
    """Find the strict entry parameter at each ordinary unit up to the cap."""
    bound = limit * (3**n - 2**n) // 2**n
    return {y: Fraction(y * scale(n), m) for y, m in row(n, bound + 1)}


def certificate(active, u):
    if any(step(y) not in active for y in active):
        return False
    if any(step(x) not in active for x in units(u) if 3 * x + 1 < u):
        return False
    for y in active:
        for _ in range(len(active)):
            if y == 1:
                break
            y = step(y)
        else:
            return False
    return True


def compare(n, check):
    q = 6 * 3**n
    cap = 36 << n
    before = row(n, 3 * q)
    after = row(n + 1, 3 * q)
    short = row(n, q)
    lower = thresholds(n, 2 * cap)
    upper = thresholds(n + 1, 2 * cap)
    left = sorted(lower.values())
    right = sorted(upper.values())
    other = sorted(r for y, r in lower.items() if y > 1)
    zeros = []
    combined = []
    for u in [*range(5, cap + 1), Fraction(73, 2), 2 * cap]:
        count = ceilings(after, n + 1, 3 * q, u) - ceilings(before, n, 3 * q, u)
        direct = bisect_left(right, u) - bisect_left(left, u)
        if count != direct or count < u // cap:
            check.check(f'depth {n} crossing count at {u}', False, str((count, direct)))
            return
        if not isinstance(u, int):
            continue
        a = Fraction(u**n, u**n - (u - 1) ** n)
        fast = ceilings(short, n, q, a) - 1
        if fast != bisect_left(other, a):
            check.check(f'depth {n} cycle count at {u}', False)
            return
        if not count:
            active = {y for y, r in lower.items() if r < u}
            if not certificate(active, u):
                check.check(f'depth {n} closed set at {u}', False)
                return
            zeros.append(u)
            if not fast:
                combined.append(u)
    expected = [(13, 13), (34, 26), (33, 31), (29, 29), (27, 27)]
    observed = (max(zeros, default=0), max(combined, default=0))
    check.check(f'depth {n} last zeros', observed == expected[n - 1], str(observed))
    check.check(f'depth {n} combined bound', all(u < 1 + 22 * n for u in combined))
    if n <= 3:
        actual = {y for y, r in lower.items() if r < 11}
        check.check(f'depth {n} sites at eleven', actual == ({1} if n < 3 else {1, 13}))


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    for n in range(1, 4 if args.quick else 6):
        compare(n, check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
