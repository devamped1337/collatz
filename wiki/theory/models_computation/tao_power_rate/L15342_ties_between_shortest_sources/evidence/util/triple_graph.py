"""Exhaust necessary normalized forward states for three shortest paths.

All site coordinates and strip widths are multiplied by a common binary
scale. A nonintegral transition is an error, never a reason to drop a row.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import floor


def strip(f, period=0):
    """Widths at each date. If periodic, the last period continues forever."""
    n = len(f) - 1
    tail = Fraction(0)
    weight = Fraction(0)
    if period:
        a = f[n] - f[n - period]
        numerator = sum(
            3 ** (period - 1 - j) << (f[n - period + j] - f[n - period])
            for j in range(period)
        )
        if 3**period <= 2**a:
            raise ValueError('nonconvergent period')
        tail = Fraction(numerator, 3**period - 2**a)
        weight = Fraction(1)
    result = [(tail, weight)]
    for i in range(n - 1, -1, -1):
        g = f[i + 1] - f[i]
        if g not in (1, 2):
            raise ValueError('invalid cap step')
        tail = (1 + (1 << g) * tail) / 3
        weight = (1 + 2 * weight) / 3
        result.append((tail, weight))
    return result[::-1]


def budgets(width, scale):
    """For each admissible low bit, bound the separation from below."""
    beta, weight = width
    return {
        1 << k: floor(scale * beta - (1 << k) * weight)
        for k in range(scale.bit_length())
    }


def sources(width, units, scale):
    beta, weight = width
    stop = floor(beta - weight)
    for u in (7, 11) if units else (3,):
        for h, k in combinations(range(4, stop + 1, 4), 2):
            if units and (not (u + h) % 3 or not (u + k) % 3):
                continue
            yield ((scale * u, scale * (u + h), scale * (u + k)), ())


def advance(x, g):
    if not x:
        raise ArithmeticError('zero coordinate')
    y = 3 * x + (x & -x)
    if y % (1 << g):
        raise ArithmeticError('binary scale insufficient')
    return y >> g


def extend(state, g, units, scale, width, initial=False):
    """Propagate actual and forbidden sites before reducing the translation."""
    winners, marks = state
    image = sorted({advance(x, g) for x in winners})
    old = {advance(x, g) for x in marks}
    if not old.isdisjoint(image):
        return
    period = 2 * (3 if units else 1) * scale
    jump = (3 * period * (2 if initial else 1)) >> g
    for shift in range(0, 3 * period, jump):
        row = tuple(z + shift for z in image)
        if any(x % (2 * scale) == 0 or x - row[0] > width[x & -x] for x in row):
            continue
        low = max(x - width[x & -x] for x in row)
        live = set()
        for z in old:
            x = z + shift
            if x >= low and x % (2 * scale) and x - row[0] <= width[x & -x]:
                live.add(x)
        if g == 2:
            first = -(-low // scale)
            last = (row[0] + width[scale]) // scale
            for z in range(first + (5 - first) % 6, last + 1, 6):
                if not units or z % 9 != 5:
                    live.add(z * scale)
        if not live.isdisjoint(row):
            continue
        if len(row) == 1:
            raise ArithmeticError('unresolved triple contact')
        offset = row[0] - row[0] % period
        yield tuple(x - offset for x in row), tuple(sorted(x - offset for x in live))


def unit_graph(scale):
    """Phase zero labels only the initial level. Phases 1 to 16 then repeat."""
    f = [25 * i // 16 for i in range(18)]
    widths = strip(f, 16)
    limits = [budgets(w, scale) for w in widths]
    new = {(0, row) for row in sources(widths[0], True, scale)}
    edges = {}
    while new:
        if len(edges) > 50000:
            raise ArithmeticError('unit graph did not close in the stated size')
        phase, row = new.pop()
        target = phase % 16 + 1
        gap = f[phase + 1] - f[phase]
        image = {
            (target, next_row)
            for next_row in extend(
                row, gap, True, scale, limits[phase + 1], initial=phase == 0
            )
        }
        edges[phase, row] = image
        new.update(k for k in image if k not in edges)
    return edges, widths[6][0]


def long_prefixes(edges):
    """Repeatedly remove all vertices of indegree zero."""
    counts = Counter(child for row in edges.values() for child in row)
    sources_left = edges.keys() - counts.keys()
    rounds = 0
    while sources_left:
        following = set()
        for vertex in sources_left:
            for child in edges[vertex]:
                counts[child] -= 1
                if not counts[child]:
                    following.add(child)
        rounds += 1
        sources_left = following
    live = {key for key, n in counts.items() if n}
    return rounds, len(live), {row for i, row in live if i == 6}


def finish(rows, f, widths, scale, units):
    total = peak = 0
    for i in range(1, len(f)):
        total += len(rows)
        peak = max(peak, len(rows))
        if total > 155000:
            raise ArithmeticError('too many prefixes')
        limits = budgets(widths[i], scale)
        rows = {
            child
            for row in rows
            for child in extend(
                row, f[i] - f[i - 1], units, scale, limits, not units and i == 1
            )
        }
        if not rows:
            return i, total, peak
    raise ArithmeticError('unresolved rows at cutoff')


def check_exclusions(check):
    scale = 1 << 34
    edges, beta = unit_graph(scale)
    check.check(
        'unit graph closure without contact', len(edges) == 43092, str(len(edges))
    )
    rounds, size, rows = long_prefixes(edges)
    check.check(
        'indegree pruning and phase six',
        (rounds, size, len(rows)) == (76, 12819, 956),
        str((rounds, size, len(rows))),
    )
    f = [(25 * i + int(i >= 7)) // 16 for i in range(6, 202)]
    widths = strip(f)
    b, w = widths[0]
    check.check('width at the cut', beta - (b + 1 - w) > Fraction(1, 100))
    stats = finish(rows, f, widths, scale, True)
    check.check('unit delay exclusion', stats == (192, 108649, 3262), str(stats))
    scale = 1 << 42
    for strict, n, expected in (
        (True, 350, (347, 28267, 1592)),
        (False, 521, (521, 135732, 1653)),
    ):
        f = [(261 * i - int(i > 0 and strict)) // 167 for i in range(n + 1)]
        widths = strip(f, 167 if strict else 0)
        rows = set(sources(widths[0], False, scale))
        stats = finish(rows, f, widths, scale, False)
        check.check(
            f'all-odd exclusion through row {expected[0]}',
            stats == expected,
            str(stats),
        )
