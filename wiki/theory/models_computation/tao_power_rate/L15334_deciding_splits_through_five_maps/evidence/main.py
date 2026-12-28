"""Finite part of the three-pair argument for L15334.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps/evidence/main.py

Allow a few seconds. Both modes run the same check. Using exact integers
and sets, build the projection tables, bound the last free parameter, and
check every pairing of the two choices at the remaining triples. Also
check the tables for a triangle and a separate pair. This
verifies the finite implications in the proof. It neither evaluates the
uniform horizon nor runs the decision on a list of maps.
"""

from functools import cache
from itertools import product

from tools import Checker, evidence_parser
from util.triangles import check_triangles

Edge = tuple[int, int]
Group = tuple[Edge, ...]
Table = set[tuple[Edge, Edge]]
X, F, H, U, P, V = (0, 0), (1, 1), (1, 2), (2, 2), (1, 3), (2, 5)
ANY = (-1, 0)
ALL = {(ANY, ANY)}
BASE = {(ANY, X), (F, F), (H, H)}
WIDE = {(ANY, a) for a in (X, F, H)}


@cache
def children(edge: Edge) -> tuple[Edge, Edge]:
    """Evaluate both sites at lower arguments 0 and 1, then reorder."""
    g, b = edge
    out = []
    for p in (0, 1):
        y = 3**g * p + b
        q = y % 2
        u, v = 2 * p, (3**q * y + q) // 2
        h = g + q - p
        if h < 0:
            h, u, v = -h, v, u
        c = v - 3**h * u
        out.append((h, c if h else abs(c)))
    return out[0], out[1]


@cache
def parents(edge: Edge) -> set[Edge]:
    """Try all old parities, allowing either order at a tie."""
    h, v = edge
    result = set()
    for p, q, t in product((0, 1), (0, 1), (v,) if h else (v, -v)):
        g = h + p - q
        b, remainder = divmod(2 * t + p * 3**h - q, 3**q)
        if g >= 0 and not remainder:
            result.add((g, b if g else abs(b)))
    if not all(edge in children(a) for a in result):
        raise ArithmeticError('Bad inverse step')
    return result


def pair(a: Edge, b: Edge) -> tuple[Edge, Edge]:
    """Use one order for each unordered pair."""
    return (a, b) if a <= b else (b, a)


def reduce_table(table: Table) -> Table:
    """Discard clauses already covered by a blank."""
    if (ANY, ANY) in table:
        return ALL
    return {
        (a, b)
        for a, b in table
        if a == ANY or ((ANY, a) not in table and (ANY, b) not in table)
    }


def matches(table: Table, a: Edge, b: Edge) -> bool:
    """Test membership of a specified projection."""
    return (
        (ANY, ANY) in table
        or (ANY, a) in table
        or (ANY, b) in table
        or pair(a, b) in table
    )


@cache
def choices(a: Edge, intersect: bool) -> Table:
    """Possible parent and complementary child, or two copies for intersection."""
    if intersect:
        return {(a, a)}
    result = set()
    for x in parents(a):
        left, right = children(x)
        result.add((x, right if left == a else left))
    return result


@cache
def slot(a: Edge, b: Edge, intersect: bool) -> set[Edge]:
    """Solve two constraints on a single slot."""
    if a == ANY:
        if b == ANY:
            return {ANY}
        a, b = b, a
    return {x for x, y in choices(a, intersect) if b == ANY or b == y}


def combine(first: Table, second: Table, intersect: bool = False) -> Table:
    """Cover two complementary children, or intersect two tables."""
    out = set()
    for a, b in first:
        if a == ANY:
            for c, d in second:
                for i, j in ((c, d), (d, c)):
                    for x in slot(a, i, intersect):
                        for y in slot(b, j, intersect):
                            out.add(pair(x, y))
        else:
            for x, u in choices(a, intersect):
                for y, v in choices(b, intersect):
                    if matches(second, u, v):
                        out.add(pair(x, y))
    return reduce_table(out)


def next_level(upper: Table) -> Table:
    """Close the table W, then use uniqueness of an infinite hold."""
    w = reduce_table(WIDE | combine(upper, ALL))
    for _ in range(16):
        enlarged = reduce_table(w | combine(w, w))
        if enlarged == w:
            break
        w = enlarged
    else:
        raise ArithmeticError('Projection table W did not close')
    level = ALL
    for _ in range(5):
        level = reduce_table(w | combine(w, level))
    return level


def projections(check: Checker) -> tuple[Table, Table]:
    """Refine downwards after adding each of three levels."""
    rows = [BASE]
    sizes = []
    for n in range(1, 4):
        rows.append(next_level(rows[-1]))
        for _ in range(12):
            new = [BASE]
            for j in range(1, n + 1):
                below = ALL if j == n else rows[j + 1]
                terminal = WIDE if j == n else BASE
                moved = combine(new[-1], below)
                held = combine(rows[j], rows[j])
                test = reduce_table(terminal | moved | held)
                new.append(combine(rows[j], test, intersect=True))
            if new == rows:
                break
            rows = new
        sizes.append([len(row) for row in rows[1:]])
        if n == 2:
            high, low = rows[1:]
    check.check(
        'three successive projection sizes',
        sizes == [[17], [14, 79], [3, 14, 79]],
        str(sizes),
    )
    check.check('top has only the terminal clauses', rows[1] == BASE)
    check.check(
        'gap two permits a blank only beside X', {b for a, b in high if a == ANY} == {X}
    )
    check.check(
        'gap one permits blanks beside X, F, H',
        {b for a, b in low if a == ANY} == {X, F, H},
    )
    return low, high


def terminal(t: Group) -> bool:
    """Stop the auxiliary test on a crossing or a repeated special type."""
    return X in t or t.count(F) >= 2 or t.count(H) >= 2


def matchings(t: Group):
    """Take all assignments up to interchanging the two alternatives."""
    for signs in product((1, -1), repeat=len(t) - 1):
        columns = [children(a)[::s] for a, s in zip(t, (1, *signs), strict=True)]
        left, right = zip(*columns, strict=True)
        yield tuple(sorted(left)), tuple(sorted(right))


@cache
def leave(t: Group, steps: int) -> bool:
    """Force a gap above two without a terminal by the given depth."""
    if terminal(t):
        return False
    if t[-1][0] > 2:
        return True
    return steps > 0 and all(
        leave(u, steps - 1) or leave(v, steps - 1) for u, v in matchings(t)
    )


def triples(check: Checker, tables: tuple[Table, Table]) -> None:
    """Bound the unspecified parameter, then delete impossible triples."""
    fixed = {(F, H)}
    for g, table in enumerate(tables, 1):
        fixed.update(
            t for t in table if t[0] != ANY and t[1][0] <= g and not terminal(t)
        )
    check.check(
        '38 specified pairs leave within six steps',
        len(fixed) == 38 and all(leave(t, 6) for t in fixed),
    )
    pool = {X, F, H}
    for _ in range(6):
        pool |= {p for a in pool for p in parents(a) if p[0] <= 2}
    check.check('203 possible third parameters before testing', len(pool) == 203)
    sample = {tuple(sorted((a, b, c))) for a, b in fixed for c in pool}
    kept = {t for t in sample if t[-1][0] and not terminal(t)}

    def allowed(t: Group) -> bool:
        return terminal(t) or not t[-1][0] or t in kept

    counts = [len(kept)]
    for _ in range(6):
        kept = {
            t for t in kept if any(allowed(u) and allowed(v) for u, v in matchings(t))
        }
        counts.append(len(kept))
    check.check(
        'successive triple counts',
        counts == [7379, 788, 107, 31, 17, 14, 14],
        str(counts),
    )
    check.check(
        'two allowed children are both terminal',
        all(
            terminal(u) and terminal(v)
            for t in kept
            for u, v in matchings(t)
            if allowed(u) and allowed(v)
        ),
    )
    check.check(
        'no U and always F or V', all(U not in t and (F in t or V in t) for t in kept)
    )
    s = {X, F, H} | {a for t in kept if F in t and H in t for a in t}
    check.check(
        'third parameters beside F and H', s == {X, F, H, (0, 1), (1, 4), V, (2, 7)}
    )
    both = {a for b in s for a in parents(b) if all(x in s for x in children(a))}
    check.check('both children in this set only at X, H, P', both == {X, H, P})


def main() -> int:
    """Run the complete finite calculation in both modes."""
    evidence_parser(__doc__ or 'Three monitored pairs').parse_args()
    check = Checker()
    triples(check, projections(check))
    check_triangles(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
