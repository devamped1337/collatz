"""Check the period, complete counts, moments, and coverage examples.

Run uv run --no-sync python wiki/theory/g0_cycles/L15951_counts_at_fixed_prime_support/evidence/main.py
from the repository root with Python and the shared tools.
Use --quick for a shorter range with all examples retained.
Full mode takes a few seconds. Both modes use exact arithmetic.
"""

from __future__ import annotations

from collections import Counter
from functools import cache
from itertools import combinations
from math import gcd, prod

from tools import Checker, evidence_parser


@cache
def orbit(m: int) -> tuple[int, ...]:
    """List one complete period, including the singleton modulo one."""
    values = [1 % m]
    while (x := 2 * values[-1] % m) != values[0]:
        values.append(x)
    return tuple(values)


@cache
def divisors(m: int) -> tuple[int, ...]:
    return tuple(d for d in range(1, m + 1) if m % d == 0)


def valuation(x: int, p: int) -> int:
    power = 0
    while x % p == 0:
        power += 1
        x //= p
    return power


@cache
def primes(m: int) -> tuple[int, ...]:
    return tuple(d for d in divisors(m) if len(divisors(d)) == 2)


def period(m: int) -> int:
    n = len(orbit(prod(primes(m))))
    result = 1
    for p in primes(m):
        w = valuation(2 ** len(orbit(p)) - 1, p)
        result *= p ** min(valuation(m, p), w + valuation(n, p))
    return result


@cache
def mu(m: int) -> int:
    return (-1) ** len(primes(m)) if prod(primes(m)) == m else 0


@cache
def moment_factor(m: int) -> int:
    """Evaluate G with integral order ratios."""
    n = len(orbit(m))
    return sum(mu(m // d) * d * (n // len(orbit(d))) for d in divisors(m))


def primitive_moment(m: int) -> int:
    """Expand the squares by differences and sum unit characters."""
    ramanujan = {
        g: sum(d * mu(m // d) for d in divisors(g)) for g in divisors(m)
    }
    return sum(ramanujan[gcd(x - y, m)] for x in orbit(m) for y in orbit(m))


def rows(m: int) -> list[list[int]]:
    """Count tuples by adjoining one power at a time."""
    row = [0] * m
    row[1] = 1
    result = []
    for _ in range(4):
        new = [0] * m
        for x, multiplicity in enumerate(row):
            if multiplicity:
                for y in orbit(m):
                    new[(3 * x + y) % m] += multiplicity
        result.append(new)
        row = new
    return result


def verify(m: int) -> None:
    """Check all targets for r from two to five."""
    n = len(orbit(m))
    d = period(m)
    h = m // d
    g = moment_factor(m)
    if n != h * len(orbit(d)) or len(orbit(d)) != len(orbit(prod(primes(m)))):
        raise ArithmeticError(f'order at {m}')
    if primitive_moment(m) != n * g or (g > 0) != (d == m):
        raise ArithmeticError(f'primitive moment at {m}')
    if any(moment_factor(t) for t in divisors(m) if d % t):
        raise ArithmeticError(f'excess denominator at {m}')
    actual = rows(m)
    base = actual if m == d else rows(d)
    for r, row in enumerate(actual, 2):
        if row != [h ** (r - 2) * c for c in base[r - 2]] * h:
            raise ArithmeticError(f'lift at {m}, {r}')
        for p in primes(d):
            shift = d // p
            if row == row[shift:] + row[:shift]:
                raise ArithmeticError(f'smaller period at {m}, {r}, {p}')
        if r in (3, 5):
            deviation = max(abs(m * v - n ** (r - 1)) for v in row)
            bound = sum(
                n * (n // len(orbit(t))) ** (r - 2)
                * moment_factor(t) ** ((r - 1) // 2)
                for t in divisors(m) if t > 1
            )
            if deviation > bound:
                raise ArithmeticError(f'deviation at {m}, {r}')
            if r == 3 and (deviation == bound) != (-3 % m in orbit(m)):
                raise ArithmeticError(f'equality at {m}')


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    m, d, c = 35, 7, 5
    a = c // (m // d)
    actual = sorted(c * x % m for x in orbit(m))
    reduced = sorted((m // d) * (a * x % d) for x in orbit(d)) * 4
    raw = sorted((m // d) * (c * x % d) for x in orbit(d)) * 4
    checker.check('induced frequency', actual == sorted(reduced) == sorted([5, 10, 20] * 4))
    checker.check('direct reduction differs', actual != sorted(raw))
    limit = 60 if args.quick else 325
    moduli = {m for m in range(5, limit + 1) if gcd(m, 6) == 1} | {127, 275, 1375}
    for m in sorted(moduli):
        verify(m)
    checker.check('orders, moments, periods and deviations', len(moduli) > 20)
    print(f'{len(moduli)} moduli, {4 * len(moduli)} count vectors')
    small, large = rows(55), rows(275)
    checker.check('two letters', small[0][4] == 1 and large[0][59] == 0)
    checker.check('three letters', min(small[1]) > 0 and large[1][3] == 0
                  and large[1].count(0) == 61 and rows(1375)[1].count(0) == 305)
    checker.check('coverage without criterion', min(rows(127)[3]) > 0
                  and moment_factor(127) > len(orbit(127)) ** 2)
    boxed = Counter(
        (27 + 9 * 2**a + 3 * 2**b + 2**c) % 25
        for a, b, c in combinations(range(1, 8), 3)
    )
    checker.check('complete versus boxed', min(rows(25)[2]) > 0
                  and set(range(25)) - boxed.keys() == {2, 13, 17, 24})
    checker.check('boxed zero counts', boxed[0] == 3
                  and sum(boxed[x] for x in range(0, 25, 5)) == 11)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
