"""Test exact credit profiles and depth-dependent flow caps.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16131_flow_and_credit_caps_at_finite_depth/evidence/main.py
Use the repository tools with rational arithmetic. Depths through four
and gaps through six and nine take a few seconds or less. Quick mode
uses depths through three and gaps through six. This checks finite
allocations only, without a numerical estimate of any limiting rate.
"""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import product

from tools import Checker, evidence_parser


def children(y: int, limit: int) -> list[int]:
    """List the odd inverse steps, deleting the root loop."""
    values = [(y << g) - 1 for g in range(1, limit + 1)]
    return [v // 3 for v in values if v % 3 == 0 and v > 3]


def knots(reward: Q, cap: Q, pool: list[Q]) -> list[Q]:
    """Use the inverse of the pooled cost, with its feasibility endpoint."""
    if not pool:
        return [reward, reward + cap]

    def inverse(v: Q) -> Q:
        return min((v + sum(pool[:j])) / (j + 1) for j in range(len(pool)))

    stop = min(pool[-1], inverse(reward + cap))
    start = min(stop, inverse(reward))
    return [start, *(min(stop, max(start, x)) for x in pool[:-1]), stop]


def allocate(reward: Q, cap: Q, offers: list[tuple[int, Q]]) -> list[tuple[int, Q]]:
    """Buy successive portions of the child rates in order of marginal cost."""
    pieces = []
    remaining = reward + cap
    for price, amount in sorted(offers):
        take = min(amount, remaining / (price + 1))
        free = min(take, reward / (price + 1))
        if free:
            pieces.append((0, free))
        if take > free:
            pieces.append((price + 1, take - free))
        remaining -= take * (price + 1)
        reward -= free * (price + 1)
    return pieces


def profiles(
    check: Checker, y: int, depth: int, limit: int, a: Q, cap: Q
) -> tuple[list[Q], list[tuple[int, Q]]]:
    """Compare every slope interval computed by the two methods."""
    sites = children(y, limit)
    reward = 1 - a + a * sum(Q(y, x) for x in sites)
    pool = []
    offers = []
    if depth == 1:
        offers.append((0, reward + cap))
    else:
        pool = [Q()] * depth
        for x in sites:
            if x % 3:
                curve, pieces = profiles(check, x, depth - 1, limit, a, cap)
                for j, knot in enumerate(curve):
                    pool[j] += Q(y, x) * knot
                offers.extend((s, Q(y, x) * width) for s, width in pieces)

    curve = knots(reward, cap, pool)
    pieces = allocate(reward, cap, offers)
    direct = [sum(w for p, w in pieces if p <= j) for j in range(depth + 1)]
    check.check(f'credit profile at {y}, depth {depth}', curve == direct)
    return curve, pieces


def clipped(
    check: Checker, y: int, n: int, i: int, limit: int, a: Q
) -> tuple[Q, Q, Q, Q]:
    """Check a rate cut and a prefix attaining the required credit."""
    if i == n:
        return (2 + a) / 3, Q(), Q(), (2 + a) / (3 * y)
    supply = expense = balance = cut = Q()
    reward = (1 - a) * bool(y % 3)
    for x in children(y, limit):
        h, g, total, cost = clipped(check, x, n, i + 1, limit, a)
        supply += h / x
        expense += g / x
        balance += total
        cut += cost
        reward += a * Q(y, x)
    rate = min(supply * y, Q(i + 1, 2)) if i else supply * y
    credit = max(Q(), rate + expense * y - reward)
    slack = reward + credit - rate - expense * y
    if i and rate == Q(i + 1, 2):
        cut = Q(i + 1, 2 * y)
    balance = balance + (rate - reward) / y if credit else Q()
    check.check(f'supporting cut at {y}', rate == y * cut and rate <= y * supply)
    check.check(f'budget and flow at {y}', balance * y == credit and slack >= 0)
    return rate, credit, balance, cut


def main() -> int:
    """Run both finite tests for each gap limit and reward."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    levels = range(1, 4 if args.quick else 5)
    limits = (6,) if args.quick else (6, 9)
    cases = 0
    for n, limit, a in product(levels, limits, (Q(), Q(1, 2), Q(1))):
        clipped(check, 1, n, 0, limit, a)
        for cap in (Q(), Q(1, 3), Q(3)):
            profiles(check, 1, n, limit, a, cap)
            cases += 1
    print('Root credit profiles', cases)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
