"""Check exact steps and constants behind the law of permanent classes.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14720_permanent_classes_of_a_finite_family_on_the_integers/evidence/main.py
Allow three minutes. With --quick the run takes about half a minute.

A map (a, b) is x -> 3^a x + b and its adjusted count at date t is a plus
the number of odd sites before t. Two maps are in one permanent class at
n when their sites and adjusted counts agree at some date.

Exact checks, with integers and fractions only:

- the rule for adding a multiple of 2^p to a start, and that agreement
  of two affine starts at date m is read on the residue modulo 2^m;
- the identity for the intercepts of the rows 3^e u + floor(3^e phi);
- the restart of a family at a date T from each residue modulo 2^T;
- for v, 3v+1, 9v+4 the middle map joins a neighbour at date one, so
  only three partitions occur;
- for 3x+5 the translates n, n+1, n+2 never agree, by a residue
  modulo 5 that the paths keep;
- the reflection identity for three walkers, the moment identity for a
  squared Vandermonde product, the first site of entry into [1, R] and
  the map from the labels of a set to the labels of a subset.

Checks of the constant, by quadrature for two classes and by a seeded
sample for three: the mean of |V(Z)| S(aZ) over the mean of |V(Z)| is
(a^2/(1+a^2))^(p/2), where V is the Vandermonde product, Z is a
standard normal vector and S is the probability that Brownian motions
from the given points do not meet by time one.

Seeded samples on integers, each orbit followed exactly to the cycle
through 1: the frequency of three permanent classes among n in
[2^b, 2^(b+1)) against the frequency of three classes on fair digits
at the date nearest b/gamma, gamma = 1 - (log_2 3)/2, for the families
n, n+1, n+2 and n, 3n+1, 3n+2. The checks ask for a ratio between
17/20 and 6/5. They also ask that the fair frequency at date b is more
than 17/10 times the integer frequency, and compare the first sites of
entry into [1, 64] of the three classes with independent draws. These
heights are far from the limit and the samples prove nothing.
"""

from __future__ import annotations

import math
import random
from collections.abc import Sequence
from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser

Map = tuple[int, int]

GAMMA = 1 - math.log2(3) / 2
TRANSLATES: tuple[Map, ...] = ((0, 0), (0, 1), (0, 2))
MIXED: tuple[Map, ...] = ((0, 0), (1, 1), (1, 2))
CHAIN: tuple[Map, ...] = ((0, 0), (1, 1), (2, 4))
FIVE: tuple[Map, ...] = ((0, 0), (0, 1), (0, 3), (1, 2), (1, -1))
SINGLE = (0, 1, 2)
LAND = 64
LOW = 48


def step(x: int, c: int = 1) -> int:
    """Apply the shortcut map of 3x + c to any integer."""
    return x // 2 if x % 2 == 0 else (3 * x + c) // 2


def state(x: int, a: int, m: int, c: int = 1) -> tuple[int, int]:
    """Return the site and the adjusted count of the start x at date m."""
    for _ in range(m):
        a += x % 2
        x = step(x, c)
    return x, a


def pattern(keys: Sequence[object]) -> tuple[int, ...]:
    """Number the classes of equal keys in order of first appearance."""
    index: dict[object, int] = {}
    return tuple(index.setdefault(key, len(index)) for key in keys)


def check_translation(chk: Checker) -> None:
    """Check the translation rule and the residue rule for agreement."""
    rng = random.Random(1)
    ok = True
    for _ in range(4000):
        p = rng.randrange(0, 40)
        x = rng.randrange(-(10**9), 10**9)
        h = rng.randrange(-(10**6), 10**6)
        site, count = state(x, 0, p)
        ok &= state(x + (h << p), 0, p) == (site + 3**count * h, count)
    chk.check('T^p(x + 2^p h) = T^p x + 3^J h with the same count J', ok)
    ok = True
    for _ in range(4000):
        m = rng.randrange(1, 30)
        d = rng.randrange(0, 6)
        shift = rng.randrange(-(10**4), 10**4)
        x = rng.randrange(1, 10**8)
        h = rng.randrange(1, 10**5)
        first = state(x, 0, m) == state(3**d * x + shift, d, m)
        lifted = x + (h << m)
        second = state(lifted, 0, m) == state(3**d * lifted + shift, d, m)
        ok &= first == second
    chk.check('agreement of x and 3^d x + I at date m depends on x mod 2^m', ok)


def check_intercepts(chk: Checker) -> None:
    """Check the intercepts of the rows 3^e u + floor(3^e phi)."""
    ok = True
    for den in (7, 64, 1000, 6561):
        for num in range(0, den, max(1, den // 97)):
            floors = [(3**e * num) // den for e in range(9)]
            for e_low in range(9):
                frac = (3**e_low * num) % den
                for e_high in range(e_low, 9):
                    d = e_high - e_low
                    gap = floors[e_high] - 3**d * floors[e_low]
                    ok &= gap == (3**d * frac) // den and 0 <= gap < 3**d
    chk.check('floor(3^k phi) - 3^d floor(3^i phi) = floor(3^d {3^i phi}) < 3^d', ok)
    ok = True
    for y in (0, 5, 12345):
        for num in range(0, 64, 5):
            for g in range(7):
                ok &= (3**g * (64 * y + num)) // 64 == 3**g * y + (3**g * num) // 64
    chk.check('floor(3^g (y + phi)) = 3^g y + floor(3^g phi) for integer y', ok)


def check_restart(chk: Checker, date: int, later: int) -> None:
    """Check the restart of a family from every residue modulo 2^date."""
    affine = True
    same = True
    for r in range(1 << date):
        at_date = [state(3**a * r + b, a, date) for a, b in FIVE]
        blocks: dict[tuple[int, int], Map] = {}
        for key, map_ in zip(at_date, FIVE, strict=True):
            blocks.setdefault(key, map_)
        chosen = sorted(blocks.items(), key=lambda item: (item[0][1], item[0][0]))
        base_site, base_count = chosen[0][0]
        for h in (3, 1000, 123456789):
            n = r + (h << date)
            y = base_site + 3**base_count * h
            old = []
            new = []
            for (site, count), (a, b) in chosen:
                affine &= state(3**a * n + b, a, date) == (site + 3**count * h, count)
                g = count - base_count
                shift = site - 3**g * base_site
                affine &= site + 3**count * h == 3**g * y + shift
                old.append(state(3**a * n + b, a, date + later))
                new.append(state(3**g * y + shift, g, later))
            same &= pattern(old) == pattern(new)
    chk.check(f'at date {date} the sites are c + 3^P h = 3^g y + I', affine)
    chk.check(f'the restarted tracks give the partition at date {date + later}', same)


def check_chain(chk: Checker, date: int) -> None:
    """Check that v, 3v+1, 9v+4 never has its middle map alone."""
    first = True
    seen = set()
    lift = 1 << 40
    for u in range(1 << date):
        v = u + (lift << date)
        one = [state(3**a * v + b, a, 1) for a, b in CHAIN]
        first &= one[1] in (one[0], one[2])
        seen.add(pattern([state(3**a * v + b, a, date) for a, b in CHAIN]))
    chk.check('3v+1 agrees with v or with 9v+4 at date one', first)
    allowed = {(0, 0, 0), (0, 0, 1), (0, 1, 1)}
    chk.check(
        f'only three partitions of v, 3v+1, 9v+4 occur at date {date}',
        seen <= allowed,
        str(seen),
    )


def check_offset_five(chk: Checker, count: int, dates: int) -> None:
    """Check that translates never agree under the shortcut map of 3x+5."""
    kept = True
    apart = True
    for n in range(1 << 20, (1 << 20) + count):
        tracks = [(n + i, 0) for i in range(3)]
        for t in range(1, dates + 1):
            tracks = [(step(x, 5), j + x % 2) for x, j in tracks]
            for i, (x, j) in enumerate(tracks):
                kept &= (pow(2, t, 5) * x - pow(3, j, 5) * (n + i)) % 5 == 0
            apart &= len(set(tracks)) == 3
    chk.check('for 3x+5 the paths keep 2^t T^t x = 3^J x modulo 5', kept)
    chk.check(
        f'for 3x+5 the starts n, n+1, n+2 never agree through date {dates}', apart
    )


def sign_vandermonde(y: Sequence[int]) -> int:
    """Return the sign of the product of y_k - y_i over i < k."""
    value = 1
    for k in range(len(y)):
        for i in range(k):
            value *= y[k] - y[i]
    return (value > 0) - (value < 0)


def check_reflection(chk: Checker, steps: int) -> None:
    """Check the reflection identity for three simple random walks."""
    ok = True
    moves = list(product((-1, 1), repeat=3))
    for start in ((0, 2, 4), (0, 2, 8), (0, 6, 8), (0, 4, 10)):
        free = {start: 1}
        alive = {start: 1}
        for _ in range(steps):
            next_free: dict[tuple[int, ...], int] = {}
            next_alive: dict[tuple[int, ...], int] = {}
            for pos, ways in free.items():
                for move in moves:
                    new = tuple(x + e for x, e in zip(pos, move, strict=True))
                    next_free[new] = next_free.get(new, 0) + ways
            for pos, ways in alive.items():
                for move in moves:
                    new = tuple(x + e for x, e in zip(pos, move, strict=True))
                    if new[0] < new[1] < new[2]:
                        next_alive[new] = next_alive.get(new, 0) + ways
            free, alive = next_free, next_alive
            signed = sum(ways * sign_vandermonde(pos) for pos, ways in free.items())
            ok &= signed == sum(alive.values())
    chk.check(
        f'walks with no meeting through date {steps} are counted by the signed sum', ok
    )


def check_moments(chk: Checker) -> None:
    """Check the moment determinant of a squared Vandermonde product."""
    values = (0, 1, 3, 7)
    probs = (Fraction(1, 2), Fraction(1, 4), Fraction(1, 8), Fraction(1, 8))
    mean = Fraction(0)
    for picks in product(range(4), repeat=3):
        weight = probs[picks[0]] * probs[picks[1]] * probs[picks[2]]
        v = [values[i] for i in picks]
        mean += weight * ((v[1] - v[0]) * (v[2] - v[0]) * (v[2] - v[1])) ** 2
    m = [
        sum(p * Fraction(x) ** k for x, p in zip(values, probs, strict=True))
        for k in range(5)
    ]
    det = (
        m[0] * (m[2] * m[4] - m[3] * m[3])
        - m[1] * (m[1] * m[4] - m[3] * m[2])
        + m[2] * (m[1] * m[3] - m[2] * m[2])
    )
    chk.check(
        'mean squared Vandermonde of three draws is 3! det(m_(a+b))', mean == 6 * det
    )


def first_site(x: int, bound: frozenset[int]) -> int:
    """Return the first site of the orbit of x in the given set."""
    while x not in bound:
        x = step(x)
    return x


def check_labels(chk: Checker, top: int) -> None:
    """Check the site of entry and the map between labels of two sets."""
    big = frozenset(range(1, 33))
    small = frozenset((1, 5, 16))
    entry = True
    image: dict[int, int] = {}
    single = True
    for x in range(1, top):
        site = first_site(x, big)
        if x > 32:
            entry &= 16 < site <= 32
        sub = first_site(x, small)
        single &= image.setdefault(site, sub) == sub
    chk.check('a first entry into [1, 32] from above is at a site above 16', entry)
    chk.check(
        'the first site in {1, 5, 16} is a function of the first site in [1, 32]',
        single,
    )


def check_constants(chk: Checker, samples: int) -> None:
    """Check the constant of the last window for two and three classes."""
    cells = 40000
    width = 40 / cells
    for a in (Fraction(1, 3), Fraction(1), Fraction(5, 2)):
        top = 0.0
        bottom = 0.0
        for i in range(cells + 1):
            weight = 1 if i in (0, cells) else (4 if i % 2 else 2)
            d = i * width
            density = d * math.exp(-d * d / 4)
            top += weight * density * math.erf(float(a) * d / 2)
            bottom += weight * density
        target = float(a) / math.sqrt(1 + float(a) ** 2)
        chk.check(
            f'two classes, a = {a}: the ratio is a/sqrt(1+a^2)',
            abs(top / bottom - target) < 1e-9,
        )
    bottom *= width / 3 / math.sqrt(math.pi)
    chk.check(
        'E|Z_1 - Z_2| = 2/sqrt(pi), so c_2 = 1/sqrt(pi)',
        abs(bottom - 2 / math.sqrt(math.pi)) < 1e-9,
    )
    rng = random.Random(20261226)
    for a in (Fraction(1, 2), Fraction(1)):
        signed = 0.0
        total = 0.0
        for _ in range(samples):
            z = [rng.gauss(0, 1) for _ in range(3)]
            y = [float(a) * v + rng.gauss(0, 1) for v in z]
            w = (z[1] - z[0]) * (z[2] - z[0]) * (z[2] - z[1])
            s = (y[1] - y[0]) * (y[2] - y[0]) * (y[2] - y[1])
            signed += w if s > 0 else -w
            total += abs(w)
        target = (float(a) ** 2 / (1 + float(a) ** 2)) ** 1.5
        print(
            f'  three classes, a = {a}: sample ratio {signed / total:.4f}, formula {target:.4f}'
        )
        chk.check(
            f'three classes, a = {a}: the sample ratio is within 1/50 of the formula',
            abs(signed / total - target) < 0.02,
        )
        chk.check(
            f'three classes, a = {a}: the sample mean of |V(Z)| is within 3/100 of 3/sqrt(pi)',
            abs(total / samples - 3 / math.sqrt(math.pi)) < 0.03,
        )


def descend(x: int) -> tuple[int, int, int] | None:
    """Follow x to the site 1 and return its date, odd count and entry site."""
    t = 0
    j = 0
    limit = 400 * x.bit_length() + 4000
    while x > LAND:
        if x & 1:
            x = (3 * x + 1) >> 1
            t += 1
            j += 1
        else:
            zeros = (x & -x).bit_length() - 1
            if x >> zeros > LAND:
                x >>= zeros
                t += zeros
            else:
                while x > LAND and not x & 1:
                    x >>= 1
                    t += 1
        if t > limit:
            return None
    entry = x
    while x != 1:
        j += x & 1
        x = step(x)
        t += 1
    return t, j, entry


def permanent(
    maps: Sequence[Map], n: int
) -> tuple[tuple[int, ...], tuple[int, ...]] | None:
    """Return the partition into permanent classes and the entry sites."""
    runs = [descend(3**a * n + b) for a, b in maps]
    if any(run is None for run in runs):
        return None
    done = [run for run in runs if run is not None]
    last = max(t for t, _, _ in done)
    keys = []
    for (a, _), (t, j, _) in zip(maps, done, strict=True):
        extra = last - t
        keys.append((1 + extra % 2, a + j + (extra + 1) // 2))
    return pattern(keys), tuple(entry for _, _, entry in done)


def fair_classes(maps: Sequence[Map], u: int, m: int) -> tuple[int, ...]:
    """Return the partition of the family at date m on the digits of u."""
    keys = []
    for a, b in maps:
        x = 3**a * u + b
        for _ in range(m):
            if x & 1:
                x = (3 * x + 1) >> 1
                a += 1
            else:
                x >>= 1
        keys.append((x, a))
    return pattern(keys)


def check_samples(
    chk: Checker, name: str, maps: Sequence[Map], heights: Sequence[int], samples: int
) -> None:
    """Compare seeded integer samples with fair digits at two dates."""
    for b in heights:
        rng = random.Random(20261226 + b)
        m = round(b / GAMMA)
        reached = True
        on_integers = 0
        low_first = 0
        entries = []
        for _ in range(samples):
            found = permanent(maps, rng.getrandbits(b) | (1 << b))
            if found is None:
                reached = False
                continue
            low_first += found[1][0] <= LOW
            if found[0] == SINGLE:
                on_integers += 1
                entries.append(tuple(site <= LOW for site in found[1]))
        at_matching = 0
        at_height = 0
        for _ in range(samples):
            u = rng.getrandbits(m + 64) | (1 << (m + 64))
            at_matching += fair_classes(maps, u, m) == SINGLE
        for _ in range(samples):
            u = rng.getrandbits(b + 64) | (1 << (b + 64))
            at_height += fair_classes(maps, u, b) == SINGLE
        scale = b**1.5 / samples
        print(
            f'  {name}, b = {b}, {samples} samples: three classes on integers {on_integers},'
            f' on fair digits at date {m}: {at_matching}, at date {b}: {at_height};'
            f' b^(3/2) times frequency {on_integers * scale:.1f} and {at_matching * scale:.1f}'
        )
        chk.check(f'{name}, b = {b}: every sampled orbit reaches 1', reached)
        ratio = on_integers / max(at_matching, 1)
        chk.check(
            f'{name}, b = {b}: integers against date b/gamma, ratio in [17/20, 6/5]',
            0.85 <= ratio <= 1.2,
            f'{ratio:.3f}',
        )
        chk.check(
            f'{name}, b = {b}: date b gives more than 17/10 of the integer count',
            at_height > 1.7 * on_integers,
        )
        q = low_first / samples
        pairs = sum(e[i] and e[k] for e in entries for i, k in ((0, 1), (0, 2), (1, 2)))
        triples = sum(all(e) for e in entries)
        expect_pairs = 3 * q * q * len(entries)
        expect_triples = q**3 * len(entries)
        print(
            f'    entry sites at most {LOW}: marginal {q:.3f}; on three classes, pairs {pairs}'
            f' against {expect_pairs:.1f}, triples {triples} against {expect_triples:.1f}'
        )
        chk.check(
            f'{name}, b = {b}: entry sites of two classes, within 4 sqrt of the product count',
            abs(pairs - expect_pairs) <= 4 * math.sqrt(expect_pairs),
        )
        chk.check(
            f'{name}, b = {b}: entry sites of three classes, within 4 sqrt of the product count',
            abs(triples - expect_triples) <= 4 * math.sqrt(expect_triples),
        )


def main() -> int:
    """Run all checks."""
    args = evidence_parser(
        __doc__ or 'Check the law of permanent classes.'
    ).parse_args()
    chk = Checker()
    check_translation(chk)
    check_intercepts(chk)
    check_restart(chk, 5 if args.quick else 7, 12)
    check_chain(chk, 10 if args.quick else 13)
    check_offset_five(chk, 300 if args.quick else 2000, 300)
    check_reflection(chk, 8 if args.quick else 12)
    check_moments(chk)
    check_labels(chk, 5000 if args.quick else 50000)
    check_constants(chk, 200000)
    heights = (48, 96) if args.quick else (48, 96, 160)
    samples = 20000 if args.quick else 40000
    check_samples(chk, 'n, n+1, n+2', TRANSLATES, heights, samples)
    check_samples(chk, 'n, 3n+1, 3n+2', MIXED, heights, samples)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
