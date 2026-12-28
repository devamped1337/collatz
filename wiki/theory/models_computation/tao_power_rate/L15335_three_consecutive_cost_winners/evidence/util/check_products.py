"""Exact checks of the reciprocal and product bounds for middle values.

Called by evidence/main.py with its tests(q, d) and Checker. Only rational
arithmetic is used. Circle examples test interval operations abstractly.
No extra cycle or escaping component is known to the checks.
"""

from collections import defaultdict
from fractions import Fraction as F
from math import prod

RATE = F(49, 50)


def insert(edges, q, d):
    """Keep the forward path and return the multiplicative width bound."""
    x, h, cap = q, 0, 1 + F(27, q)
    for i in range(1, d + 1):
        v = 3 * x + 1
        gap = (v & -v).bit_length() - 1
        edges[x] = v >> gap
        x = edges[x]
        h += gap
        cap = min(cap, F(x << h, 3**i * q) + 28 * RATE**i / q)
    return cap


def reward(path):
    return prod((1 + F(1, 3 * x) for x in path), start=F(1))


def route(edges, q):
    """Find the sink or least cycle site, the period ratio, and left endpoint."""
    seen, path, x = {}, [], q
    while x in edges and x not in seen:
        seen[x] = len(path)
        path.append(x)
        x = edges[x]
    if x not in seen:
        return x, None, 1 / reward(path)
    lap = path[seen[x] :]
    y = min(lap)
    return y, reward(lap), 1 / reward(path[: seen[y]])


def union_factor(intervals, period=None, escape_only=False):
    """Exponentiate the length of a union in log coordinates."""
    if period is not None and escape_only:
        return F(1)
    pieces = []
    for left, right in intervals:
        if period is not None:
            if period <= 1:
                raise ValueError(period)
            if right >= period * left:
                return period
            while left < 1:
                left, right = left * period, right * period
            while left >= period:
                left, right = left / period, right / period
            if right > period:
                pieces.append((F(1), right / period))
                right = period
        pieces.append((left, right))
    result, end = F(1), F(0)
    for left, right in sorted(pieces):
        if right > end:
            result *= right / max(end, left)
            end = right
    return result


def product(edges, caps, escape_only):
    groups = defaultdict(list)
    for q, cap in caps.items():
        y, period, left = route(edges, q)
        if y != 1:
            groups[y, period].append((left, left * cap))
    return prod(
        (union_factor(rows, p, escape_only) for (_, p), rows in groups.items()),
        start=F(1),
    )


def check_products(check, tests, quick):
    """Check both finite tests through depth eight or eleven."""
    check_meetings(check, tests)
    arcs = [(F(3, 2), F(9, 4)), (F(17, 16), F(5, 4))]
    check.check(
        'intervals on a line and around a circle',
        union_factor(arcs) == F(30, 17)
        and union_factor(arcs, F(2)) == F(5, 3)
        and union_factor(arcs, F(2), True) == 1
        and union_factor([(F(1, 3), F(4, 5))], F(2)) == 2,
    )
    check.check(
        'cycle at one and its incoming route',
        route({5: 1, 1: 1}, 5) == (1, F(4, 3), F(15, 16)),
    )
    end = 8 if quick else 11
    counts = (0, 0, 0, 0, 2, 3, 6, 11, 25, 41)
    graphs = ({}, {})
    old = [None, None]
    for d in range(2, end + 1):
        rows = {q: tests(q, d) for q in range(13, 1 << d, 12)}
        for family, edges in enumerate(graphs):
            label = 'CE'[family] + str(d)
            caps = {
                q: insert(edges, q, d) for q, flags in rows.items() if flags[family]
            }
            mass = sum(F(1, q) for q in caps) + 2 * RATE**d / (1 - RATE)
            raw = product(edges, caps, bool(family))
            bound = raw / (1 - RATE**d) ** 2700
            ok = len(caps) == counts[d - 2]
            if old[family] is not None:
                prev_caps, prev_mass, prev_bound, prev_raw = old[family]
                overlap = prev_caps.keys() & caps.keys()
                remaining = {q: caps[q] for q in overlap}
                newly_added = caps.keys() - overlap
                ok &= all(caps[q] <= prev_caps[q] for q in overlap)
                ok &= all(q >= 1 << (d - 1) for q in newly_added)
                ok &= sum(F(1, q) for q in newly_added) <= 2 * RATE ** (d - 1)
                ok &= product(edges, remaining, bool(family)) <= prev_raw
                ok &= mass < prev_mass and bound < prev_bound
            if d == 6:
                ok &= set(caps) == {37, 49} and raw == 1
            if d == 7:
                # The paths from 109 and 121 join at 121, and 49 reaches one.
                expected = F(247808, 238383) * (F(269312, 264627) + 28 * RATE**7 / 121)
                ok &= set(caps) == {49, 109, 121} and raw == expected
            if d == 8:
                temporary = {}
                for q in caps:
                    insert(temporary, q, d)
                ok &= 229 in caps and route(temporary, 229)[0] == 13
                ok &= route(edges, 229)[0] == 1
            if d == 11:
                # The strict minimum in the width formula occurs at i=9.
                ok &= caps.get(313) == F(95 << 16, 3**9 * 313) + 28 * RATE**9 / 313
            check.check(f'{label} dyadic sum, widths, and product', ok)
            old[family] = caps, mass, bound, raw


def stored_path(edges, start, count):
    walk = [start]
    for _ in range(count):
        walk.append(edges[walk[-1]])
    return walk[-1], reward(walk[:-1])


def check_meetings(check, tests):
    """Construct each meeting using only the stated passing paths."""
    samples = [
        (11, 313, 265, 193, 10, 91, F(24704, 25353)),
        (13, 7165, 3229, 5101, 8, 2045, F(5223424, 5223285)),
    ]
    for d, q, via, x, b, common, target in samples:
        edges = {}
        for start in (q, via, x):
            if tests(start, d) != (True, True):
                raise ArithmeticError(('not passing', d, start))
            insert(edges, start, d)
        destination, p = stored_path(edges, q, 14)
        other, t = stored_path(edges, x, b)
        ratio = p / t
        check.check(
            f'Stored meeting excludes {q} at stage {d}',
            destination == other == common
            and ratio == target
            and ratio < 1 + F(1, 3 * q)
            and (ratio < 1 if d == 11 else ratio > 1)
            and tests(q, 14) == (True, True)
            and tests(q, 15) == (False, False),
        )
