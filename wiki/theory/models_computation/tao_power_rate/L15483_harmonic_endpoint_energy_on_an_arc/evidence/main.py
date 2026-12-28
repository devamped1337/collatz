"""Finite tests of the periodic fit and surplus in L15483.

From the claim folder, run uv run --no-sync python evidence/main.py.
Use exact integers and fractions, the standard library and the project harness.
Full mode takes a few seconds or less. Add --quick for reduced ranges.
Model paths test the counting argument. No escape or extra cycle is assumed
or produced, and the arc bounds and limiting assertions are not tested.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from functools import cache

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Take one positive shortcut step."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def advance(y: int, n: int) -> int:
    """Iterate the shortcut."""
    for _ in range(n):
        y = step(y)
    return y


def periodic(k: int) -> set[int]:
    """Solve the return equation on each parity word, including repeated words."""
    sites = set()
    for word in range(1 << k):
        multiplier = 1
        offset = 0
        for i in range(k):
            if word >> i & 1:
                multiplier *= 3
                offset = 3 * offset + (1 << i)
        denominator = (1 << k) - multiplier
        if denominator <= 0 or not offset or offset % denominator:
            continue
        y = offset // denominator
        if advance(y, k) == y:
            sites.add(y)
    return sites


def blocks(chk: Checker, last: int) -> None:
    """Enumerate transient lengths and periods around the two block boundaries."""
    tested = 0
    for n in range(1, last + 1):
        for entry in range(2 * n + 1):
            for period in range(1, 2 * n + 1):
                path = [
                    j if j < entry else entry + (j - entry) % period
                    for j in range(2 * n)
                ]
                earlier = Counter(path[:n])
                later = Counter(path[n:])
                surplus = earlier - later
                fitted = [y for y in path[:n] if period > n or y < entry]
                if max(surplus.values(), default=0) > 1 or len(fitted) != len(
                    set(fitted)
                ):
                    chk.check(f'Entry {entry}, period {period}, block {n}', False)
                tested += 1

        path = [advance(1 << (n + 1), j) for j in range(2 * n)]
        earlier = Counter(path[:n])
        later = Counter(path[n:])
        excess = later - earlier
        chk.check(
            f'Late entry produces a large surplus in the opposite sign at {n}',
            set(excess) <= {1, 2} and 2 * sum(a * a for a in excess.values()) >= n * n,
        )
    chk.check(
        'Every entry length and period',
        tested == sum((2 * n + 1) * (2 * n) for n in range(1, last + 1)),
    )


@cache
def inverse(n: int, y: int) -> Fraction:
    """Evaluate a reciprocal arrival cell over the complete preimage tree."""
    if n == 0:
        return Fraction(1, y)
    total = inverse(n - 1, 2 * y)
    if y % 3 == 2:
        total += inverse(n - 1, (2 * y - 1) // 3)
    return total


def test_rows(chk: Checker, n: int) -> None:
    """Compute the two signs from direct inputs and separately from inverse cells."""
    for label, bound, dates in (
        ('two dates', 3**n, ((n, 2), (2 * n, -1))),
        ('three dates', 3 ** (2 * n), ((2 * n, -1), (3 * n, 2), (4 * n, -1))),
    ):
        direct = [Fraction()] * (bound + 1)
        for date, sign in dates:
            for x in range(1, (bound << date) + 1):
                y = advance(x, date)
                if y <= bound:
                    direct[y] += Fraction(sign, x)
        reverse = [
            sum(sign * inverse(date, y) for date, sign in dates)
            for y in range(1, bound + 1)
        ]
        chk.check(
            f'Common output cutoff at {label}, N={n}',
            direct[1:] == reverse,
        )
        if label == 'two dates':
            if n == 1:
                chk.check(
                    'First two-date row exercises both signs',
                    reverse == [Fraction(-1, 4), Fraction(15, 8), Fraction(1, 4)],
                )
            ordered = sorted((max(v, 0) for v in reverse), reverse=True)
            rank = 0
            total = Fraction()
            while (rank + 1) ** 2 <= n**3:
                total += ordered[rank]
                rank += 1
            threshold = ordered[rank - 1]
            excess = sum(max(v - threshold, 0) for v in direct)
            chk.check(
                f'Truncated rank sum at N={n}',
                total == rank * threshold + excess,
            )


def main() -> int:
    """Compare affine words with direct returns and check both finite formulas."""
    args = evidence_parser(__doc__).parse_args()
    chk = Checker()
    for k in range(1, 6 if args.quick else 9):
        direct = {y for y in range(1, 3**k + 1) if advance(y, k) == y}
        chk.check(f'All returning sites at date {k}', periodic(k) == direct)
    blocks(chk, 6 if args.quick else 16)
    for n in range(1, 2 if args.quick else 3):
        test_rows(chk, n)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
