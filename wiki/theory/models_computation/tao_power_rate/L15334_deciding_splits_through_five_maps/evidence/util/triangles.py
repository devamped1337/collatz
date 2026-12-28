"""A triangle and a separate pair in the decision for five maps.

The evidence entry point calls check_triangles in both modes. Build all
tables from the two branch maps, using only integer arithmetic.
"""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from functools import lru_cache
from itertools import product
from typing import NamedTuple

from tools import Checker

Edge = tuple[int, int]
Shape = tuple[Edge, ...]
State = tuple[Shape, Edge]
X, F, H, U = (0, 0), (1, 1), (1, 2), (2, 2)


def normalize(rows: Iterable[Edge]) -> Shape:
    """Sort the rows, then take the first as variable. Omit that row."""
    first, *other = sorted(rows)
    g, b = first
    return tuple((h - g, c - b * 3 ** (h - g)) for h, c in other)


@lru_cache(4096)
def children(s: Shape) -> tuple[Shape, Shape]:
    """Act on an edge or a triangle at first-row arguments 0 and 1."""
    out = []
    for p in (0, 1):
        rows = []
        for g, b in (X, *s):
            y = 3**g * p + b
            q = y % 2
            rows.append((g + q, (3**q * y + q) // 2))
        out.append(normalize(rows))
    return out[0], out[1]


@lru_cache(4096)
def parents(s: Shape) -> set[Shape]:
    """Invert the two or three sites, scaling all intercepts by three."""
    out = set()
    for bits in product((0, 1), repeat=len(s) + 1):
        old = normalize(
            (g - p, (2 * b - p) * 3 ** (1 - p))
            for (g, b), p in zip((X, *s), bits, strict=True)
        )
        if any(b % 3 for g, b in old):
            continue
        t = tuple((g, b // 3) for g, b in old)
        if s not in children(t):
            raise ArithmeticError('Incorrect inverse')
        out.add(t)
    return out


def before(edges: set[Edge]) -> set[Edge]:
    """Parents of single edges."""
    return {p[0] for e in edges for p in parents((e,))}


def edges(t: Shape) -> Shape:
    """Three edge parameters of a triangle in row order 01, 02, 12."""
    (g, b), (h, c) = t
    return (*t, (h - g, c - b * 3 ** (h - g)))


def join(x: Edge, y: Edge) -> set[Shape]:
    """Identify one endpoint of x with one of y in all four ways."""
    x, y = sorted((x, y))
    (g, b), (h, c) = x, y
    result = {
        normalize((X, x, y)),
        normalize((X, x, (g + h, b * 3**h + c))),
        normalize((X, y, (g + h, c * 3**g + b))),
    }
    quotient, remainder = divmod(c - b, 3**g)
    if not remainder:
        result.add(normalize((X, (h - g, quotient), (h, c))))
    return result


class Table(NamedTuple):
    """Union of one-edge clauses and individual triangles."""

    singles: set[Edge]
    exact: set[Shape]


def make(singles: set[Edge], exact: set[Shape]) -> Table:
    """Remove exact clauses subsumed by a single edge."""
    return Table(singles, {t for t in exact if singles.isdisjoint(edges(t))})


def has(a: Table, t: Shape) -> bool:
    """Check membership in a table."""
    return t in a.exact or not a.singles.isdisjoint(edges(t))


def union(*tables: Table) -> Table:
    """Combine all clauses in the given tables."""
    return make(
        {x for a in tables for x in a.singles},
        {t for a in tables for t in a.exact},
    )


def intersection(a: Table, b: Table) -> Table:
    """Intersect tables, accounting for distinct witnessing edges."""
    common = a.singles & b.singles
    out = {t for t in a.exact if has(b, t)} | {t for t in b.exact if has(a, t)}
    for x, y in product(a.singles - common, b.singles - common):
        out.update(join(x, y))
    return make(common, out)


def combine(a: Table, b: Table | None) -> Table:
    """Triangle parents with one child per table. None allows any child."""
    out = set()
    for t in a.exact:
        for s in parents(t):
            left, right = children(s)
            if b is None or has(b, right if left == t else left):
                out.add(s)
    first = before(a.singles)
    if b is None:
        return make(first, out)
    for t in b.exact:
        for s in parents(t):
            left, right = children(s)
            if has(a, right if left == t else left):
                out.add(s)
    second = before(b.singles)
    common = set()
    for e in first & second:
        (x,), (y,) = children((e,))
        if (x in a.singles and y in b.singles) or (y in a.singles and x in b.singles):
            common.add(e)
    for x, y in product(first - common, second - common):
        for t in join(x, y):
            left, right = children(t)
            if (has(a, left) and has(b, right)) or (has(a, right) and has(b, left)):
                out.add(t)
    return make(common, out)


BASE = Table({X}, {((1, 1), (2, 4)), ((1, 2), (2, 8))})
WIDE = Table({X, F, H}, set())


def next_level(above: Table) -> Table:
    """Hold closure and five updates from an unrestricted table."""
    w = union(WIDE, combine(above, None))
    for _ in range(16):
        larger = union(w, combine(w, w))
        if larger == w:
            break
        w = larger
    else:
        raise ArithmeticError('Triangle hold closure did not stabilize')
    r = union(w, combine(w, None))
    for _ in range(4):
        r = union(w, combine(w, r))
    return r


def levels(check: Checker) -> tuple[Table, Table]:
    """Cover the three highest external gaps and exclude a maximum above two."""
    rows = [BASE]
    counts = []
    for n in range(1, 4):
        rows.append(next_level(rows[-1]))
        for _ in range(12):
            new = [BASE]
            for j in range(1, n + 1):
                below = rows[j + 1] if j < n else None
                terminal = BASE if j < n else WIDE
                moved = combine(new[-1], below)
                held = combine(rows[j], rows[j])
                new.append(intersection(rows[j], union(terminal, moved, held)))
            if rows == new:
                break
            rows = new
        if n == 2:
            high, low = rows[1:]
        counts.append([(len(a.singles), len(a.exact)) for a in rows[1:]])
    check.check(
        'triangle projection sizes',
        counts == [[(3, 27)], [(1, 16), (3, 56)], [(1, 2), (1, 16), (3, 56)]],
        str(counts),
    )
    check.check('maximum external gap at most two', rows[1] == BASE)
    return high, low


def refine(check: Checker) -> tuple[Table, ...]:
    """Split off the external cases F, H, other unit gaps, and ties."""
    high, low = levels(check)
    z = union(BASE, combine(low, low))
    check.check('all tie holds covered', union(z, combine(z, z)) == z)
    f = h = j = low
    for _ in range(2):
        bound = combine(j, union(j, h))
        nf = union(BASE, Table({F}, set()), combine(high, None))
        nh = union(BASE, Table({H}, set()), combine(f, h))
        nj = union(BASE, bound, combine(high, z))
        nz = union(BASE, bound, combine(z, z))
        f, h, j, z = (
            intersection(a, b) for a, b in ((f, nf), (h, nh), (j, nj), (z, nz))
        )
    check.check(
        'only terminal one-edge clauses remain',
        high.singles == j.singles == z.singles == {X}
        and f.singles == {X, F}
        and h.singles == {X, H},
    )
    return high, f, h, j, z


def terminal(state: State) -> bool:
    """Stop at equality, at two F edges, or at two H edges."""
    t, e = state
    return has(BASE, t) or e == X or (e in (F, H) and e in edges(t))


def matchings(state: State) -> Iterator[tuple[State, State]]:
    """Keep both internal triangle parities together in each assignment."""
    t, e = state
    left, right = children(t)
    (x,), (y,) = children((e,))
    yield (left, x), (right, y)
    yield (left, y), (right, x)


def candidates(check: Checker) -> set[State]:
    """Restrict the triangle first and then its companion edge."""
    high, f, h, j, z = refine(check)
    shapes = set.union(high.exact, f.exact, h.exact, j.exact, z.exact) - BASE.exact

    def exits(t: Shape, depth: int) -> bool:
        if has(BASE, t):
            return False
        if t not in shapes:
            return True
        return depth > 0 and any(exits(u, depth - 1) for u in children(t))

    check.check(
        '92 triangle shapes exit safely within two steps',
        len(shapes) == 92 and all(exits(t, 2) for t in shapes),
    )
    pool = {X, F, H}
    for _ in range(2):
        pool |= {e for e in before(pool) if e[0] <= 2}
    check.check('15 external edge candidates', len(pool) == 15)

    def table(e: Edge) -> Table:
        if e == F:
            return f
        if e == H:
            return h
        return (z, j, high)[e[0]]

    return {
        (t, e)
        for t in shapes
        for e in pool
        if not terminal((t, e)) and has(table(e), t)
    }


def survivors(check: Checker) -> set[State]:
    """Test both matchings until the list stops shrinking."""
    kept = candidates(check)

    def allowed(s: State) -> bool:
        return terminal(s) or s in kept

    counts = [len(kept)]
    for _ in range(4):
        kept = {
            s for s in kept if any(allowed(x) and allowed(y) for x, y in matchings(s))
        }
        counts.append(len(kept))
    check.check(
        'successive triangle and pair counts',
        counts == [414, 86, 58, 55, 55],
        str(counts),
    )
    check.check('no external U among survivors', all(e != U for t, e in kept))

    def short(s: State, depth: int) -> bool:
        if terminal(s):
            return True
        if depth == 0:
            return False
        return all(
            not (allowed(x) and allowed(y))
            or (short(x, depth - 1) and short(y, depth - 1))
            for x, y in matchings(s)
        )

    check.check(
        'three steps suffice for all allowed matchings', all(short(s, 3) for s in kept)
    )
    return kept


def h_children(t: Shape) -> tuple[Shape, Shape]:
    """In order of lower parity on the unique H edge."""
    if edges(t).count(H) != 1:
        raise ArithmeticError('Expected one H')
    pair = children(t)
    return pair if H in t or t[0][1] % 2 == 0 else pair[::-1]


def disjoint_h(check: Checker, kept: set[State]) -> None:
    """Two parity tests for a triangle with H and a second H edge."""
    contains_h = Table({H}, set())

    def allowed(e: Edge) -> Table:
        return union(BASE, Table({e}, {t for t, a in kept if a == e}))

    f, h = allowed(F), allowed(H)
    odd = intersection(contains_h, combine(intersection(f, contains_h), h))
    check.check(
        'opposite H parities give a free child',
        not odd.singles
        and len(odd.exact) == 9
        and all(
            not has(h, x) or not has(f, y)
            for t in odd.exact
            if not has(BASE, t)
            for x, y in [h_children(t)]
        ),
    )
    even = intersection(contains_h, combine(BASE, None))
    bad = {t for t in even.exact if not has(BASE, t) and has(BASE, h_children(t)[0])}
    check.check(
        'exceptions at the common even step',
        not even.singles
        and len(even.exact) == 9
        and bad == {((1, 1), (2, 5)), ((2, 5), (3, 17))},
    )


def check_triangles(check: Checker) -> None:
    """Verify all finite implications for the four monitored edges."""
    check.check(
        'two terminal triangle children imply a terminal triangle',
        combine(BASE, BASE) == BASE,
    )
    disjoint_h(check, survivors(check))
