"""Check the residue-type classification and the periodic-section rigidity.

From the repository root run
uv run --no-sync python \
    wiki/theory/models_computation/L15206_periodic_sections_force_residue_types/evidence/main.py
Allow a few minutes; --quick takes under a minute. Python integers
only; the sampled maps come from fixed seeds.

A map of type (m,a,c) is g(mn)=n, g(mn+r)=an+t_r with t_r=(ar+c_r)/m.
The conductor gamma* and the residue types are those of the card.

Checks:

- clause (a), periodic and invariant: for sampled maps with m=2..5 and
  every modulus q up to 60 (30 with --quick), the finest partition of
  Z/q on whose classes a q-periodic function is invariant, computed by
  union-find over all residue relations, equals the pull-back of the
  residue types modulo gcd(q, gamma*). This is complete for q-periodic
  functions;
- clause (a), eventually periodic and eventually invariant: on the
  integers up to X, joining x with g(x) for every multiple of m and for
  every other x >= 5m, and x with x+q for x >= 40, gives classes on
  1..60 equal to the predicted ones;
- clause (b): on the integers up to X, joining x with g(x) for every x
  and x with x+mP only for non-multiples of m from 40 on, gives classes
  on 1..60 equal to the orbits modulo gcd(P, gamma*), for positive maps
  only. The periods P share factors with a and m, some c_r share
  factors with a, and for some maps the classes c_r m^k miss units;
- clause (b) for m=2 and strictly periodic sections: union-find over
  the relations f(2n+1)=f(odd(an+t)) on Z/p, for n below a bound;
- the set V of step 1 of clause (b): it is closed under multiplication
  by m, holds g(x) for every x that is not a multiple of m, and each y
  in V has g((m^l y-c_r)/a)=m^(l-1) y for some l and r;
- the conductor and the residue types of the named maps, and its
  relation to the number Delta of Matthews;
- the two examples showing that exact invariance and positivity are
  needed in clause (b).

The check of clause (a) on Z/q joins every relation there is, so it
fails for a prediction that is too coarse or too fine. The union-finds
of the other checks of the two clauses join only some of the relations
that the hypotheses impose, so their classes refine the true ones. A
prediction coarser than the true classes always fails there, and
equality confirms the forward direction on the window. A prediction that
is too fine fails there only if the window holds a missing relation.
"""

from __future__ import annotations

import math
import random

from tools import Checker, evidence_parser

# named maps (m, a, c) with a short name
NAMED: tuple[tuple[str, int, int, tuple[int, ...]], ...] = (
    ('3x+1', 2, 3, (1,)),
    ('3x-1', 2, 3, (-1,)),
    ('3x+5', 2, 3, (5,)),
    ('3x+15', 2, 3, (15,)),
    ('3x+7', 2, 3, (7,)),
    ('3x+23', 2, 3, (23,)),
    ('5x+1', 2, 5, (1,)),
    ('5x-1', 2, 5, (-1,)),
    ('5x+3', 2, 5, (3,)),
    ('7x+1', 2, 7, (1,)),
    ('7x+15', 2, 7, (15,)),
    ('9x+1', 2, 9, (1,)),
    ('m3A', 3, 4, (-1, 1)),
    ('m3B', 3, 4, (5, -5)),
    ('m3C', 3, 5, (1, 2)),
)
# more positive maps where the classes of the c_r m^k are not the units mod a
NOT_UNITS: tuple[tuple[int, int, tuple[int, ...]], ...] = (
    (2, 7, (3,)),
    (2, 7, (-5,)),
    (2, 7, (7,)),
    (2, 3, (3,)),
    (2, 3, (9,)),
    (2, 5, (5,)),
    (2, 5, (15,)),
    (2, 9, (3,)),
    (2, 15, (3,)),
    (2, 15, (7,)),
    (2, 17, (1,)),
)
# the conductor and the sizes of the residue types of each named map
TYPES: dict[str, tuple[int, list[int]]] = {
    '3x+1': (1, [1]),
    '3x-1': (1, [1]),
    '3x+5': (5, [1, 4]),
    '3x+15': (5, [1, 4]),
    '3x+7': (7, [1, 6]),
    '3x+23': (23, [1, 11, 11]),
    '5x+1': (1, [1]),
    '5x-1': (1, [1]),
    '5x+3': (3, [1, 2]),
    '7x+1': (1, [1]),
    '7x+15': (15, [1, 2, 4, 8]),
    '9x+1': (1, [1]),
    'm3A': (1, [1]),
    'm3B': (5, [1, 4]),
    'm3C': (1, [1]),
}


class Partition:
    """Union-find on 0..size-1."""

    def __init__(self: Partition, size: int) -> None:
        """Start from singletons."""
        self.parent = list(range(size))

    def find(self: Partition, x: int) -> int:
        """Return the representative of x."""
        parent = self.parent
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(self: Partition, x: int, y: int) -> None:
        """Join the classes of x and y."""
        x, y = self.find(x), self.find(y)
        if x != y:
            self.parent[max(x, y)] = min(x, y)


def canon(labels: list[int]) -> tuple[int, ...]:
    """Relabel a partition by first occurrence."""
    seen: dict[int, int] = {}
    return tuple(seen.setdefault(v, len(seen)) for v in labels)


def offsets(m: int, a: int, c: tuple[int, ...]) -> tuple[int, ...]:
    """Return t_r = (a r + c_r)/m for r = 1..m-1."""
    return tuple((a * r + c[r - 1]) // m for r in range(1, m))


def step(x: int, m: int, a: int, c: tuple[int, ...]) -> int:
    """Apply the map of type (m, a, c)."""
    r = x % m
    return x // m if r == 0 else (a * x + c[r - 1]) // m


def gamma(m: int, c: tuple[int, ...]) -> int:
    """Return the gcd of all (m-1) c_r and all c_r - c_s."""
    value = 0
    for first in c:
        value = math.gcd(value, (m - 1) * first)
        for second in c:
            value = math.gcd(value, first - second)
    return value


def matthews_delta(m: int, a: int, c: tuple[int, ...]) -> int:
    """Return Delta for slopes (1, a, ..., a) and residues (0, -c_r)."""
    slopes = (1, *((a,) * (m - 1)))
    residues = (0, *(-x for x in c))
    value = 0
    for i in range(m):
        for j in range(i + 1, m):
            term = residues[j] * (m - slopes[i]) - residues[i] * (m - slopes[j])
            value = math.gcd(value, term)
    return value


def conductor(m: int, a: int, c: tuple[int, ...]) -> int:
    """Return gamma*, the largest divisor of gamma prime to a m."""
    star = gamma(m, c)
    while math.gcd(star, a * m) > 1:
        star //= math.gcd(star, a * m)
    return star


def residue_types(q: int, m: int, a: int, c: tuple[int, ...]) -> list[int]:
    """Label Z/q by orbits of mu and alpha, for q dividing gamma*."""
    part = Partition(q)
    if q > 1:
        inverse = pow(m, -1, q)
        for x in range(q):
            part.union(x, inverse * x % q)
            part.union(x, inverse * (a * x + c[0]) % q)
    return [part.find(x) for x in range(q)]


def predicted(q: int, m: int, a: int, c: tuple[int, ...]) -> tuple[int, ...]:
    """Pull back the types modulo gcd(q, gamma*) to Z/q."""
    d = math.gcd(q, conductor(m, a, c))
    labels = residue_types(d, m, a, c)
    return canon([labels[x % d] for x in range(q)])


def residue_partition(q: int, m: int, a: int, c: tuple[int, ...]) -> tuple[int, ...]:
    """Finest partition of Z/q for q-periodic invariant functions."""
    t = offsets(m, a, c)
    part = Partition(q)
    for x in range(q):
        part.union(x, m * x % q)
        for r in range(1, m):
            part.union((m * x + r) % q, (a * x + t[r - 1]) % q)
    return canon([part.find(x) for x in range(q)])


def sample_map(rng: random.Random, m: int, a: int, bound: int) -> tuple[int, ...]:
    """Return c with a r + c_r = 0 mod m and |c_r| <= bound."""
    c = []
    for r in range(1, m):
        base = (-a * r) % m
        choices = [x for x in range(-bound, bound + 1) if x % m == base]
        c.append(rng.choice(choices))
    return tuple(c)


def v_classes(m: int, a: int, c: tuple[int, ...]) -> set[int]:
    """Return the classes c_r m^k mod a, k >= 0."""
    return {cr * pow(m, k, a) % a for cr in c for k in range(a)}


def window_partition(
    m: int,
    a: int,
    c: tuple[int, ...],
    shift: int,
    top: int,
    *,
    eventual: bool,
    off_multiples: bool,
) -> tuple[int, ...]:
    """Join the imposed relations on 1..top and return the classes on 1..60."""
    part = Partition(top + 1)
    for x in range(1, top + 1):
        if not (eventual and x % m != 0 and x < 5 * m):
            y = step(x, m, a, c)
            if 1 <= y <= top:
                part.union(x, y)
        if x >= 40 and x + shift <= top and not (off_multiples and x % m == 0):
            part.union(x, x + shift)
    return canon([part.find(x) for x in range(1, 61)])


def check_clause_a(chk: Checker, quick: bool) -> None:
    """Clause (a) at the residue level and on the integers."""
    rng = random.Random(20261224)
    qmax, count = (30, 40) if quick else (60, 120)
    total = bad = nonconstant = 0
    maps = [(m, a, c) for _, m, a, c in NAMED]
    while len(maps) < count:
        m = rng.randint(2, 5)
        a = rng.choice([x for x in range(2, 30) if math.gcd(x, m) == 1])
        maps.append((m, a, sample_map(rng, m, a, 40)))
    for m, a, c in maps:
        for q in range(1, qmax + 1):
            want = predicted(q, m, a, c)
            total += 1
            bad += residue_partition(q, m, a, c) != want
            nonconstant += len(set(want)) > 1
    chk.check(
        'clause (a): q-periodic invariants are the predicted type functions '
        f'in all {total} cases (map, q)',
        bad == 0 and total == count * qmax,
        f'{bad} mismatches',
    )
    chk.check(
        'clause (a): nonconstant cases occur, 3x+5 at q=5 among them',
        nonconstant > 0 and residue_partition(5, 2, 3, (5,)) == (0, 1, 1, 1, 1),
    )
    # integers: eventual invariance and eventual periodicity
    top = 20000 if quick else 60000
    cases = bad = 0
    for _, m, a, c in NAMED:
        for q in (5, 12, 23, 46) if not quick else (5, 23):
            cases += 1
            got = window_partition(m, a, c, q, top, eventual=True, off_multiples=False)
            bad += got != window_predicted(m, a, c, q)
    chk.check(
        f'clause (a): on the integers up to {top}, eventual relations give '
        f'the predicted classes in {cases} cases',
        bad == 0,
        f'{bad} mismatches',
    )


def window_predicted(m: int, a: int, c: tuple[int, ...], q: int) -> tuple[int, ...]:
    """Predicted classes on 1..60 for eventual period q."""
    d = math.gcd(q, conductor(m, a, c))
    labels = residue_types(d, m, a, c)
    return canon([labels[x % d] for x in range(1, 61)])


def check_clause_b(chk: Checker, quick: bool) -> None:
    """Clause (b) on the integers, and the set V of step 1."""
    rng = random.Random(20261225)
    maps = [(m, a, c) for _, m, a, c in NAMED] + list(NOT_UNITS)
    fixed = len(maps)
    sampled = 4 if quick else 14
    while len(maps) < fixed + sampled:
        m = rng.randint(2, 5)
        a = rng.choice([x for x in range(2, 12) if math.gcd(x, m) == 1])
        c = sample_map(rng, m, a, 30)
        if min(offsets(m, a, c)) >= 1:
            maps.append((m, a, c))
    chk.check(
        'clause (b): every tested map is positive',
        all(min(offsets(m, a, c)) >= 1 for m, a, c in maps),
    )
    chk.check(
        'the classes c_r m^k mod a are not all the units for the extra maps',
        all(
            v_classes(m, a, c) != {y for y in range(a) if math.gcd(y, a) == 1}
            for m, a, c in NOT_UNITS
        ),
    )
    top = 30000 if quick else 100000
    periods = (5, 6, 14) if quick else (1, 3, 4, 5, 6, 7, 14, 15, 21, 23)
    cases = bad = nonconstant = 0
    for m, a, c in maps:
        for period in periods:
            cases += 1
            got = window_partition(
                m, a, c, m * period, top, eventual=False, off_multiples=True
            )
            want = window_predicted(m, a, c, period)
            bad += got != want
            nonconstant += len(set(want)) > 1
    chk.check(
        f'clause (b): on the integers up to {top}, periodic tails off the '
        f'multiples of m give the orbits mod gcd(P, gamma*) in {cases} cases',
        bad == 0 and nonconstant > 0,
        f'{bad} mismatches, {nonconstant} nonconstant',
    )
    # step 1: V is closed under m, holds g(x), and each y in V is reached
    closed = reached = True
    for m, a, c in maps:
        classes = v_classes(m, a, c)
        for y in range(1, 400):
            if y % m != 0:
                closed = closed and step(y, m, a, c) % a in classes
            if y % a not in classes:
                continue
            closed = closed and m * y % a in classes
            pairs = [
                (ell, r)
                for ell in range(1, a + 1)
                for r in range(1, m)
                if (m**ell * y - c[r - 1]) % a == 0
            ]
            reached = reached and bool(pairs)
            for ell, r in pairs:
                x = (m**ell * y - c[r - 1]) // a
                reached = reached and x % m == r
                reached = reached and step(x, m, a, c) == m ** (ell - 1) * y
    chk.check('clause (b): V is closed under m and holds g(x), x < 400', closed)
    chk.check(
        'clause (b), step 1: g((m^l y - c_r)/a) = m^(l-1) y for y < 400 in V',
        reached,
    )


def check_named(chk: Checker) -> None:
    """The conductor and residue types of the named maps, and Delta."""
    for name, m, a, c in NAMED:
        star = conductor(m, a, c)
        labels = residue_types(star, m, a, c)
        sizes = sorted(labels.count(v) for v in set(labels))
        chk.check(
            f'{name}: gamma* = {TYPES[name][0]} and type sizes {TYPES[name][1]}',
            (star, sizes) == TYPES[name],
        )
    squares = {x * x % 23 for x in range(1, 23)}
    labels = residue_types(23, 2, 3, (23,))
    chk.check(
        '3x+23: the type of 1 is the set of nonzero squares mod 23',
        {x for x in range(23) if labels[x] == labels[1]} == squares,
    )
    rng = random.Random(20261226)
    divides = matches = True
    for _ in range(1500):
        m = rng.randint(2, 6)
        a = rng.choice([x for x in range(2, 60) if math.gcd(x, m) == 1])
        c = sample_map(rng, m, a, 60)
        delta = matthews_delta(m, a, c)
        divides = divides and delta % gamma(m, c) == 0
        if m == 2:
            matches = matches and delta == gamma(m, c) == abs(c[0])
    chk.check('gamma divides Delta on 1500 sampled maps', divides)
    chk.check('gamma = Delta = |c| on the sampled maps with m = 2', matches)
    chk.check(
        'type (3,5,(1,2)): gamma = 1 and Delta = 2',
        (gamma(3, (1, 2)), matthews_delta(3, 5, (1, 2))) == (1, 2),
    )


def odd_part(n: int) -> int:
    """Return the odd part of n >= 1."""
    return n >> ((n & -n).bit_length() - 1)


def check_strict(chk: Checker, quick: bool) -> None:
    """Clause (b) for m = 2 on Z/p, for sections periodic from n = 0."""
    bound = 4000 if quick else 20000
    cases = bad = nonconstant = 0
    for a in (3, 5, 7, 9, 11, 13, 15, 21):
        for c in (-1, 1, 3, 5, 7, 15, 21, 35):
            t = (a + c) // 2
            if t < 1:
                continue
            for p in range(1, 50 if quick else 106):
                if math.gcd(p, 2 * a) != 1:
                    continue
                part = Partition(p)
                for n in range(bound):
                    part.union((2 * n + 1) % p, odd_part(a * n + t) % p)
                got = canon([part.find(x) for x in range(p)])
                small = math.gcd(p, c)
                coarse = Partition(small)
                for x in range(small):
                    coarse.union(x, 2 * x % small)
                    coarse.union(x, a * x % small)
                want = canon([coarse.find(x % small) for x in range(p)])
                cases += 1
                bad += got != want
                nonconstant += len(set(want)) > 1
    chk.check(
        'clause (b), m = 2: a strictly periodic odd section gives the classes '
        f'mod gcd(p, c) under 2 and a in {cases} cases',
        bad == 0 and nonconstant > 0,
        f'{bad} mismatches',
    )


def check_examples(chk: Checker, quick: bool) -> None:
    """The set {3 * 2^k} under 3x+1 and under type (2, 3, -11)."""
    top = 10**5 if quick else 10**6

    def member(x: int) -> bool:
        return x % 3 == 0 and (x // 3) & (x // 3 - 1) == 0

    fails = [x for x in range(1, top) if member(x) != member(step(x, 2, 3, (1,)))]
    chk.check(
        'under 3x+1 the relation f(g(x))=f(x) fails for {3*2^k} only at x=3 '
        f'below {top}',
        fails == [3],
    )
    fails = [
        x
        for x in range(1, top)
        if step(x, 2, 3, (-11,)) >= 1 and member(x) != member(step(x, 2, 3, (-11,)))
    ]
    chk.check(
        'type (2,3,-11): {3*2^k} satisfies every relation with g(x) >= 1 '
        f'below {top}, and g(3) = -1',
        fails == [] and step(3, 2, 3, (-11,)) == -1 and offsets(2, 3, (-11,)) == (-4,),
    )
    odd = [x for x in range(1, top, 2) if member(x)]
    chk.check(
        'the only odd member of {3*2^k} is 3, so f(2n+1) = 0 from n = 2',
        odd == [3],
    )


def main() -> int:
    """Run every check."""
    args = evidence_parser(__doc__ or 'Check residue-type rigidity.').parse_args()
    chk = Checker()
    check_clause_a(chk, args.quick)
    check_clause_b(chk, args.quick)
    check_strict(chk, args.quick)
    check_named(chk)
    check_examples(chk, args.quick)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
