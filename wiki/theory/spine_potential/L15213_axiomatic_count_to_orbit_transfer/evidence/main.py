#!/usr/bin/env python3
"""Checks for L15213 (the transfer from a count of cores to an orbit statement).

Clause (a) is asymptotic: it speaks of upper exponents. The program checks the
finite steps of its proof, in integers and fractions only, on the odd maps
3x + 1, 3x - 1 and 5x + 1 and on a model system on the positive integers in
which every slope below 10 fails.

Checks:

1. The axioms (G), (Br) and (M) with the stated constants, on every element of
   the target set below a bound; and, below a twentieth of that bound, that at
   most one parent returns to itself within 200 steps.
2. The lemma of the earliest maximum, on every short word of charges 0, 1/2, 1.
3. For 3x + 1: the counts O_t and N_t of L13523 against the score of a list,
   at every time before the first repeat; the two forms of "no repeat"; and
   the test 16 G <= 7 j.
4. The construction of the proof in the model system, with the predecessors
   found by a search up to 8 times the size bound, with roots that move down
   zero, one and two times, and with K, C and mu as in the proof. Each start is
   tested against the definition of the count. As controls, a charged path that
   is too long breaks the margin, and a side branch through a periodic parent is
   rejected.
5. The same construction on planted lists of the three odd maps, with sampled
   predecessor families.
6. The exact core count of 3x + 1 on small shells: it does not increase with
   A, eps or L, and it is at least 2^(h - 1 - ceil(L h)) for L < 1.
7. The number of targets in the double count, and the constants of clause (b).

Run from the repository root:

    uv run --no-sync python wiki/theory/spine_potential/\
L15213_axiomatic_count_to_orbit_transfer/evidence/main.py
"""

from __future__ import annotations

import itertools
import sys
from collections.abc import Callable, Iterable
from dataclasses import dataclass, replace
from fractions import Fraction as F
from heapq import heappop, heappush
from math import ceil, floor

from tools import Checker, evidence_parser


@dataclass
class System:
    """A map with a charge, its target set and the constants of the axioms."""

    name: str
    step: Callable[[int], int]
    # twice the charge, an integer in every system used here
    twice: Callable[[int], int]
    target: Callable[[int], bool]
    # every x with S(x) = u and x < bound
    below: Callable[[int, int], list[int]]
    constants: tuple[int, int, int]
    odd: bool = True


@dataclass
class Setting:
    """The parameters of the count and of the construction."""

    core: F
    margin: F
    horizon: F
    tau: F
    eta: F
    slope: F
    clock: F
    floor_y: int = 15

    @property
    def mu(self) -> F:
        """Return 1 - A/a - eps."""
        return 1 - self.core / self.slope - self.margin


def odd_map(m: int, d: int, constants: tuple[int, int, int]) -> System:
    """Return the map x -> odd part of m x + d on the odd positive integers."""

    def step(x: int) -> int:
        z = m * x + d
        return z // (z & -z)

    def twice(x: int) -> int:
        return 2 if (m * x + d) % 4 == 0 else 0

    def below(u: int, bound: int) -> list[int]:
        found, z = [], 2 * u
        while z < m * bound + d:
            if (z - d) % m == 0 and z > d and (z - d) // m < bound:
                found.append((z - d) // m)
            z *= 2
        return found

    sign = '+' if d > 0 else '-'
    return System(
        f'{m}x {sign} {abs(d)}', step, twice, lambda u: u % m != 0, below, constants
    )


def model(base: int, ladders: Iterable[list[int]] = ()) -> System:
    """Return the model system, with finite ladders that climb.

    The chain is base, base + 4, ... with base = 2 mod 4 and at least 6, and
    moves up by 4. Every other x goes to floor(x/4), or to 1 for x < 4. A ladder
    is a finite list of multiples of 4 that is climbed from its first to its last
    element.
    """
    up = {a: b for ladder in ladders for a, b in itertools.pairwise(ladder)}
    down = {b: a for a, b in up.items()}

    def chain(x: int) -> bool:
        return x >= base and x % 4 == 2

    def step(x: int) -> int:
        if chain(x):
            return x + 4
        return up.get(x, max(x // 4, 1))

    def twice(x: int) -> int:
        # one chain element in ten is charged, the others are free
        if chain(x):
            return 2 if x % 40 == 2 else 0
        return x % 3

    def below(u: int, bound: int) -> list[int]:
        found = [x for x in range(4 * u, 4 * u + 4) if not chain(x) and x not in up]
        if u == 1:
            found += [1, 2, 3]
        if chain(u) and u > base:
            found.append(u - 4)
        if u in down:
            found.append(down[u])
        return [x for x in found if x < bound]

    return System('model', step, twice, lambda _: True, below, (1, 2, 7), odd=False)


def orbit(system: System, x: int, count: int) -> list[int]:
    """Return the first count terms of the orbit of x."""
    terms = []
    for _ in range(count):
        terms.append(x)
        x = system.step(x)
    return terms


def returns(system: System, x: int, limit: int = 200) -> bool:
    """Decide whether the orbit of x returns to x within a number of steps."""
    z = x
    for _ in range(limit):
        z = system.step(z)
        if z == x:
            return True
    return False


def is_counted(
    system: System, terms: list[int], bits: int, setting: Setting
) -> dict[str, bool]:
    """Test a list against each condition in the definition of the count."""
    j = len(terms)
    # scores in the unit 1/(2 q) for the core slope p/q, from the last term back
    p, unit = setting.core.numerator, 2 * setting.core.denominator
    score = low = unit
    for x in reversed(terms[:-1]):
        score += unit - p * system.twice(x)
        low = min(low, score)
    bar = 1 << floor(setting.tau * bits)
    return {
        'distinct': len(set(terms)) == j,
        'passes': low > 0,
        'margin': score >= setting.margin * j * unit,
        'length': j >= setting.horizon * bits,
        'floor': min(terms) >= bar,
    }


def bounded_parents(system: System, u: int) -> list[int]:
    """Return the parents of u in the target set that (Br) speaks of."""
    most = u.bit_length() + system.constants[1]
    return [
        p
        for p in system.below(u, 1 << most)
        if p >= u and p.bit_length() <= most and system.target(p)
    ]


def check_axioms(checker: Checker, systems: list[System], top: int) -> None:
    """Check (G), (Br) and (M) on every small element."""
    for system in systems:
        c1, _, c3 = system.constants
        stride = 2 if system.odd else 1
        growth, branch, few, cycle, listed = True, True, True, True, True
        for x in range(1, top, stride):
            y = system.step(x)
            growth &= y.bit_length() <= x.bit_length() + c1 and system.target(y)
            listed &= x in system.below(y, x + 1)
        for u in range(1, top, stride):
            if not system.target(u):
                continue
            pair = bounded_parents(system, u)
            branch &= len(set(pair)) >= 2
            branch &= all(system.step(p) == u for p in pair)
            if u < top // 20:
                cycle &= sum(returns(system, p) for p in set(pair)) <= 1
            for h in (1, 2, 3, 5, 8, 13, 21, 34):
                few &= len(system.below(u, 1 << h)) <= c3 * h
        checker.check(f'{system.name}: (G) and the target set, below {top}', growth)
        checker.check(f'{system.name}: the list of parents misses none', listed)
        checker.check(f'{system.name}: (Br) below {top}', branch)
        checker.check(f'{system.name}: (M) below {top}', few)
        checker.check(
            f'{system.name}: no two bounded parents return within 200 steps, '
            f'below {top // 20}',
            cycle,
        )


def check_maximum(checker: Checker, size: int) -> None:
    """Check the lemma of the earliest maximum on every word of charges."""
    good, used = True, 0
    for slope in (F(1, 2), F(9, 4), F(16, 7), F(5)):
        for word in itertools.product((F(0), F(1, 2), F(1)), repeat=size):
            total = [F(0), *itertools.accumulate(word)]
            # total[j - 1] is the inner charge of the first j terms
            f = [F(0)] + [j - slope * total[j - 1] for j in range(1, size + 1)]
            best = f.index(max(f))
            if best == 0:
                continue
            used += 1
            good &= all(
                best - i > slope * (total[best - 1] - total[i]) for i in range(best)
            )
    checker.check(f'the earliest maximum passes, words of {size} charges', good)
    checker.check('the lemma is not vacuous there', used > 0)


def check_dictionary(checker: Checker, top: int) -> None:
    """Check the counts of L13523 against scores of lists for 3x + 1."""
    counts, states = True, True
    for n in range(1, top):
        seen, x, odd, runs, inside = set(), n, 0, 0, False
        terms: list[int] = []
        # all times t up to the first repeat, with the state x consumed at t
        while x not in seen:
            seen.add(x)
            if x % 2:
                runs += not inside
                odd += 1
                terms.append(x)
            inside = x % 2 == 1
            x = (3 * x + 1) // 2 if x % 2 else x // 2
            gaps = sum((3 * z + 1) % 4 == 0 for z in terms[:-1])
            # O_t - a N_t is the score less a, for every a
            counts &= odd == len(terms) and runs == (1 + gaps if terms else 0)
        counts &= not terms or terms[0] <= n
        if n % 2:
            # distinct odd terms are the same as no repeat among the states
            z, odd_terms, all_states = n, [], []
            for _ in range(3 * len(terms) + 40):
                all_states.append(z)
                if z % 2:
                    odd_terms.append(z)
                    states &= (len(set(odd_terms)) == len(odd_terms)) == (
                        len(set(all_states)) == len(all_states)
                    )
                z = (3 * z + 1) // 2 if z % 2 else z // 2
    checker.check(f'O_t - a N_t = score - a at every t <= rho(n), n < {top}', counts)
    checker.check('distinct odd terms: the same as no repeated state', states)
    checker.check(
        'j - (9/4) G >= j/64 exactly when 16 G <= 7 j',
        all(
            (j - F(9, 4) * g >= F(j, 64)) == (16 * g <= 7 * j)
            for j in range(1, 150)
            for g in range(j)
        ),
    )


def branch(
    system: System, y: int, floor_y: int
) -> tuple[int, list[int], int, list[int]]:
    """Return t_0, the members of the side branch, r and those no x <= Y meets."""
    r = floor_y.bit_length()
    t = next(p for p in bounded_parents(system, y) if not returns(system, p))
    level = [t]
    for _ in range(r):
        level = [p for u in level for p in bounded_parents(system, u)[:2]]
    members, met = set(level), set()
    for x in range(1, floor_y + 1, 2 if system.odd else 1):
        seen, z = set(), x
        while z not in seen and z <= max(level):
            seen.add(z)
            z = system.step(z)
        met |= seen & members
    return t, level, r, [v for v in level if v not in met]


def low_path(
    system: System, v: int, size: int, arcs: int, most: int, limit: F
) -> list[int] | None:
    """Return a path to v from an element of at most limit bits, if one is met.

    The search visits the same tree as family, its smallest elements first.
    """
    heap = [(v, [v])]
    for _ in range(most):
        if not heap:
            break
        x, path = heappop(heap)
        if x.bit_length() <= limit and system.target(x):
            return path
        if len(path) <= arcs:
            for p in system.below(x, 1 << (size + 3)):
                if p != x:
                    heappush(heap, (p, [p, *path]))
    return None


def family(
    system: System, v: int, size: int, arcs: int, most: int
) -> dict[int, list[int]]:
    """Return starts below 2^size with their paths to v, shortened as in the proof.

    The search goes up the parents of v below 2^(size + 3), at most arcs steps
    and at most the given number of nodes in one level.
    """
    found: dict[int, list[int]] = {}
    level = [[v]]
    for _ in range(arcs + 1):
        for path in level:
            if path[0] < 1 << size:
                kept = path if system.target(path[0]) else path[1:]
                found[kept[0]] = kept
        level = [
            [p, *path]
            for path in level
            for p in system.below(path[0], 1 << (size + 3))
            if p != path[0]
        ][:most]
    return found


@dataclass
class Outcome:
    """What one run of the construction showed."""

    roots: int
    starts: int
    good: bool
    short: bool
    shells: bool
    tests: dict[str, bool]


def construct(
    system: System,
    listed: list[int],
    setting: Setting,
    arcs: int | None = None,
    most: int = 10**6,
) -> Outcome:
    """Run sections 3 to 5 of the proof from a list whose head is in the target set."""
    c1 = system.constants[0]
    y, j, end = listed[0], len(listed), listed[-1]
    t, level, r, free = branch(system, y, setting.floor_y)
    good = len(set(level)) == 2**r > setting.floor_y and bool(free)
    good &= system.step(t) == y
    v0 = free[0]
    good &= v0.bit_length() <= y.bit_length() + system.constants[1] * (r + 1)
    v, before, roots, short = v0, orbit(system, v0, r + 1), 1, True
    while True:
        # before holds the terms from the root v to t_0
        stretch = before + listed
        limit = setting.eta * v.bit_length()
        good &= before[-1] == t and v > setting.floor_y and system.target(v)
        good &= all(z.bit_length() > limit for z in stretch)
        size = floor(setting.eta * v.bit_length() / setting.tau)
        clock = floor(setting.clock * (size - c1)) if arcs is None else arcs
        path = low_path(system, v, size - c1, clock, 20 * most, limit)
        if path is None:
            break
        # the path starts at its least term, since the search stops there
        before = path[:-1] + before
        v, roots = path[0], roots + 1
    paths = family(system, v, size - c1, clock, most)
    tests = dict.fromkeys(('distinct', 'passes', 'margin', 'length', 'floor'), True)
    shells: dict[int, int] = {}
    for x, path in paths.items():
        head = path[:-1] + before
        p = len(head)
        terms = orbit(system, x, p + j)
        good &= terms[p] == y and terms[-1] == end and terms[:p] == head
        # the inequality mu j >= (A + 1) p of the proof
        short &= setting.mu * j >= (setting.core + 1) * p
        good &= setting.floor_y < x < 1 << size
        shells[x.bit_length()] = shells.get(x.bit_length(), 0) + 1
        for key, value in is_counted(system, terms, x.bit_length(), setting).items():
            tests[key] &= value
    return Outcome(
        roots,
        len(paths),
        good,
        short,
        max(shells.values()) * size >= len(paths),
        tests,
    )


def report(checker: Checker, name: str, out: Outcome, roots: int, least: int) -> None:
    """Record the checks of one run of the construction."""
    checker.check(f'{name}: the branch, the roots and the paths', out.good)
    checker.check(f'{name}: {roots} root(s) met', out.roots == roots)
    checker.check(f'{name}: at least {least} starts', out.starts >= least)
    checker.check(f'{name}: mu j >= (A + 1) p for every start', out.short)
    checker.check(f'{name}: one shell has its share', out.shells)
    for key, value in out.tests.items():
        checker.check(f'{name}: every start has the property "{key}"', value)


def passing_prefix(system: System, y: int, count: int, slope: F) -> list[int]:
    """Return the prefix at the earliest maximum of the score of a list."""
    terms = orbit(system, y, count)
    p, unit = slope.numerator, 2 * slope.denominator
    best = where = charge = 0
    for j in range(1, count + 1):
        value = unit * j - p * charge
        if value > best:
            best, where = value, j
        charge += system.twice(terms[j - 1])
    return terms[:where]


def climb(low_bits: int, odd: int, top: int) -> list[int]:
    """Return a ladder from an integer of low_bits bits up to top.

    Below the top it has the terms odd 2^k, with one bit more at each step.
    """
    shift = low_bits - odd.bit_length()
    steps = top.bit_length() - low_bits
    return [odd << (shift + i) for i in range(steps)] + [top]


def check_model(checker: Checker, bits: int, least: tuple[int, int, int]) -> None:
    """Run the construction in the model with no, one and two ladders."""
    setting = Setting(
        core=F(9, 4),
        margin=F(1, 64),
        horizon=F(16),
        tau=F(1, 2),
        eta=F(3, 5),
        slope=F(9),
        clock=F(1),
    )
    tau, eta, d = setting.tau, setting.eta, setting.clock
    big_c = 2 * d / tau + 2 * d * eta / (tau * (1 - eta)) + 1
    big_k = max(
        (setting.core + 1) * big_c / setting.mu, 2 * setting.horizon / tau, F(1)
    )
    y = (1 << (bits - 1)) + 6
    y += (2 - y) % 4
    base = y - 400
    plain = model(base)
    listed = passing_prefix(plain, y, 12 * ceil(big_k * bits), setting.slope)
    checker.check(
        'model: the list passes at 9 and has K b(y) terms',
        is_counted(plain, listed, bits, replace(setting, core=setting.slope))['passes']
        and len(listed) >= big_k * bits,
    )
    # K b(y) terms are enough, so the list is cut at the least length that passes
    need = ceil(big_k * bits)
    while not is_counted(
        plain, listed[:need], bits, replace(setting, core=setting.slope)
    )['passes']:
        need += 1
    listed = listed[:need]
    v0 = branch(plain, y, setting.floor_y)[3][0]
    first = climb(floor(eta * v0.bit_length()) - 2, 3, 4 * v0)
    second = climb(floor(eta * first[0].bit_length()) - 2, 5, 4 * (4 * first[0] + 1))
    checker.check('model: the two ladders are disjoint', not set(first) & set(second))
    systems = [plain, model(base, [first]), model(base, [first, second])]
    check_axioms(checker, [model(6)], 4000)
    for k, system in enumerate(systems):
        if k:
            ladder = [x for part in (first, second)[:k] for x in part]
            near = ladder + [x // 4 for x in ladder] + [4 * x for x in ladder]
            fine = all(
                system.step(x).bit_length() <= x.bit_length() + 1
                and len(set(bounded_parents(system, x))) >= 2
                and len(system.below(x, 1 << 200)) <= 7
                for x in near
            )
            checker.check(f'model with {k} ladder(s): the axioms on the ladders', fine)
        out = construct(system, listed, setting)
        report(checker, f'model with {k} ladder(s)', out, k + 1, least[k])
    # control: far more charged steps than (11) of the proof allows
    x, many = listed[0], ceil(2 * setting.mu * len(listed))
    for _ in range(many):
        x = 4 * x + (1 if (4 * x + 1) % 3 == 2 else 3)
        if x % 3 != 2:
            x += 2 if x % 4 == 1 else -2
    terms = orbit(plain, x, many + len(listed))
    checker.check(
        'control: too long a charged path breaks the margin',
        terms[many:] == listed and not is_counted(plain, terms, 1, setting)['margin'],
    )
    # control: 1 is its own parent, so a branch through 1 repeats a term
    terms = orbit(plain, 5, 3)
    checker.check(
        'control: a periodic parent is caught as a repeat',
        terms == [5, 1, 1] and not is_counted(plain, terms, 3, setting)['distinct'],
    )


def plant(m: int, d: int, word: list[int], lift: int) -> int:
    """Return an integer whose first parities under x/2, (m x + d)/2 are the word."""
    value, image, power = 0, 0, 1
    # keep the image of value + k 2^i equal to image + k power
    for i, letter in enumerate(word):
        if image % 2 != letter:
            value += 1 << i
            image += power
        if letter:
            image, power = (m * image + d) // 2, m * power
        else:
            image //= 2
    return value + (lift << len(word))


def check_maps(checker: Checker, systems: list[System], most: int) -> None:
    """Run the construction on planted lists of the odd maps."""
    plans = (
        # A, eps, L, a, the block of the parity word and its number of copies
        (F(2), F(1, 8), F(3, 4), F(100), [1], 800),
        (F(9, 4), F(1, 64), F(1, 2), F(29, 10), [1, 1, 1, 0], 320),
        (F(1, 2), F(1, 3), F(2, 5), F(3, 2), [1, 1, 0], 420),
    )
    for system in systems:
        m, d = {'3x + 1': (3, 1), '3x - 1': (3, -1), '5x + 1': (5, 1)}[system.name]
        for k, (core, margin, horizon, slope, block, copies) in enumerate(plans):
            word = block * copies
            lift = 1 + 2 * k
            while not system.target(plant(m, d, word, lift)):
                lift += 1
            y = plant(m, d, word, lift)
            setting = Setting(core, margin, horizon, F(1, 2), F(102, 200), slope, F(1))
            listed = orbit(system, y, sum(word))
            # the last letters may cost the final suffixes, so cut at the maximum
            listed = passing_prefix(system, y, len(listed), slope)
            arcs = floor(setting.mu * len(listed) / (core + 1)) - 5
            out = construct(system, listed, setting, arcs, most)
            report(checker, f'{system.name}, list {k + 1}', out, 1, most)


def core_count(system: System, h: int, setting: Setting) -> int:
    """Return the core count D_tau(h) from its definition."""
    p, unit = setting.core.numerator, 2 * setting.core.denominator
    bar, least = 1 << floor(setting.tau * h), setting.horizon * h
    total = 0
    for y in range((1 << (h - 1)) + 1, 1 << h, 2):
        x, seen, charge, top, j = y, set(), 0, 0, 0
        while x not in seen and x >= bar:
            seen.add(x)
            # the suffix from i passes when the score below exceeds this value
            top = max(top, unit * j - p * charge)
            j += 1
            score = unit * j - p * charge
            if j >= least and score > top and score >= setting.margin * j * unit:
                total += 1
                break
            charge += system.twice(x)
            x = system.step(x)
    return total


def check_shells(checker: Checker, system: System, shells: range) -> None:
    """Check the monotone count and the lower bound for a short horizon."""
    cores, margins = (F(1), F(9, 4), F(3)), (F(1, 64), F(1, 4))
    horizons = (F(1, 4), F(1, 2), F(4, 5), F(2))
    low, falls, strict = True, True, False
    for h in shells:
        for tau in (F(1, 3), F(1, 2), F(9, 10)):
            table = {
                key: core_count(system, h, Setting(*key, tau, F(1), F(1), F(1)))
                for key in itertools.product(cores, margins, horizons)
            }
            for one, two in itertools.permutations(table, 2):
                if all(a <= b for a, b in zip(one, two, strict=True)):
                    falls &= table[one] >= table[two]
                    strict |= table[one] > table[two]
            for key, value in table.items():
                run = ceil(key[2] * h)
                if key[2] < 1 and run < h:
                    low &= value >= 1 << (h - 1 - run)
    checker.check('the count does not increase with A, eps or L', falls and strict)
    checker.check('the count is at least 2^(h - 1 - ceil(L h)) for L < 1', low)
    # the starts behind the bound: y = -1 modulo 2^m
    good = True
    for h, m in ((9, 4), (12, 7), (40, 25), (60, 59)):
        first = 1 << (h - 1 - m)
        for k in range(first + 1, min(2 * first, first + 40) + 1):
            y = (k << m) - 1
            terms = orbit(system, y, m)
            good &= y.bit_length() == h and terms == sorted(set(terms))
            good &= all(system.twice(x) == 0 for x in terms[:-1])
    checker.check('y = -1 mod 2^m: m increasing terms, no inner charge', good)


def check_constants(checker: Checker) -> None:
    """Check the number of targets and the constants of clause (b)."""
    count, good, v = 0, True, 1
    for k in range(3, 18):
        while v < 1 << k:
            count += v % 6 in (1, 5)
            v += 1
        good &= 6 * count >= 1 << k
    checker.check('at least 2^k/6 odd v < 2^k are prime to 3, 3 <= k < 18', good)
    checker.check(
        'A/(1 - eps) is 16/7 at (9/4, 1/64) and 7/3 at (9/4, 1/28)',
        F(9, 4) / (1 - F(1, 64)) == F(16, 7) < F(7, 3) == F(9, 4) / (1 - F(1, 28)),
    )
    checker.check('27 < 32, so 1/(2 - log2 3) < 3', 3**3 < 2**5)


def main() -> int:
    """Run every check."""
    args = evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    maps = [
        odd_map(3, 1, (1, 6, 2)),
        odd_map(3, -1, (1, 6, 2)),
        odd_map(5, 1, (2, 12, 3)),
    ]
    check_axioms(checker, maps, 3000 if args.quick else 20000)
    check_maximum(checker, 6 if args.quick else 8)
    check_dictionary(checker, 200 if args.quick else 800)
    check_model(checker, 40 if args.quick else 56, (100, 100, 100))
    check_maps(checker, maps, 20 if args.quick else 100)
    check_shells(checker, maps[0], range(6, 9) if args.quick else range(6, 11))
    check_constants(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
