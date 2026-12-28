"""Check the exact ratio, state grid and rank certificates for L15764.

Run uv run --no-sync python wiki/theory/g0_cycles/L15764_parity_automata_and_cycle_rank/evidence/main.py
from the repository root with Python and the shared tools. Allow ten seconds.
Both modes use integer and rational arithmetic through 41 states and rank 456.
The reduction and the descent floor are inputs.
"""

from __future__ import annotations

from fractions import Fraction
from math import gcd, isqrt

from tools import Checker, evidence_parser

LOW = 63092975357128333040
HIGH = 63092975357145743710
DEN = 10**20
RANK = 456


def log_bounds(q: int) -> tuple[Fraction, Fraction]:
    """Bound log((q+1)/(q-1)) by its first fifty terms and the tail."""
    lower = sum((Fraction(2, j * q**j) for j in range(1, 101, 2)), Fraction())
    return lower, lower + Fraction(3, q**101)


def numerators(m: int) -> range:
    """All integers in the open interval for this denominator."""
    return range(m * LOW // DEN + 1, (m * HIGH - 1) // DEN + 1)


def rank_products(budget: int) -> dict[int, int]:
    """Adjoin one whole prime power at a time, charging the mixed orders too."""
    costs = {1: 0}
    for p in range(2, budget + 2):
        if any(p % k == 0 for k in range(2, isqrt(p) + 1)):
            continue
        additions = {}
        power = p
        while (cost := power - 1 + (p - 1 if p > 2 else 0)) <= budget:
            for n, used in costs.items():
                if used + cost <= budget:
                    additions[power * n] = used + cost
            power *= p
        costs.update(additions)
    return costs


def weighted_choices() -> list[tuple[int, int, int]]:
    """List each eligible prime power with its cost for t=14."""
    choices = []
    for p in range(2, RANK + 1):
        if any(p % k == 0 for k in range(2, isqrt(p) + 1)):
            continue
        power = p
        while power <= RANK:
            r = power - power // p
            extra = max(0, min(10 * r - 50, isqrt(28**2 * r) - r)) if p > 10 else 0
            choices.append((power - 1 + extra, p, power))
            power *= p
    return sorted(choices)


def rank_bound(factors: list[tuple[int, int]], cutoff: int, t: int) -> int:
    """Build weights in hundredths, then check their defining inequalities."""
    rows = sorted((power - power // p, p) for p, power in factors if p > cutoff)
    weights = [max(0, isqrt((200 * t) ** 2 * r) - 100 * r) for r, _ in rows]
    for i, (r, p) in enumerate(rows):
        for _, q in rows:
            if p != q:
                weights[i] = min(weights[i], 100 * r * (q - 1))
    for i, (r, p) in enumerate(rows):
        for j, (s, q) in enumerate(rows):
            if p != q:
                weights[i] = min(weights[i], 100 * r * s - weights[j])

    for i, (r, p) in enumerate(rows):
        c = weights[i]
        if c < 0 or (c > 0 and (c + 100 * r) ** 2 > (200 * t) ** 2 * r):
            raise ValueError(f'invalid single weight for {p}')
        for j, (s, q) in enumerate(rows):
            if p != q and (c > 100 * r * (q - 1) or c + weights[j] > 100 * r * s):
                raise ValueError(f'invalid weight pair for {p}, {q}')
    pure = 1 + sum(power - 1 for _, power in factors)
    return pure + (sum(weights) + 99) // 100 - t**2


def check_weighted_search(checker: Checker) -> None:
    """Enumerate within the first budget and price each reduced fraction twice."""
    choices = weighted_choices()
    factors: list[tuple[int, int]] = []
    survivors: list[tuple[int, int, int, int, int]] = []
    seen = 0

    def visit(n: int, start: int, left: int) -> None:
        nonlocal seen
        seen += 1
        for k in numerators(n):
            if gcd(n, k) == 1:
                first = rank_bound(factors, 4, 12)
                second = rank_bound(factors, 10, 15)
                survivors.append((max(first, second), n, k, first, second))
        for i in range(start, len(choices)):
            cost, p, power = choices[i]
            if cost > left:
                break
            if n % p:
                factors.append((p, power))
                visit(n * power, i + 1, left - cost)
                factors.pop()

    visit(1, 0, RANK - 1 + 14**2)
    checker.check('weighted rank grid', seen == 1037944)
    checker.check(
        'reduced fractions', len(survivors) == len({x[1] for x in survivors}) == 43
    )
    checker.check('first weights', sum(x[3] >= RANK for x in survivors) == 39)
    checker.check('combined lower bound', all(x[0] >= RANK for x in survivors))
    checker.check(
        'three least combined bounds',
        sorted(survivors)[:3]
        == [
            (456, 580559265, 366292114, 390, 456),
            (456, 10390199400, 6555485947, 456, 407),
            (460, 29892058560, 18859789141, 421, 460),
        ],
    )


def main() -> int:
    """Check the interval, grid sizes and all surviving denominators."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    l2, u2 = log_bounds(3)
    l3, u3 = log_bounds(2)
    checker.check('lower endpoint', DEN * l2 > LOW * (u3 + Fraction(1, 3 << 40)))
    checker.check('upper endpoint', DEN * u2 < HIGH * l3)
    checker.check('signed mean', 2 * LOW > DEN)
    states = [(a, d) for a in range(41) for d in range(1, 42 - a, 2)]
    checker.check('state grid', len(states) == 441)
    checker.check(
        'state frontier',
        [(a, d, k) for a, d in states for k in numerators(d << a)]
        == [(36, 5, 216785812613)],
    )
    checker.check(
        'small denominators', not any(numerators(n) for n in range(1, RANK + 1))
    )
    costs = rank_products(259)
    checker.check('rank grid', len(costs) == 155279)
    checker.check('largest denominator', max(costs) == 160626866400)
    survivors = [
        (n, k, cost)
        for n, cost in costs.items()
        for k in numerators(n)
        if gcd(n, k) == 1
    ]
    checker.check('rank frontier', survivors == [(10390199400, 6555485947, 259)])
    check_weighted_search(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
