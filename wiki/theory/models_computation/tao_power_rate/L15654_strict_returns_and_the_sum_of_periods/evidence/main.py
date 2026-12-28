"""Check strict reduction, relative size and marked walk iteration for L15654.

Run from the root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15654_strict_returns_and_the_sum_of_periods/evidence/main.py
Both modes use exact integers and rationals, taking a few seconds or less.
No extra cycle, infinite sum or asymptotic estimate is tested.
"""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from math import comb

from tools import Checker, evidence_parser


def orbit(x, steps):
    excess = peak = 0
    strict = True
    mark = Fraction(1)
    for i in range(steps):
        if x % 2:
            mark *= Fraction(3 * x, 3 * x + 1)
            x = (3 * x + 1) // 2
            excess += 1
        else:
            x //= 2
            excess -= 1
        peak = max(peak, excess)
        if i < steps - 1 and excess >= 0:
            strict = False
    return excess, peak, x, mark, strict and excess == 0


def strict_rows(depth, check):
    starts = returns = 0
    for p in range(4, depth + 1, 2):
        for x in range(1, 2**p + 1):
            strict = orbit(x, p)[-1]
            if x % 2 == 0:
                d, high, w, mark, _ = orbit(x // 2, p - 2)
                weak = d == high == 0 and w % 2 == 1
            else:
                weak = False
            check.check(f'strict at {x}, {p}', strict == weak)
            if strict:
                location = Fraction(x * 3 ** (p // 2), 2**p)
                check.check(
                    f'location at {x}, {p}',
                    location == Fraction(3 * w, 2) * mark
                    and w % 6 == 5
                    and location > 1,
                )
                returns += 1
            starts += 1
    return starts, returns


def first_visits(target, limit, check):
    visits = []
    for y in range(1, limit + 1):
        x = y
        excess = peak = 0
        mark = Fraction(1)
        for t in range(500):
            if x == target:
                visits.append((y, excess, peak, mark, t, target))
                break
            if x == 1:
                break
            if x % 2:
                mark *= Fraction(3 * x, 3 * x + 1)
                x = (3 * x + 1) // 2
                excess += 1
            else:
                x //= 2
                excess -= 1
            peak = max(peak, excess)
        check.check(f'visit decided at {y}, {target}', x in (1, target))
    return visits


def iteration(m, h, visits, check):
    """Expand the signed errors by the reflected Green kernel at a finite cutoff."""

    rows = defaultdict(list)
    for y, excess, peak, mark, _, _ in visits:
        k = h + excess
        if k >= peak:
            rows[k].append((y, mark))

    @cache
    def mass(i, k):
        if k not in rows:
            return Fraction(0)
        size = Fraction(2**m * 3 ** ((i - k) // 2), 2**i)
        limit = int(size)
        return sum(mark for y, mark in rows[k] if y <= limit) / size

    total = Fraction(0)
    terms = 0
    for i in range(6 * m + 1):
        for j in range(i // 2 + 1):
            k = i - 2 * j
            paths = comb(i, j) - (comb(i, j - 1) if j else 0)
            residual = mass(i, k) - (mass(i + 1, k + 1) + mass(i + 1, k - 1)) / 2
            total += residual * Fraction(paths, 2**i)
            terms += residual != 0
    direct = (
        sum(
            Fraction(y * 3 ** ((t + d) // 2), 2**t * w)
            for y, d, high, _, t, w in visits
            if y <= 2**m and high == 0 and d == -h
        )
        / 2**m
    )
    check.check(f'marked iteration at {m}, {h}', total == direct)
    return terms


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    depth, maximum = (8, 7) if args.quick else (14, 10)
    starts, returns = strict_rows(depth, check)
    identities = terms = 0
    for target in (5, 11, 17, 23):
        visits = first_visits(target, 2**maximum, check)
        for m in range(5, maximum + 1):
            for h in range(6):
                terms += iteration(m, h, visits, check)
                identities += 1
    print(
        'Starts, returns, marked identities, nonzero errors',
        starts,
        returns,
        identities,
        terms,
    )
    check.check('coverage', returns > 0 and terms > 0)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
