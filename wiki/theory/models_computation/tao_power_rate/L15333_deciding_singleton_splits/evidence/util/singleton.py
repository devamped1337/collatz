"""Finite checks for the singleton argument, using exact rational arithmetic."""

from fractions import Fraction as Q
from itertools import product

I = 0, Q(0)
THREE = Q(3)


def image(row, y):
    d, c = row
    return (y - c) / THREE**d


def step(x):
    p = x.numerator % 2
    return (3**p * x + p) / 2


def child(row, p):
    d, c = row
    f = (p - c.numerator) % 2
    e = d + p - f
    return e, (3**p * c + p - THREE**e * f) / 2


def parents(row, p):
    e, b = row
    return {(e - p + f, (2 * b - p + THREE**e * f) / 3**p) for f in (0, 1)}


def nodes(rows, p):
    return frozenset(child(a, p) for a in rows)


def hit(x):
    """Return the word up to zero, or None at a nonzero integer."""
    word = []
    for _ in range(256):
        if x.denominator == 1:
            return word if not x else None
        word.append(x.numerator % 2)
        x = step(x)
    raise ArithmeticError('integrality guard reached')


def misses(rows, y):
    return all(hit(image(a, y)) is None for a in rows)


def witness(rows, budget):
    if misses(rows, Q(0)):
        return Q(0)
    if not budget or I in rows:
        return None
    covers = []
    for a in rows:
        word = hit(image(a, Q(0)))
        if word is not None and sum(word) == a[0]:
            covers.append(len(word))
    if not covers:
        for n in range(64):
            y = Q(-(2**n), 3)
            if misses(rows, y):
                return y
        raise ArithmeticError('one-odd witness guard reached')
    for t in range(min(covers)):
        tail = witness(nodes(rows, 1), budget - 1)
        if tail is not None:
            return 2**t * (2 * tail - 1) / 3
        rows = nodes(rows, 0)
    return None


def complete(a):
    """Reach an inactive fixed entry, then lift the free identity."""
    y = witness({a}, 1)
    word = hit(y)
    row = a
    for p in word:
        row = child(row, p)
    for _ in range(16):
        z = image(row, Q(0))
        if row[0] <= -1 and z and z.denominator == 1 and abs(row[1]) < Q(1, 3):
            break
        row = child(row, 0)
        word.append(0)
    else:
        raise ArithmeticError('completion guard reached')
    lifts = {I}
    for p in reversed(word):
        lifts = {b for x in lifts for b in parents(x, p)}
    return lifts


def pairs(check):
    f, g = (1, Q(1)), (-1, Q(-1, 3))
    h, k = (1, Q(2)), (-1, Q(-2, 3))
    fixed = (parents(I, 0) | parents(I, 1)) - {I}
    check.check('nonidentity parents', fixed == {f, g})
    seeds = set()
    counts = {}
    for a in fixed:
        lifts = complete(a)
        counts[a] = len(lifts)
        for b in lifts - {I, a}:
            if witness({a, b}, 2) is None:
                seeds.add(frozenset((a, b)))
    check.check('two-neighbor completion', counts == {f: 128, g: 2})
    check.check('predecessors of identity', seeds == {frozenset((f, g))})

    # Every minimal pair has an all-even exit to the identity.
    seen = set()
    while seeds:
        pair = seeds.pop()
        seen.add(pair)
        if len(seen) > 8:
            raise ArithmeticError('pair closure guard reached')
        for a, b in product(*(parents(row, 0) for row in pair)):
            candidate = frozenset((a, b))
            if len(candidate) == 2 and I not in candidate and candidate not in seen:
                if witness(candidate, 2) is None:
                    seeds.add(candidate)
    check.check('all-even ancestors', seen == {frozenset((f, g)), frozenset((h, k))})
    check.check(
        'both children close',
        all(
            I in out or out in seen for s in seen for out in (nodes(s, 0), nodes(s, 1))
        ),
    )


def merge(g, z):
    """Start at x and 3^g x+z. Balance agreements until the tie."""
    a = (-g, -Q(z) / 3**g)
    debt = steps = 0
    for gap in range(g, 0, -1):
        todo = [(a, debt)]
        scale = 3**gap - 1
        valuation = (scale & -scale).bit_length() - 1
        for _ in range(3 + valuation):
            odd = next((item for item in todo if item[0][1].numerator % 2), None)
            steps += 1
            if odd:
                a, debt = odd
                a = child(a, 1)
                if a[0] != 1 - gap or image(a, 0).denominator != 1:
                    return False
                break
            todo = [
                (child(b, p), s + 2 * p - 1)
                for b, s in todo
                for p in (0, 1)
                if abs(s + 2 * p - 1) <= 1
            ]
        else:
            return False
    if steps > 6 * g:
        return False
    a = (0, -abs(a[1]))  # Order the two equal-count sites.
    while a != I:
        j = -a[1]
        a = child(a, 0)
        while a[0] and not a[1].numerator % 2:
            if not a[1]:
                return False
            a = child(a, 0)
        if a[0]:
            a = child(a, 1)
        if a[0] or not 0 <= -a[1] < j or a[1].denominator != 1:
            return False
    return True


def run(check, quick=False):
    rows = {
        (d, Q(n, 3**k)) for d in range(-3, 4) for k in range(4) for n in range(-8, 9)
    }
    check.check(
        'forward branches on two tails and both parents',
        all(
            len(parents(a, p)) == 2
            and child(b, p) == a
            and image(a, u) == step(image(b, (2 * u - p) / 3**p))
            for a in rows
            for p in (0, 1)
            for b in parents(a, p)
            for u in (Q(0), Q(1))
        ),
    )
    pairs(check)
    for m in range(1, 1 + (4 if quick else 10)):
        rows = {(1 - i, Q(2 ** (i + 1), 3**i) - 1) for i in range(m)}
        y = Q(2, 3) ** m - 1
        check.check(
            f'least cost {m}',
            witness(rows, m - 1) is None
            and hit(y) == [1] * m
            and misses(rows, y)
            and witness(rows, m) == y,
        )
    r = 8 if quick else 64
    check.check(
        f'integer pair mergers for gaps 0 to 12 and intercepts {-r} to {r}',
        all(merge(g, z) for g in range(13) for z in range(-r, r + 1)),
    )
    h = 5 if quick else 8
    rows = {(0, Q(-i * 2**h)) for i in (1, 2, 3)}
    level = [rows | {I}]
    for _ in range(h):
        level = [nodes(s, p) for s in level for p in (0, 1)]
    check.check(
        f'three translations stay distinct through {h} steps',
        misses(rows, Q(0)) and all(len(s) == 4 for s in level),
    )
    for p in [0] * h + [1, 1, 0, 0, 0]:
        rows = nodes(rows, p)
    check.check('the translations do merge away from the identity', rows == {(0, -1)})
