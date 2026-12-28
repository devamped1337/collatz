"""Check the lag identity, cuts and separating examples of L15573.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L15573_denominators_at_a_lag_with_few_exceptions/evidence/main.py

Allow a few seconds using Python integers and tools. Full mode
uses every coprime list of total at most 12, quick mode through 9.
The translate argument and the asymptotic estimates are on paper.
"""

from __future__ import annotations

from itertools import combinations, pairwise
from math import gcd

from tools import Checker, evidence_parser


def numerator(a: tuple[int, ...]) -> int:
    """Expand the affine constant through a complete lap, with total included."""
    c = 0
    for pos in a[:-1]:
        c = 3 * c + 2**pos
    return c


def windows(a: tuple[int, ...], h: int) -> list[int]:
    """Sum h successive cyclic gaps by extending the prefix positions."""
    extended = a + tuple(pos + a[-1] for pos in a[1:h])
    return [extended[t + h] - pos for t, pos in enumerate(a[:-1])]


def check_lap(a: tuple[int, ...]) -> int:
    """Check (1) and (2) for all lags and comparators, and (3) at a centered cut."""
    k, total = len(a) - 1, a[-1]
    c = numerator(a)
    d = abs(2**total - 3**k)
    q = d // gcd(d, c)
    w = [2**pos * 3 ** (k - 1 - t) for t, pos in enumerate(a[:-1])]
    for h in range(1, k):
        steps = windows(a, h)
        for b in range(1, total):
            dates = [t for t, step in enumerate(steps) if step != b]
            g = sum(w[t] * (2**b - 2 ** steps[t]) for t in dates)
            factor = 2**b - 3**h
            if not g or (g - factor * c) % d or d // gcd(d, g) != q // gcd(q, factor):
                raise ArithmeticError(f'lag sum at {a}, {h}, {b}')
            distance, start = max(
                (v - u, u) for u, v in pairwise([*dates, dates[0] + k])
            )
            cut = start + (distance + 1) // 2
            clearance = min(min((t - cut) % k, (cut - t - 1) % k) for t in dates)
            if clearance != (distance - 1) // 2 or distance * len(dates) < k:
                raise ArithmeticError(f'clearance at {a}, {h}, {b}')
    return (k - 1) * (total - 1)


def residue_test(k: int, total: int) -> bool:
    """Compare the two lags with residue shifts one and two."""
    m = k // 4 - (k // 4 + 1) % 2
    residues = [-i * total % k for i in range(k + 1)]
    a = tuple((i * total + r) // k + (r % 2 and r <= m) for i, r in enumerate(residues))
    if not all(1 <= v - u <= 3 for u, v in pairwise(a)):
        return False
    for shift in (1, 2):
        h = shift * pow(total, -1, k) % k
        sums = windows(a, h)
        exceptional = {residues[i] for i, s in enumerate(sums) if s != h * total // k}
        expected = set(range(m + 2)) if shift == 1 else {0, m + 2}
        if exceptional != expected:
            return False
    return True


def moving_lag(n: int) -> bool:
    """Check the single exception with large gaps."""
    k = 2 * n * n - 1
    a = tuple(i + n * ((i + 2 * n - 1) // (2 * n)) for i in range(k + 1))
    sums = windows(a, 2 * n)
    return gcd(k, a[-1]) == 1 and sums.count(3 * n) == k - 1 and sums.count(4 * n) == 1


def critical_lag(s: int, rounding: int) -> bool:
    """Test both signs with two exceptional windows and linear displacement."""
    k, h = 2 * s, s + 1
    rise = ((3**k).bit_length() - 1 - 3 * s) // 2 + rounding
    total = 3 * s + 2 * rise
    b = 3 * h // 2 + rise
    a = tuple(3 * i // 2 + rise * ((i > 0) + (i > s)) for i in range(k + 1))
    return (
        0 < rise < s
        and gcd(total, k) == 1
        and (2**total > 3**k) == bool(rounding)
        and a[-1] == total
        and b == h * total // k
        and windows(a, h) == [b + rise * (i in (0, s)) for i in range(k)]
        and all(k * a[i] - i * total == 2 * rise * (s - i) for i in range(2, s, 2))
    )


def noncoprime(n: int, h: int, b: int) -> bool:
    """Test the primitive obstruction, including the exact common factor."""
    m = (b * n + 1) // h
    a = tuple(i * m // n + (2 * n <= i < 4 * n) for i in range(4 * n + 1))
    gaps = [v - u for u, v in pairwise(a)]
    x, y = 2**m, 3**n
    c, d = numerator(a), abs(x**4 - y**4)
    q = d // gcd(d, c)
    return (
        min(gaps) == 1
        and gaps.count(3) == 1
        and gcd(4 * m, 4 * n) == 4
        and (x < y) == (h == 2)
        and sum(v != b for v in windows(a, h)) == 2 * h + 1
        and c == numerator(a[: n + 1]) * (x + y) * (y**2 + 2 * x**2)
        and gcd(c, d) % (x + y) == 0
        and q**4 <= d**3
    )


def main() -> int:
    """Run the exact checks on small laps and both signed families."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    bound = 9 if args.quick else 12
    for total in range(3, bound + 1):
        cases = 0
        for k in range(2, total):
            if gcd(k, total) == 1:
                for positions in combinations(range(1, total), k - 1):
                    cases += check_lap((0, *positions, total))
        checker.check(f'total {total}, {cases} lag comparisons', cases > 0)
    primes = (13, 17, 23) if args.quick else (13, 17, 23, 47, 101, 257)
    for k in primes:
        checker.check(
            f'two exceptional windows, s={k}',
            all(critical_lag(k, rounding) for rounding in (0, 1)),
        )
        top = (3**k).bit_length()
        for total in (top - 1, top):
            checker.check(
                f'residue shifts, k={k}, total={total}', residue_test(k, total)
            )
    limit = 8 if args.quick else 32
    checker.check(
        f'single exception through n={limit}',
        all(moving_lag(n) for n in range(2, limit + 1)),
    )
    for h, b in ((2, 3), (3, 5)):
        checker.check(
            f'primitive noncoprime, h={h}, n through {6 * limit + 1}',
            all(noncoprime(6 * i + 1, h, b) for i in range(1, limit + 1)),
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
