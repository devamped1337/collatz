"""Test the class translation between the maps T_q and T at a fixed date.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L15322_translated_images_for_every_offset/evidence/main.py
It takes a few seconds with exact integer arithmetic and needs no data files.
Use --quick for fewer random cases and a smaller exhaustive grid. The checks
test the identities of clause (a), the finite inequalities behind clause (b)
on short intervals and the change of class in clause (c). They do not test
the bound of L15072 or the residue estimate T1.
"""

from __future__ import annotations

import random
from itertools import product

from tools import Checker, evidence_parser


BIG = 10**30 + 1
OFFSETS = (1, -1, 5, -5, 7, -7, 11, -13, 25, -35, BIG, -BIG)
SMALL_OFFSETS = (5, -5, 7, -7, 11, -13, 25, -1)


def step(q: int, x: int) -> int:
    """Apply T_q once on the integers."""
    return x // 2 if x % 2 == 0 else (3 * x + q) // 2


def orbit(q: int, x: int, p: int) -> list[tuple[int, int]]:
    """Return the states (T_q^i x, J_i(x)) for 0 <= i <= p."""
    states = [(x, 0)]
    count = 0
    for _ in range(p):
        count += x % 2
        x = step(q, x)
        states.append((x, count))
    return states


def lift(q: int, p: int, r: int, shift: int) -> tuple[int, int]:
    """Choose c, h with qc = r + 2^p h, moving c by 2^p shift."""
    modulus = 2**p
    c = r * pow(q, -1, modulus) % modulus + modulus * shift
    h, rem = divmod(q * c - r, modulus)
    if rem:
        raise ValueError('no lift')
    return c, h


def translation_holds(q: int, p: int, r: int, n: int, shift: int) -> bool:
    """Check clause (a) at every date 0 <= i <= p for x = r + qn."""
    c, h = lift(q, p, r, shift)
    x, big_x = r + q * n, n + c
    if x != q * big_x - 2**p * h:
        return False
    signed = orbit(q, x, p)
    plain = orbit(1, big_x, p)
    for i, ((u, j), (v, k)) in enumerate(zip(signed, plain, strict=True)):
        if j != k or u != q * v - 3**k * 2 ** (p - i) * h:
            return False
        if i < p and (u - v) % 2:
            return False
    # the class of x modulo three read from X, as used in clause (c)
    inverse = pow(q, -1, 3)
    return big_x % 3 == inverse * (x + 2**p * h) % 3


def check_random(checker: Checker, quick: bool) -> None:
    """Test the translation on random offsets, dates, classes and lifts."""
    rng = random.Random(14712)
    cases = 400 if quick else 4000
    good = 0
    for _ in range(cases):
        q = rng.choice(OFFSETS)
        p = rng.randrange(65)
        r = rng.randrange(abs(q))
        n = rng.randrange(-(2**80), 2**80)
        shift = rng.randrange(-(2**40), 2**40)
        good += translation_holds(q, p, r, n, shift)
    checker.check(f'Translation identity on {cases} random cases', good == cases)
    # control: the parities of T_q^p x and T^p X differ exactly when h is odd
    differ = 0
    odd = 0
    for _ in range(cases):
        q = rng.choice(OFFSETS[2:])
        p = rng.randrange(1, 65)
        r = rng.randrange(abs(q))
        n = rng.randrange(-(2**80), 2**80)
        c, h = lift(q, p, r, rng.randrange(-(2**40), 2**40))
        u = orbit(q, r + q * n, p)[-1][0]
        v = orbit(1, n + c, p)[-1][0]
        differ += (u - v) % 2 != h % 2
        odd += h % 2
    checker.check(
        'Control: parities at date p differ exactly for odd h', differ == 0 and 0 < odd < cases
    )


def interval_classes(q: int, p: int, low: int, size: int) -> tuple[bool, int, int, int]:
    """Compare the states of T_q on low < x <= low + size class by class.

    Each class is read through X = n + c with c chosen so that every X is
    positive. Return whether every state matched, the number of starts, the
    number of distinct T_q states and the sum over classes of the number of
    distinct T states.
    """
    ok = True
    starts = 0
    signed_states = set()
    class_total = 0
    for r in range(abs(q)):
        members = [x for x in range(low + 1, low + size + 1) if x % abs(q) == r]
        if not members:
            continue
        ns = [(x - r) // q for x in members]
        c, h = lift(q, p, r, 0)
        shift = 0
        while min(ns) + c < 1:
            shift += 1
            c, h = lift(q, p, r, shift)
        xs = [n + c for n in ns]
        # the values of X are consecutive integers, reversed for negative q
        ok &= sorted(xs) == list(range(min(xs), min(xs) + len(xs)))
        ok &= len(xs) <= size
        plain_states = set()
        for x, big_x in zip(members, xs, strict=True):
            u, j = orbit(q, x, p)[-1]
            v, k = orbit(1, big_x, p)[-1]
            ok &= (u, j) == (q * v - 3**k * h, k)
            signed_states.add((u, j))
            plain_states.add((v, k))
            starts += 1
        class_total += len(plain_states)
    return ok, starts, len(signed_states), class_total


def check_exhaustive(checker: Checker, quick: bool) -> None:
    """Test the bijection of states on every class of short intervals."""
    offsets = SMALL_OFFSETS[:4] if quick else SMALL_OFFSETS
    dates = range(5) if quick else range(9)
    lows = (-70, -8, 0, 37)
    sizes = (16,) if quick else (16, 64)
    matched = True
    bounded = True
    starts = 0
    for q, p, low, size in product(offsets, dates, lows, sizes):
        ok, count, signed, total = interval_classes(q, p, low, size)
        matched &= ok
        starts += count
        bounded &= signed <= total
    expected = len(offsets) * len(dates) * len(lows) * sum(sizes)
    checker.check(f'Class states agree on {expected} starts', matched and starts == expected)
    checker.check('States of T_q at most the sum over classes', bounded)


def check_multiples(checker: Checker, quick: bool) -> None:
    """Test T_q^i(qX) = q T^i X at every date, the case h = 0."""
    rng = random.Random(4712)
    cases = 200 if quick else 2000
    good = 0
    for _ in range(cases):
        q = rng.choice(OFFSETS)
        big_x = rng.randrange(-(2**60), 2**60)
        signed = orbit(q, q * big_x, 100)
        plain = orbit(1, big_x, 100)
        good += all(u == q * v and j == k for (u, j), (v, k) in zip(signed, plain, strict=True))
    checker.check(f'Multiples of q follow T for 100 steps in {cases} cases', good == cases)


def states(q: int, starts: list[int], p: int) -> set[tuple[int, int]]:
    """Return the distinct states at date p over the given starts."""
    return {orbit(q, x, p)[-1] for x in starts}


def check_reverse(checker: Checker, quick: bool) -> None:
    """Test the chain of inequalities behind I_1(k,m) <= I_q(k-1,m+e)."""
    k = 2
    cases = ((5, 3), (-7, 3), (11, 4)) if quick else ((5, 3), (-5, 3), (-7, 3), (11, 4), (-13, 4))
    lows = (-40, 0, 123)
    ok = True
    tested = 0
    for (q, e), low in product(cases, lows):
        for m in range(e, e + (2 if quick else 3)):
            block = list(range(low + 1, low + 2**m + 1))
            scaled = [q * x for x in block]
            first = len(states(1, block, k * m))
            second = len(states(q, scaled, k * m))
            start = min(scaled) - 1
            window = list(range(start + 1, start + 2 ** (m + e) + 1))
            third = len(states(q, window, (k - 1) * (m + e)))
            ok &= set(scaled) <= set(window) and first == second <= third
            tested += 1
    checker.check(f'Reverse comparison on {tested} intervals', ok)


def check_witness(checker: Checker) -> None:
    """Pin one fully resolved case of the translation."""
    q, p, r = -5, 6, 3
    c, h = lift(q, p, r, 0)
    x, big_x = r + q * 11, 11 + c
    u, j = orbit(q, x, p)[-1]
    v, k = orbit(1, big_x, p)[-1]
    checker.check(
        'Witness q=-5, p=6, class 3, n=11',
        (c, h, x, big_x, u, j, v, k) == (25, -2, -52, 36, -31, 3, 17, 3) and u == q * v - 3**k * h,
        str((c, h, x, big_x, u, j, v, k)),
    )


def main() -> int:
    """Run the translation tests."""
    args = evidence_parser('Check the class translation for T_q.').parse_args()
    checker = Checker()
    check_witness(checker)
    check_random(checker, args.quick)
    check_exhaustive(checker, args.quick)
    check_multiples(checker, args.quick)
    check_reverse(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
