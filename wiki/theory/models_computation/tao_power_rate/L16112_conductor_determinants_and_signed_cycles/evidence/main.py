"""Compare conductor traces, periodic points, and cycle-product coefficients.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16112_conductor_determinants_and_signed_cycles/evidence/main.py
Full mode uses lengths 1 through 12 and conductors through 25 for the
block test. Quick mode uses lengths through 6 and conductors through 13.
Use exact integers and the shared checker. Allow a few seconds.
No finite trace test proves continuation or excludes larger cycles.
"""

from __future__ import annotations

from collections import Counter
from functools import cache
from math import gcd, isqrt

from tools import Checker, evidence_parser


@cache
def divisors(n: int) -> list[int]:
    """Return the positive divisors in increasing order."""
    low = [i for i in range(1, isqrt(n) + 1) if n % i == 0]
    return low + [n // i for i in reversed(low) if i * i != n]


@cache
def mobius(n: int) -> int:
    """Invert the constant function on the divisor lattice."""
    if n == 1:
        return 1
    return -sum(mobius(d) for d in divisors(n) if d != n)


def ramanujan(e: int, s: int) -> int:
    """Evaluate the primitive sum by inclusion and exclusion."""
    return sum(d * mobius(e // d) for d in divisors(gcd(e, s)))


def check_block(e: int, length: int, check: Checker) -> None:
    """Compare the entire phase multiset before evaluating any roots of unity."""
    units = [a for a in range(e) if gcd(a, e) == 1]
    half = pow(2, -1, e)
    traces = [Counter() for _ in range(length + 1)]
    for a in units:
        column = Counter({(a, 0, 0): 1})
        for n in range(1, length + 1):
            new = Counter()
            for (row, k, phase), count in column.items():
                h = row * half % e
                new[h, k, phase] += count
                new[3 * h % e, k + 1, (phase + h) % e] += count
            column = new
            for (row, k, phase), count in column.items():
                if row == a:
                    traces[n][k, phase] += count

    for n in range(1, length + 1):
        expected = Counter()
        for w in range(1 << n):
            k = w.bit_count()
            if (2**n - 3**k) % e == 0:
                ones = [j for j in range(n) if (w >> j) & 1]
                s = sum(3**i * 2**j for i, j in enumerate(reversed(ones)))
                expected.update((k, a * s % e) for a in units)
        check.check(f'block e={e}, n={n}', traces[n] == expected)


def fixed_points(
    length: int, check: Checker
) -> tuple[Counter[tuple[int, int]], set[tuple[int, int, int]]]:
    """Test every nonzero word and collect cycles by their minimal site."""
    traces = Counter()
    cycles = set()
    for n in range(1, length + 1):
        for w in range(1, 1 << n):
            k = w.bit_count()
            d = 2**n - 3**k
            s = 0
            for i in range(n):
                if (w >> i) & 1:
                    s = 3 * s + (1 << i)
            total = sum(ramanujan(e, s) for e in divisors(abs(d)))
            traces[n, k] += total
            check.check(f'divisor sum {n}, {w}', total == (abs(d) if s % d == 0 else 0))
            if s % d != 0:
                continue

            x = s // d
            path = []
            for _ in range(n):
                path.append(x)
                x = (3 * x + 1 if x % 2 else x) // 2
            actual = sum((y % 2) << i for i, y in enumerate(path))
            check.check(f'fixed point {n}, {w}', actual == w and x == path[0])
            period = len(set(path))
            odds = sum(y % 2 for y in path[:period])
            cycles.add((min(path), period, odds))
    return traces, cycles


def check_product(
    traces: Counter[tuple[int, int]],
    cycles: set[tuple[int, int, int]],
    length: int,
    check: Checker,
) -> None:
    """Multiply the signed factors and compare the logarithmic derivative."""
    expected = {(1, 2, 1), (-1, 1, 1), (-10, 3, 2), (-136, 11, 7)}
    check.check(
        'signed cycle inventory', cycles == {c for c in expected if c[1] <= length}
    )
    coeff = Counter({(0, 0): 1})
    for site, period, odds in sorted(cycles):
        a, b = 3**odds, 2**period
        if site < 0:
            a, b = b, a
        new = coeff.copy()
        for (n, k), value in coeff.items():
            for j in range(1, (length - n) // period + 1):
                new[n + period * j, k + odds * j] += value * (b - a) * b ** (j - 1)
        coeff = new
    for n in range(1, length + 1):
        for k in range(n + 1):
            rhs = sum(
                value * coeff[n - j, k - h]
                for (j, h), value in traces.items()
                if j <= n and h <= k
            )
            check.check(f'product z^{n} u^{k}', n * coeff[n, k] == rhs)


def main() -> int:
    """Run the local and global trace checks."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    length, bound = (6, 13) if args.quick else (12, 25)
    blocks = [e for e in range(1, bound + 1) if gcd(e, 6) == 1]
    for e in blocks:
        check_block(e, length, check)
    traces, cycles = fixed_points(length, check)
    check_product(traces, cycles, length, check)
    print(f'Lengths through {length}, blocks {blocks}, cycles {sorted(cycles)}')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
