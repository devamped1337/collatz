#!/usr/bin/env python3
"""Checks for L15214 (a funnel system that attains the threshold 1 - tau).

The model is the chain system of the claim: Omega = Omega_0 = the positive
integers, the chain z_0 = 17, z_(i+1) = z_i + floor(z_i/2) + 1, S(z_i) = z_(i+1),
S(1) = S(2) = 1 and S(x) = floor(x/3) for every other x, with charge 1 at z_i
when i is a positive square, 0 at the other chain elements and 1 off the chain.

The claim is asymptotic. The program checks the finite steps of its proof, in
integers and fractions only:

1. The chain: z_(i+1) > (3/2) z_i, z_(i+1) <= 2 z_i and gaps of at least 9.
2. The preimages of every u below a bound, from a full table, against the list
   used in the proof; (G) with c_1 = 1, (Br) with c_2 = 2 and (M) with c_3 = 2.
   As a control, a list that leaves out the chain predecessor is caught.
3. The zero-charge runs along the chain: at most 2n terms for
   n^2 < i < (n + 1)^2, and fewer than b(z_i) terms.
4. The inner charge of the chain list at z_0, and scores that pass any bound.
5. The input: at least 2^H / (9 v) integers x < 2^H reach v within H steps,
   for every v <= 2^H / 9, and the same at sampled integer thresholds
   X >= 9 v. The loss in the interval argument, start by start, on small cases.
6. The tail sum over the chain and the geometric sum over q.
7. Lists off the chain: j <= A / (A + eps - 1) when A + eps > 1, with a
   control at A + eps < 1 where it fails; and 3^(j-1) < 2^(h-t) for a list
   off the chain with every term at least 2^t, on small shells.
8. The count: the set the proof bounds stays below 4.5 * 2^(h - floor(tau h))
   at nine parameter choices, and every start counted with lists of bounded
   length lies in that set once h passes the threshold of the claim. As a
   control, at (1/2, 1/4, 1/4, 1/2), outside both cases, every start of h
   bits is counted and some counted starts lie outside the set.

Run from the repository root:

    uv run --no-sync python wiki/theory/spine_potential/\
L15214_transfer_threshold_is_sharp_from_the_axioms/evidence/main.py
"""

from __future__ import annotations

import sys
from fractions import Fraction as F
from math import ceil, floor, isqrt

from tools import Checker, evidence_parser

# the first chain element and the number of chain elements kept
FIRST = 17
LENGTH = 3200


class Model:
    """The chain system: its map, its charge and the preimages of the proof."""

    def __init__(self, length: int) -> None:
        """Build the first ``length`` chain elements."""
        self.chain = [FIRST]
        while len(self.chain) < length:
            z = self.chain[-1]
            self.chain.append(z + z // 2 + 1)
        self.index = {z: i for i, z in enumerate(self.chain)}

    def step(self, x: int) -> int:
        """Return S(x)."""
        if x in self.index:
            return self.chain[self.index[x] + 1]
        if x <= 2:
            return 1
        return x // 3

    def charge(self, x: int) -> int:
        """Return c(x), which is 0 or 1."""
        if x in self.index:
            i = self.index[x]
            return 1 if i > 0 and isqrt(i) ** 2 == i else 0
        return 1

    def listed(self, u: int, predecessor: bool = True) -> set[int]:
        """Return the preimages of u as the proof lists them."""
        found = {y for y in (3 * u, 3 * u + 1, 3 * u + 2) if y not in self.index}
        if predecessor and u in self.index and self.index[u] > 0:
            found.add(self.chain[self.index[u] - 1])
        if u == 1:
            found |= {1, 2}
        return found


def check_chain(checker: Checker, model: Model) -> None:
    """Check the growth and the gaps of the chain."""
    good = all(
        2 * b > 3 * a and b <= 2 * a and b - a >= 9
        for a, b in zip(model.chain, model.chain[1:], strict=False)
    )
    checker.check(
        f'chain: 3/2 < ratio <= 2 and gaps >= 9, first {len(model.chain)}', good
    )


def check_axioms(checker: Checker, model: Model, top: int) -> None:
    """Check the list of preimages and the three axioms below ``top``."""
    # every x with S(x) < top is below 3 top + 3, or a chain predecessor
    table: dict[int, set[int]] = {}
    growth = True
    for x in range(1, 3 * top + 3):
        s = model.step(x)
        growth &= s.bit_length() <= x.bit_length() + 1
        if s < top:
            table.setdefault(s, set()).add(x)
    growth &= all(
        model.step(z).bit_length() <= z.bit_length() + 1 for z in model.chain[:-1]
    )
    checker.check(f'(G) with c_1 = 1 below {3 * top + 3} and on the chain', growth)
    same = all(table.get(u, set()) == model.listed(u) for u in range(1, top))
    checker.check(f'the listed preimages are all of them, u < {top}', same)
    missed = sum(
        table.get(u, set()) != model.listed(u, predecessor=False) for u in range(1, top)
    )
    checker.check('control: leaving out the chain predecessor is caught', missed > 0)
    branch, few, most = True, True, 0
    for u in range(1, top):
        parents = table.get(u, set())
        most = max(most, len(parents))
        good = [y for y in parents if y >= u and y.bit_length() <= u.bit_length() + 2]
        branch &= len(good) >= 2
        for h in range(1, (3 * top + 3).bit_length() + 2):
            few &= sum(1 for y in parents if y < 1 << h) <= 2 * h
    checker.check(f'(Br) with c_2 = 2, u < {top}', branch)
    checker.check(f'(M) with c_3 = 2 at every H, u < {top}', few)
    checker.check('at most 5 preimages, and 5 at u = 1', most == 5 == len(table[1]))


def check_runs(checker: Checker, model: Model, count: int) -> None:
    """Check the zero-charge runs that start on the chain."""
    good, worst = True, F(0)
    for i in range(count):
        x, run = model.chain[i], 0
        while model.charge(x) == 0:
            run += 1
            x = model.step(x)
        b = model.chain[i].bit_length()
        # for n^2 < i < (n + 1)^2 the run ends before (n + 1)^2
        n = isqrt(i)
        good &= run <= max(2 * n, 1) and run < b
        worst = max(worst, F(run, b))
    off = all(model.charge(x) == 1 for x in range(1, 5000) if x not in model.index)
    checker.check(
        f'zero-charge runs at z_i: at most max(2 isqrt(i), 1) and fewer than '
        f'b(z_i), i < {count}',
        good,
    )
    checker.check('every element off the chain has charge 1, below 5000', off)
    checker.check(f'largest run / b(z_i) is {float(worst):.4f}, below 1', worst < 1)


def check_slopes(checker: Checker, model: Model, count: int, slopes: list[F]) -> None:
    """Check the inner charge of the chain list at z_0 and its scores."""
    inner, formula = 0, True
    scores = {a: F(0) for a in slopes}
    for j in range(1, count + 1):
        # inner charge of the list of length j: charges of z_0, ..., z_(j-2)
        if j >= 2:
            inner += model.charge(model.chain[j - 2])
        expected = 0 if j <= 2 else isqrt(j - 2)
        formula &= inner == expected and inner * inner <= j
        for a in slopes:
            scores[a] = max(scores[a], j - a * inner)
    checker.check(
        f'inner charge of the chain list is 0 for j <= 2, then isqrt(j - 2), '
        f'always <= sqrt(j) through j = {count}',
        formula,
    )
    passed = all(score > 10 * a + 100 for a, score in scores.items())
    names = [str(a) for a in slopes]
    checker.check(f'the chain list scores more than 10 a + 100 at a in {names}', passed)


def reach_forward(model: Model, h: int) -> dict[int, int]:
    """Return, for each v, the number of x < 2^h with S^p(x) = v for some p <= h."""
    counts: dict[int, int] = {}
    for x in range(1, 1 << h):
        met, y = {x}, x
        for _ in range(h):
            y = model.step(y)
            met.add(y)
        for v in met:
            counts[v] = counts.get(v, 0) + 1
    return counts


def reach_backward(model: Model, v: int, top: int) -> int:
    """Return the number of x < top with S^p(x) = v for some p <= floor(log2 top).

    A path from x < top to v <= top never passes top: off the chain the map
    does not increase, and on the chain it increases towards v.
    """
    seen, front = {v}, [v]
    for _ in range(top.bit_length() - 1):
        new = []
        for u in front:
            for y in model.listed(u):
                if y < top and y not in seen:
                    seen.add(y)
                    new.append(y)
        front = new
    return len(seen)


def check_input(checker: Checker, model: Model, sizes: range, targets: int) -> None:
    """Check that at least X / (9 v) integers below X reach v within log2 X steps."""
    good, least, total = True, None, True
    for h in sizes:
        counts = reach_forward(model, h)
        for v in range(1, (1 << h) // 9 + 1):
            ratio = F(9 * v * counts.get(v, 0), 1 << h)
            good &= ratio >= 1
            least = ratio if least is None else min(least, ratio)
        # the double count: each x meets at most h + 1 elements
        k = h // 2
        total &= sum(counts.get(v, 0) for v in range(1, 1 << k)) <= (1 << h) * (h + 1)
    checker.check(
        f'9 v N_1(v, H) >= 2^H for v <= 2^H / 9, H in {sizes.start}..{sizes.stop - 1}',
        good,
    )
    checker.check(
        f'least 9 v N / 2^H is {float(least):.3f}', least is not None and least >= 1
    )
    checker.check('the sum over v < 2^(H/2) is at most 2^H (H + 1)', total)
    sample, smallest = True, None
    vs = set(range(1, targets)) | set(model.chain[:10])
    vs = sorted(vs | {z + 1 for z in model.chain[:10]})
    for v in vs:
        tops = {9 * v, 9 * v + 1, 10 * v, 27 * v, 81 * v - 1}
        tops |= {(v + 1) * 3**k + e for k in range(2, 6) for e in (-1, 0)}
        for top in sorted(t for t in tops if 9 * v <= t <= 2_000_000):
            n = reach_backward(model, v, top)
            sample &= 9 * v * n >= top
            ratio = F(9 * v * n, top)
            smallest = ratio if smallest is None else min(smallest, ratio)
    checker.check(
        f'the same at sampled integer thresholds X >= 9 v ({len(vs)} targets), '
        f'least ratio {float(smallest):.3f}',
        sample,
    )


def check_intervals(checker: Checker, model: Model, vmax: int, kmax: int) -> None:
    """Check the starts lost in the interval argument, one start at a time."""
    good = True
    for v in range(1, vmax + 1):
        for k in range(1, kmax + 1):
            lost = 0
            for x in range(v * 3**k, (v + 1) * 3**k):
                if any(x // 3**e in model.index for e in range(k)):
                    lost += 1
                    continue
                y = x
                for _ in range(k):
                    y = model.step(y)
                good &= y == v
            good &= 2 * lost <= 3**k - 1 if v >= 2 else lost <= 3 ** (k - 1) - 1
    checker.check(
        f'interval argument: S^k x = v off the losses, and the losses as '
        f'bounded, v <= {vmax}, k <= {kmax}',
        good,
    )


def check_sums(checker: Checker, model: Model, tmax: int) -> None:
    """Check the tail sum over the chain and the geometric sum over q."""
    good = True
    for t in range(tmax + 1):
        m = next(i for i, z in enumerate(model.chain) if z >= 1 << t)
        part = sum(F(1, z) for z in model.chain[m : m + 41])
        good &= part + F(3, model.chain[m + 41]) <= F(3, 1 << t)
    checker.check(
        f'sum of 1/z over chain elements z >= 2^t is below 3/2^t, t <= {tmax}', good
    )
    geometric = True
    for z in model.chain[:40]:
        for h in range(1, 90):
            s = sum(3**q for q in range(h) if z * 3**q < 1 << h)
            geometric &= 2 * s * z < 3 << h
    checker.check('sum of 3^q over z 3^q < 2^h is below (3/2) 2^h / z', geometric)


def check_offchain(checker: Checker, model: Model, sizes: range) -> None:
    """Check the two bounds on the length of a list off the chain."""
    good, cases = True, 0
    for a in (F(1, 4), F(3, 4), F(1), F(9, 8), F(9, 4), F(3)):
        for eps in (F(1, 64), F(1, 4), F(1, 2), F(9, 10)):
            if a + eps <= 1:
                continue
            cases += 1
            for j in range(1, 501):
                if j - a * (j - 1) >= eps * j:
                    good &= j <= a / (a + eps - 1)
    checker.check(
        f'off the chain the margin forces j <= A / (A + eps - 1), '
        f'{cases} pairs with A + eps > 1',
        good and cases == 19,
    )
    a, eps = F(1, 2), F(1, 4)
    checker.check(
        'control: at A = 1/2, eps = 1/4 a list of 500 terms has the margin',
        500 - a * 499 >= eps * 500,
    )
    # the longest run off the chain with every term at least 2^t, from y of h bits
    short = True
    for h in sizes:
        for t in range(2, h):
            for y in range(max(1 << (h - 1), 1 << t), 1 << h):
                x, j = y, 0
                while x >= 1 << t and x not in model.index:
                    j += 1
                    x = model.step(x)
                short &= j == 0 or 3 ** (j - 1) < 1 << (h - t)
    checker.check(
        f'a list off the chain above 2^t, t >= 2, has 3^(j - 1) < 2^(h - t), '
        f'h in {sizes.start}..{sizes.stop - 1}',
        short,
    )


def entry(model: Model, y: int, t: int) -> bool:
    """Return whether the orbit of y enters the chain at z >= 2^t, above 2^t."""
    x = y
    while True:
        if x < 1 << t:
            return False
        if x in model.index:
            return True
        if x <= 2:
            return False
        x //= 3


def counted(model: Model, y: int, h: int, params: tuple[F, F, F, F], most: int) -> bool:
    """Return whether y is counted by D_tau(h) through a list of at most ``most``."""
    core, margin, horizon, tau = params
    t = floor(tau * h)
    terms, seen, x = [], set(), y
    while len(terms) < most and x not in seen:
        terms.append(x)
        seen.add(x)
        x = model.step(x)
    # prefix sums of the charges
    sums = [0]
    for z in terms:
        sums.append(sums[-1] + model.charge(z))
    best = None
    for j in range(1, len(terms) + 1):
        # the list passes at A when j - A G_(j-1) exceeds every i - A G_i, i < j
        value = (j - 1) - core * sums[j - 1]
        best = value if best is None else max(best, value)
        if terms[j - 1] < 1 << t:
            return False
        score = j - core * sums[j - 1]
        if j >= horizon * h and score > best and score >= margin * j:
            return True
    return False


def covered(params: tuple[F, F, F, F], h: int) -> bool:
    """Return whether h passes the threshold of clause (d) at ``params``.

    The second case uses 19/12 < log2 3, from 2^19 < 3^12: the condition
    (L h - 1) log2 3 > 1 + (1 - tau) h holds when it holds with 19/12.
    """
    core, margin, horizon, tau = params
    if core + margin > 1 and h > core / ((core + margin - 1) * horizon):
        return True
    return (
        tau * h >= 2
        and horizon * h > 1
        and (horizon * h - 1) * F(19, 12) > 1 + (1 - tau) * h
    )


def check_counts(
    checker: Checker,
    model: Model,
    settings: list[tuple[F, F, F, F]],
    sizes: range,
    exact: int,
) -> None:
    """Check the bound 4.5 * 2^(h - floor(tau h)) and the counted starts."""
    for params in settings:
        core, margin, horizon, tau = params
        name = f'(A, eps, L, tau) = ({core}, {margin}, {horizon}, {tau})'
        below, inside, worst, tested = True, True, F(0), 0
        for h in sizes:
            t = floor(tau * h)
            shell = range(1 << (h - 1), 1 << h)
            over = {y for y in shell if entry(model, y, t)}
            below &= 2 * len(over) < 9 << (h - t)
            worst = max(worst, F(2 * len(over), 9 << (h - t)))
            if h <= exact and covered(params, h):
                if core + margin <= 1:
                    # the step of the second case: no list off the chain is long
                    inside &= 3 ** (ceil(horizon * h) - 1) >= 1 << (h - t)
                most = ceil(horizon * h) + 2 * h + 40
                found = {y for y in shell if counted(model, y, h, params, most)}
                inside &= found <= over and len(found) > 0
                tested += 1
        checker.check(
            f'{name}: the bounded set is below 4.5 * 2^(h - floor(tau h)), '
            f'largest share {float(worst):.3f}',
            below,
        )
        checker.check(
            f'{name}: the counted starts lie in it, {tested} shells up to h = {exact}',
            inside and tested > 0,
        )
    # control: outside both cases a list off the chain may be long
    params = (F(1, 2), F(1, 4), F(1, 4), F(1, 2))
    h = exact - 2
    shell = range(1 << (h - 1), 1 << h)
    most = ceil(h / 4) + 2 * h + 40
    found = {y for y in shell if counted(model, y, h, params, most)}
    outside = {y for y in found if not entry(model, y, floor(h / 2))}
    checker.check(
        f'control: at (1/2, 1/4, 1/4, 1/2), h = {h}, no h is covered, all '
        f'{len(found)} starts are counted and {len(outside)} never meet the '
        'chain above the floor',
        not any(covered(params, k) for k in sizes)
        and len(found) == len(shell)
        and len(outside) > 0,
    )


def check_constants(checker: Checker) -> None:
    """Check the small constants of the proof."""
    checker.check('(3/2)^2 > 2, so log2(3/2) > 1/2', 9 > 8)
    checker.check('17 > 2^4, so log2 z_i > 4 + i/2', FIRST > 1 << 4)
    checker.check('2 * 3 <= 17 < 2 * 9', 2 * 3 <= FIRST < 2 * 9)
    checker.check('b(5) = b(1) + 2, and 3u + 2 <= 4u for u >= 2', (5).bit_length() == 3)
    checker.check('9/4 / (1 - 1/64) = 16/7 >= 1', F(9, 4) / (1 - F(1, 64)) == F(16, 7))
    checker.check('2^19 < 3^12, so log2 3 > 19/12', 2**19 < 3**12)


def main() -> int:
    """Run every check."""
    args = evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    model = Model(LENGTH)
    settings = [
        (F(9, 4), F(1, 64), F(16), F(1, 2)),
        (F(1), F(1, 4), F(1), F(1, 2)),
        (F(2), F(1, 2), F(1), F(1, 3)),
        (F(3), F(1, 2), F(2), F(3, 4)),
        (F(9, 4), F(1, 28), F(40), F(1, 5)),
        (F(3, 4), F(1, 2), F(1), F(1, 2)),
        (F(1, 2), F(1, 4), F(1), F(1, 2)),
        (F(1, 10), F(1, 10), F(1), F(1, 2)),
        (F(1, 2), F(1, 2), F(1), F(1, 4)),
    ]
    check_chain(checker, model)
    check_axioms(checker, model, 1 << 10 if args.quick else 1 << 15)
    check_runs(checker, model, 600 if args.quick else 2000)
    slopes = [F(1), F(7, 3), F(10)] if args.quick else [F(1), F(7, 3), F(10), F(30)]
    check_slopes(checker, model, 600 if args.quick else 3000, slopes)
    check_input(
        checker,
        model,
        range(4, 13) if args.quick else range(4, 19),
        40 if args.quick else 150,
    )
    check_intervals(checker, model, 12 if args.quick else 40, 6 if args.quick else 8)
    check_sums(checker, model, 20 if args.quick else 60)
    check_offchain(checker, model, range(4, 11) if args.quick else range(4, 15))
    check_counts(
        checker,
        model,
        settings,
        range(6, 13) if args.quick else range(6, 19),
        10 if args.quick else 14,
    )
    check_constants(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
