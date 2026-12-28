"""Check the lemmas and the examples behind the finite-kernel theorem.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/L15207_one_kernel_rigidity_in_base_m/evidence/main.py
The run takes under a minute, and a few seconds with --quick. Python
integers only; sampled maps come from fixed seeds.

A map of type (m,a,c) is g(mn)=n, g(mn+r)=an+t_r with t_r=(ar+c_r)/m.
R_k is the set of classes mod a^k that have a history of k steps off the
multiples of m, as in Section 3 of the proof.

Checks:

- the shift identity of Lemma 3 of the proof, on sampled maps, positive
  or not: g^i(m^i n+s) = a^k (n+eps)+s' with |eps| <= max |c_r|, k <= i,
  0 <= s' < a^k, and every iterate at least n - max |c_r|;
- the powers of m fill the classes 1 mod a^w, for the w of the proof;
- R_k is a union of classes mod a^e for k >= e, for the e of the proof,
  and R_k is stable under m, projects into R_(k-1) and holds g(x);
- R_2 is smaller than the full preimage of R_1 for type (3,11,(1,5)),
  and equal to it for 7x+1, where R_1 = {1,2,4};
- each class of R_k is realized: g^L(m^L n+s) = a^k n+v with
  1 <= s < 2 m^L, followed on actual orbits;
- on the integers up to X, joining x with g(x), and x with x+M only
  inside the set of the proof and from 40 on, gives on 1..60 the residue
  types modulo gcd(M, gamma*), for positive maps only;
- the set {3 * 2^k} has three binary sections, is invariant for type
  (2,3,-11), and for 3x+1 fails one relation only, while each of the
  levels 1 to 5 of its base 3 kernel brings a new section on 1..200;
- the function n -> residue type of n has at most gamma* sections in base
  m and in base a, while each level of the base 2 and base 3 kernels of
  the cycle basins of 3x-1, and of three basins of 3x+5, brings a new
  section on the window.

The automaton theorem of Cobham is not tested; it is a hypothesis.
"""

from __future__ import annotations

import math
import random
from collections.abc import Callable
from itertools import pairwise

from tools import Checker, evidence_parser

Map = tuple[int, int, tuple[int, ...]]

# positive maps (m, a, c) used throughout
MAPS: tuple[Map, ...] = (
    (2, 3, (1,)),
    (2, 3, (-1,)),
    (2, 3, (5,)),
    (2, 3, (23,)),
    (2, 3, (15,)),
    (2, 3, (9,)),
    (2, 5, (1,)),
    (2, 5, (3,)),
    (2, 7, (1,)),
    (2, 7, (15,)),
    (2, 9, (1,)),
    (2, 15, (7,)),
    (2, 21, (1,)),
    (3, 4, (-1, 1)),
    (3, 4, (5, -5)),
    (3, 4, (8, 1)),
    (3, 11, (1, 5)),
    (7, 2, (5, 3, 1, -1, 4, 2)),
    (8, 3, (5, 2, 7, 4, 1, -2, 3)),
    (10, 3, (7, 4, 1, -2, -5, -8, -11, -14, -17)),
)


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


def step(x: int, m: int, a: int, c: tuple[int, ...]) -> int:
    """Apply the map of type (m, a, c)."""
    r = x % m
    return x // m if r == 0 else (a * x + c[r - 1]) // m


def prime_factors(n: int) -> list[int]:
    """Return the primes dividing n >= 2, n small."""
    return [
        p for p in range(2, n + 1) if n % p == 0 and all(p % q for q in range(2, p))
    ]


def valuation(p: int, n: int) -> int:
    """Return the exponent of p in n != 0."""
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def order(m: int, n: int) -> int:
    """Return the order of m modulo n."""
    k, x = 1, m % n
    while x != 1 % n:
        x = x * m % n
        k += 1
    return k


def levels(m: int, a: int, c: tuple[int, ...]) -> tuple[int, int]:
    """Return the numbers w and b of the proof."""
    base = m ** order(m, a if a % 2 else 2 * a)
    w, b = 1, 0
    for p in prime_factors(a):
        alpha = valuation(p, a)
        w = max(w, -(-valuation(p, base - 1) // alpha))
        b = max(b, -(-max(valuation(p, cr) for cr in c) // alpha))
    return w, b


def histories(m: int, a: int, c: tuple[int, ...], top: int) -> list[set[int]]:
    """Return R_0, ..., R_top as sets of classes."""
    result = [{0}]
    for k in range(top):
        modulus = a ** (k + 1)
        inverse = pow(m, -1, modulus)
        new: set[int] = set()
        for z in result[-1]:
            for cr in c:
                y = inverse * (cr + a * z) % modulus
                while y not in new:
                    new.add(y)
                    y = y * m % modulus
        result.append(new)
    return result


def conductor(m: int, a: int, c: tuple[int, ...]) -> int:
    """Return gamma*."""
    star = 0
    for first in c:
        star = math.gcd(star, (m - 1) * first)
        for second in c:
            star = math.gcd(star, first - second)
    while math.gcd(star, a * m) > 1:
        star //= math.gcd(star, a * m)
    return star


def residue_types(q: int, m: int, a: int, c: tuple[int, ...]) -> list[int]:
    """Label Z/q by the orbits of x/m and (ax+c)/m, for q dividing gamma*."""
    part = Partition(q)
    if q > 1:
        inverse = pow(m, -1, q)
        for x in range(q):
            part.union(x, inverse * x % q)
            part.union(x, inverse * (a * x + c[0]) % q)
    return [part.find(x) for x in range(q)]


def check_shift(chk: Checker, quick: bool) -> None:
    """The shift identity, for sampled maps that need not be positive."""
    rng = random.Random(20261224)
    count = 100 if quick else 500
    failures = nonpositive = 0
    for _ in range(count):
        m = rng.randint(2, 6)
        a = rng.choice([x for x in range(2, 20) if math.gcd(x, m) == 1])
        c = tuple(-a * r + m * rng.randint(-6, 20) for r in range(1, m))
        bound = max(abs(x) for x in c)
        nonpositive += any((a * r + c[r - 1]) // m < 1 for r in range(1, m))
        for _ in range(30):
            i = rng.randint(0, 7)
            s = rng.randrange(m**i)
            seen = set()
            for n in (bound, bound + 1, bound + 17, 5 * bound + 3):
                x, k = m**i * n + s, 0
                low = x
                for _ in range(i):
                    k += x % m != 0
                    x = step(x, m, a, c)
                    low = min(low, x)
                eps = (x - a**k * n) // a**k
                seen.add((k, eps, x - a**k * (n + eps)))
                failures += not (abs(eps) <= bound and k <= i and low >= n - bound)
            failures += len(seen) != 1
    chk.check(
        f'shift identity with |eps| <= max |c_r| on {count} sampled maps',
        failures == 0 and nonpositive > 0,
        f'{failures} failures, {nonpositive} maps not positive',
    )


def check_histories(chk: Checker, quick: bool) -> dict[Map, tuple[int, set[int]]]:
    """The sets R_k; returns the modulus a^e and the final classes mod a^e."""
    cap = 6000 if quick else 60000
    final: dict[Map, tuple[int, set[int]]] = {}
    bad_powers = bad_union = bad_stable = bad_project = bad_image = 0
    for m, a, c in MAPS:
        w, b = levels(m, a, c)
        e = w + b
        top = e + 1
        while a ** (top + 1) <= cap:
            top += 1
        sets = histories(m, a, c, top)
        for k in range(1, top + 1):
            modulus = a**k
            powers = {pow(m, j, modulus) for j in range(order(m, modulus))}
            bad_powers += any(
                u % modulus not in powers for u in range(1, modulus + 1, a**w)
            )
            bad_stable += {m * y % modulus for y in sets[k]} != sets[k]
            bad_project += not {y % a ** (k - 1) for y in sets[k]} <= sets[k - 1]
            for x in range(1, 400):
                if x % m and x % a ** (k - 1) in sets[k - 1]:
                    bad_image += step(x, m, a, c) % modulus not in sets[k]
        for k in range(e, top + 1):
            classes = {y % a**e for y in sets[k]}
            bad_union += len(sets[k]) != len(classes) * a ** (k - e)
        final[m, a, c] = (a**e, {y % a**e for y in sets[top]})
    chk.check('the powers of m fill the classes 1 mod a^w', bad_powers == 0)
    chk.check(
        f'R_k is a union of classes mod a^e for k >= e, {len(MAPS)} maps',
        bad_union == 0,
        f'{bad_union} failures',
    )
    chk.check(
        'R_k is stable under m, projects into R_(k-1) and holds g(x)',
        bad_stable == bad_project == bad_image == 0,
    )
    sets = histories(3, 11, (1, 5), 2)
    chk.check(
        'type (3,11,(1,5)): 5 classes mod 11, but 40 < 55 classes mod 121',
        (len(sets[1]), len(sets[2])) == (5, 40),
    )
    sets = histories(2, 7, (1,), 2)
    chk.check(
        '7x+1: R_1 = {1,2,4} and R_2 is its full preimage mod 49',
        sets[1] == {1, 2, 4} and len(sets[2]) == 21,
    )
    return final


def realize(
    v: int, k: int, m: int, a: int, c: tuple[int, ...], sets: list[set[int]]
) -> tuple[int, int]:
    """Return (L, s) from a history of v, first exponent large."""
    bound = max(abs(x) for x in c)
    least = 1
    while m**least <= bound * k * a ** (k - 1):
        least += 1
    length, value = 0, v
    for i in range(1, k + 1):
        ell = least if i == 1 else 1
        found = None
        while found is None:
            for cr in c:
                num = m**ell * value - cr
                if num % a == 0 and num // a % a ** (k - i) in sets[k - i]:
                    found = num // a
                    break
            else:
                ell += 1
        length += ell
        value = found
    return length, value


def check_realization(chk: Checker, quick: bool) -> None:
    """Every class of R_k is a value of an iterate on a class mod m^L."""
    cap = 130 if quick else 1500
    failures = total = 0
    for m, a, c in MAPS:
        top = 1
        while a ** (top + 1) <= cap:
            top += 1
        sets = histories(m, a, c, top)
        for k in range(1, top + 1):
            for y in sorted(sets[k]):
                v = y or a**k
                length, s = realize(v, k, m, a, c, sets)
                total += 1
                failures += not 1 <= s < 2 * m**length
                for n in (0, 1, 2, 7):
                    x = m**length * n + s
                    for _ in range(length):
                        x = step(x, m, a, c)
                    failures += x != a**k * n + v
    chk.check(
        f'g^L(m^L n+s) = a^k n+v with 1 <= s < 2 m^L, {total} classes',
        failures == 0,
        f'{failures} failures',
    )


def check_periodic(
    chk: Checker, quick: bool, final: dict[Map, tuple[int, set[int]]]
) -> None:
    """Periodicity on the set of the proof gives the residue types."""
    top = 30000 if quick else 120000
    multipliers = (1, 5, 6) if quick else (1, 2, 5, 6, 7, 15, 23)
    cases = bad = nonconstant = 0
    for (m, a, c), (modulus, classes) in final.items():
        if modulus > 300:
            continue
        star = conductor(m, a, c)
        for multiplier in multipliers:
            shift = modulus * multiplier
            part = Partition(top + 1)
            for x in range(1, top + 1):
                y = step(x, m, a, c)
                if y <= top:
                    part.union(x, y)
                if x >= 40 and x + shift <= top and x % modulus in classes:
                    part.union(x, x + shift)
            got = canon([part.find(x) for x in range(1, 61)])
            d = math.gcd(shift, star)
            labels = residue_types(d, m, a, c)
            want = canon([labels[x % d] for x in range(1, 61)])
            cases += 1
            bad += got != want
            nonconstant += len(set(want)) > 1
    chk.check(
        f'periodic on the set of the proof, integers up to {top}: residue '
        f'types mod gcd(M, gamma*) in {cases} cases',
        bad == 0 and nonconstant > 0,
        f'{bad} mismatches, {nonconstant} nonconstant',
    )


def sections(f: Callable[[int], int], base: int, depth: int, window: int) -> list[int]:
    """Count the distinct sections on 1..window up to each level."""
    seen: set[tuple[int, ...]] = set()
    counts = []
    for i in range(depth + 1):
        q = base**i
        for s in range(q):
            seen.add(tuple(f(q * n + s) for n in range(1, window + 1)))
        counts.append(len(seen))
    return counts


def check_examples(chk: Checker, quick: bool) -> None:
    """The set {3 * 2^k}, for 3x+1 and for type (2,3,-11)."""
    top = 10**5 if quick else 10**6

    def member(x: int) -> int:
        return int(x % 3 == 0 and (x // 3) & (x // 3 - 1) == 0)

    fails = [x for x in range(1, top) if member(x) != member(step(x, 2, 3, (1,)))]
    chk.check(
        f'{{3*2^k}} fails f(g(x))=f(x) for 3x+1 only at 3, below {top}', fails == [3]
    )
    fails = [
        x
        for x in range(1, top)
        if (y := step(x, 2, 3, (-11,))) >= 1 and member(x) != member(y)
    ]
    chk.check(
        '{3*2^k} satisfies each relation with g(x) >= 1, type (2,3,-11), '
        f'below {top}',
        fails == [] and step(3, 2, 3, (-11,)) == -1,
    )
    chk.check(
        'the base 2 kernel of {3*2^k} has three members, f, 1_{1} and 0',
        sections(member, 2, 9, 40) == [1, 2] + [3] * 8,
    )
    ternary = sections(member, 3, 5, 200)
    chk.check(
        'its base 3 kernel brings a new member on the window at levels 1 to 5',
        all(x < y for x, y in pairwise(ternary)),
        f'{ternary}',
    )


def basin_label(d: int) -> Callable[[int], int]:
    """Return x -> least element of the cycle that x reaches under 3x+d."""
    known: dict[int, int] = {}

    def label(x: int) -> int:
        path = []
        seen: set[int] = set()
        while x not in known and x not in seen:
            seen.add(x)
            path.append(x)
            x = step(x, 2, 3, (d,))
        if x in known:
            value = known[x]
        else:
            value = min(path[path.index(x) :])
        for y in path:
            known[y] = value
        return value

    return label


def check_kernels(chk: Checker, quick: bool) -> None:
    """Few sections for type functions, new ones at each level for basins."""
    for m, a, c in MAPS:
        star = conductor(m, a, c)
        if star == 1:
            continue
        labels = residue_types(star, m, a, c)

        def kind(x: int, table: tuple[int, ...] = tuple(labels)) -> int:
            return table[x % len(table)]

        for base in (m, a):
            depth = 1
            while base ** (depth + 1) <= 1000:
                depth += 1
            counts = sections(kind, base, depth, 2 * star)
            chk.check(
                f'type {(m, a, c)}: the residue types have {counts[-1]} sections in '
                f'base {base}, at most gamma* = {star}',
                counts[-1] <= star,
            )
    chk.check(
        'the cycles of 3x-1 and 3x+5 met by starts up to 400 are the known ones',
        {basin_label(-1)(x) for x in range(1, 401)} == {1, 5, 17}
        and {basin_label(5)(x) for x in range(1, 401)} == {1, 5, 19, 23, 187, 347},
    )
    deep2, deep3 = (6, 4) if quick else (9, 6)
    for d, basins in ((-1, (1, 5, 17)), (5, (1, 19, 23))):
        reached = basin_label(d)
        for least in basins:

            def inside(
                x: int,
                label: Callable[[int], int] = reached,
                target: int = least,
            ) -> int:
                return int(label(x) == target)

            for base, depth in ((2, deep2), (3, deep3)):
                counts = sections(inside, base, depth, 60)
                chk.check(
                    f'3x{d:+d}, basin of {least}: levels 1 to {depth} of the base '
                    f'{base} kernel each bring a new section',
                    all(x < y for x, y in pairwise(counts)),
                    f'{counts}',
                )


def main() -> int:
    """Run every check."""
    args = evidence_parser(__doc__ or 'Check finite-kernel rigidity.').parse_args()
    chk = Checker()
    chk.check(
        'every map of the list has type (m,a,c) and is positive',
        all(
            math.gcd(m, a) == 1
            and len(c) == m - 1
            and all((a * r + c[r - 1]) % m == 0 for r in range(1, m))
            and all(a * r + c[r - 1] >= m for r in range(1, m))
            for m, a, c in MAPS
        ),
    )
    check_shift(chk, args.quick)
    final = check_histories(chk, args.quick)
    check_realization(chk, args.quick)
    check_periodic(chk, args.quick, final)
    check_examples(chk, args.quick)
    check_kernels(chk, args.quick)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
