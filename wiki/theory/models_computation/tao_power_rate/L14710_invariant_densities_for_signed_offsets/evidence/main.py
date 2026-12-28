"""Test the finite identities behind the densities for (3x+q)/2.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/evidence/main.py
Allow a few seconds with integer arithmetic in the repository environment.
Use --quick for smaller ranges. Both modes check the prefix identity and the
parity bijection, the affine form of a word, the class translation and its
residue correspondences, the action on classes modulo q and modulo three,
the fixed points of the label, the orbits of the example q=-23 and the cycles
named on the card. No data files are needed. Nothing here tests a limit.
"""

from __future__ import annotations

import random
from fractions import Fraction

from tools import Checker, evidence_parser


OFFSETS = (1, -1, 5, -5, 7, -7, 25, -23, -35, 10**12 + 1, -(10**12 + 1))


def step(x: int, q: int) -> int:
    """Apply the map with odd branch (3x+q)/2."""
    return x // 2 if x % 2 == 0 else (3 * x + q) // 2


def run(x: int, q: int, n: int) -> tuple[list[int], int]:
    """Return the first n+1 sites and the number of odd steps among the first n."""
    sites = [x]
    odd = 0
    for _ in range(n):
        odd += x % 2
        x = step(x, q)
        sites.append(x)
    return sites, odd


def parities(x: int, q: int, n: int) -> tuple[int, ...]:
    """Return the first n parities of the orbit of x."""
    sites, _ = run(x, q, n)
    return tuple(s % 2 for s in sites[:n])


def label(x: int, q: int) -> tuple[int, int]:
    """Return the label site and time, comparing 2^s v^16 exactly."""
    best, best_t, site = x**16, 0, x
    t, y = 0, x
    while 2**t <= x**16:
        t += 1
        y = step(y, q)
        value = 2**t * y**16
        if value < best:
            best, best_t, site = value, t, y
    return site, best_t


def check_prefixes(checker: Checker, rng: random.Random, trials: int) -> None:
    """Check the prefix identity 1.2 and the parity bijection 1.2(1)."""
    good = True
    for _ in range(trials):
        q = rng.choice(OFFSETS)
        x = rng.randrange(-(10**9), 10**9) or 1
        j = rng.randrange(0, 25)
        k = rng.randrange(-(10**6), 10**6)
        base, _ = run(x, q, j)
        moved, _ = run(x + 2**j * k, q, j)
        odd = 0
        for i in range(j + 1):
            if moved[i] != base[i] + 3**odd * 2 ** (j - i) * k:
                good = False
            if i < j:
                good = good and moved[i] % 2 == base[i] % 2
                odd += base[i] % 2
    checker.check(f'Prefix identity on {trials} random cases', good)
    for q in (1, -1, 5, -23, 10**12 + 1):
        for j in (1, 6, 10):
            for start in (5, -(2**j) - 3):
                words = {parities(x, q, j) for x in range(start, start + 2**j)}
                checker.check(
                    f'All {2**j} parity words of length {j} once from {start}, q={q}',
                    len(words) == 2**j,
                )


def check_affine(checker: Checker, rng: random.Random, trials: int) -> None:
    """Check T_q^j x = 3^J 2^-j x + q U with the ordinary offset U in range."""
    good = True
    for _ in range(trials):
        q = rng.choice(OFFSETS)
        x = rng.randrange(1, 10**8)
        j = rng.randrange(1, 30)
        sites, odd = run(x, q, j)
        word = parities(x, q, j)
        offset = Fraction(0)
        for bit in word:
            offset = offset / 2 if bit == 0 else 3 * offset / 2 + Fraction(1, 2)
        exact = Fraction(3**odd, 2**j) * x + q * offset
        good = good and exact == sites[-1] and 0 <= offset <= Fraction(3, 2) ** odd - 1
    checker.check(f'Affine form and offset bound on {trials} random words', good)


def check_translation(checker: Checker, rng: random.Random, trials: int) -> None:
    """Check identity (1) and the class correspondences of 1.3."""
    good = True
    for _ in range(trials):
        q = rng.choice(OFFSETS[:9])
        p = rng.randrange(0, 20)
        r = rng.randrange(abs(q))
        h = (-r * pow(2**p, -1, abs(q))) % abs(q)
        c, rem = divmod(r + 2**p * h, q)
        if rem:
            good = False
            continue
        n = rng.randrange(-(10**6), 10**6)
        shift = 0 if n + c >= 1 else (-(n + c)) // 2**p + 1
        c, h = c + 2**p * shift, h + q * shift
        x, big = r + q * n, n + c
        if x == 0:
            continue
        if big < 1 or x != q * big - 2**p * h:
            good = False
            continue
        signed, _ = run(x, q, p)
        ordinary, _ = run(big, 1, p)
        odd = 0
        for i in range(p + 1):
            good = good and signed[i] == q * ordinary[i] - 3**odd * 2 ** (p - i) * h
            if i < p:
                good = good and signed[i] % 2 == ordinary[i] % 2
                odd += ordinary[i] % 2
    checker.check(f'Class translation (1) on {trials} random cases', good)
    good = True
    for q in (5, -7, 25, -35):
        for Q in (abs(q), 3 * abs(q), 5 * abs(q), 7 * abs(q)):
            p, r = 7, 3 % abs(q)
            h = (-r * pow(2**p, -1, abs(q))) % abs(q)
            c = (r + 2**p * h) // q
            c += 2**p * (abs(c) + 1)
            h = (q * c - r) // 2**p
            for a in range(r, Q, abs(q)):
                target = (a + 2**p * h) // q % (Q // abs(q))
                for n in range(Q):
                    x, big = r + q * n, n + c
                    left = (x - a) % Q == 0
                    right = (big - target) % (Q // abs(q)) == 0
                    good = good and left == right and x == q * big - 2**p * h
            pairs = {((r + q * n) % 3, (n + c) % 3) for n in range(3)}
            good = good and len({u for u, _ in pairs}) == len({v for _, v in pairs}) == 3
    checker.check('Classes modulo Q and modulo three correspond', good)


def check_classes(checker: Checker, limit: int) -> None:
    """Check 1.1: the action on classes, the class modulo three, single preimages."""
    good = True
    for q in OFFSETS[:9]:
        m = abs(q)
        half = pow(2, -1, m) if m > 1 else 0
        for x in range(-limit, limit + 1):
            if x == 0:
                continue
            y = step(x, q)
            factor = half if x % 2 == 0 else 3 * half
            good = good and y != 0 and (y - x * factor) % m == 0
            good = good and abs(y) + m <= 2 * (abs(x) + m)
            if x % 2:
                good = good and (y - 2 * q) % 3 == 0
            good = good and ((x % m == 0) == (y % m == 0))
        for z in range(3, limit, 3):
            for sign in (1, -1):
                pre = [x for x in range(-3 * limit - m, 3 * limit + m) if x and step(x, q) == sign * z]
                good = good and pre == [2 * sign * z]
    checker.check(f'Classes, residues and preimages for |x| <= {limit}', good)


def check_labels(checker: Checker, limit: int) -> None:
    """Check 2(a)-(c): label times, odd fixed points, constancy before the label."""
    good = True
    fixed = 0
    for q in (1, -1, 5, -23, 25):
        for x in range(-limit, limit + 1):
            if x == 0:
                continue
            site, t = label(x, q)
            good = good and 2**t <= abs(x) ** 16
            good = good and label(site, q) == (site, 0) and site % 2 == 1
            if t > 0:
                good = good and label(step(x, q), q) == (site, t - 1)
            if site % 3 == 0:
                sites, _ = run(x, q, t)
                good = good and all(s % 3 == 0 for s in sites)
            fixed += (site, t) == (x, 0)
    checker.check(f'Label facts for |x| <= {limit}, {fixed} fixed points', good)


def cycle_of(x: int, q: int) -> tuple[list[int], list[int]]:
    """Return the preperiod and the cycle reached from x."""
    seen: list[int] = []
    while x not in seen:
        seen.append(x)
        x = step(x, q)
    i = seen.index(x)
    return seen[:i], seen[i:]


def check_example(checker: Checker, limit: int) -> None:
    """Check the orbits behind the example q=-23 in 6.3."""
    q = -23
    _, c_cycle = cycle_of(-7, q)
    _, d_cycle = cycle_of(-10, q)
    pre, e_cycle = cycle_of(-1, q)
    checker.check('Cycle C is -7,-22,-11,-28,-14', c_cycle == [-7, -22, -11, -28, -14])
    checker.check('Cycle through -10 is -10,-5,-19,-40,-20', d_cycle == [-10, -5, -19, -40, -20])
    checker.check(
        'Orbit of -1 enters a cycle of length 43 at -55, least absolute value 41',
        pre == [-1, -13, -31, -58, -29]
        and e_cycle[0] == -55
        and len(e_cycle) == 43
        and min(abs(v) for v in e_cycle) == 41,
    )
    checker.check(
        'Odd exits 1,3,5,7 map to -10,-7,-4,-1, and -4 reaches -1',
        [x for x in range(1, 23, 2) if 3 * x < 23] == [1, 3, 5, 7]
        and [step(x, q) for x in (1, 3, 5, 7)] == [-10, -7, -4, -1]
        and run(-4, q, 2)[0] == [-4, -2, -1],
    )
    reached: dict[int, int] = {v: min(c_cycle) for v in c_cycle}
    complete = True
    for x in range(1, limit + 1):
        path: list[int] = []
        y = x
        while y not in reached and len(path) < 10**4:
            if y in path:
                cycle = path[path.index(y) :]
                for v in cycle:
                    reached[v] = min(cycle)
                break
            path.append(y)
            y = step(y, q)
        if y not in reached:
            complete = False
            break
        for v in path:
            reached[v] = reached[y]
    found = [x for x in range(1, limit + 1) if reached.get(x) == -28]
    expected = [3 * 2**j for j in range(64) if 3 * 2**j <= limit]
    checker.check(
        f'Positive starts through {limit} reaching C are 3*2^j',
        complete and found == expected,
    )
    negatives = all(step(x, q) < 0 for x in range(-limit, 0))
    checker.check('Negative integers have negative images for q=-23', negatives)


def check_cycles(checker: Checker) -> None:
    """Check the cycles named on the card."""
    starts = (1, 5, 19, 23, 187, 347)
    cycles = [frozenset(cycle_of(x, 5)[1]) for x in starts]
    checker.check(
        'q=5: six distinct cycles through 1,5,19,23,187,347',
        all(x in cyc for x, cyc in zip(starts, cycles)) and len(set(cycles)) == 6,
    )
    good = True
    for q in (-5, -7, -23, -35):
        m = abs(q)
        cyc = [frozenset(cycle_of(m * y, q)[1]) for y in (1, 5, 17)]
        good = good and len(set(cyc)) == 3
        good = good and all(m * y in c for y, c in zip((1, 5, 17), cyc))
        good = good and all(step(m * y, q) == m * step(y, -1) for y in range(1, 400))
    checker.check('q<0: cycles |q|, 5|q|, 17|q| are distinct images of T_-1', good)


def main() -> int:
    """Run the finite checks."""
    args = evidence_parser('Check finite identities for invariant densities.').parse_args()
    checker = Checker()
    rng = random.Random(14710)
    trials = 300 if args.quick else 3000
    check_prefixes(checker, rng, trials)
    check_affine(checker, rng, trials)
    check_translation(checker, rng, trials)
    check_classes(checker, 60 if args.quick else 200)
    check_labels(checker, 150 if args.quick else 600)
    check_example(checker, 2**12 if args.quick else 2**16)
    check_cycles(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
