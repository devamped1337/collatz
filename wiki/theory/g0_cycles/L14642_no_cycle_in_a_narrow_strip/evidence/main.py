#!/usr/bin/env python3
"""Exact checks for L14642 (no cycle in a narrow strip).

Notation: a positive cycle of the odd map x -> (3x + q)/2^(a(x)) lists its
odd elements x_0, ..., x_(K-1) with clocks a_i, P_i = a_0 + ... + a_(i-1),
A = P_K, theta = log2 3, h_i = i theta - P_i, eta = A - K theta,
Delta = max h_i - min h_i over 0 <= i < K and Omega = Delta + eta. The
width W of the cycle cut at its least element z is the range of h_j over
0 <= j <= K. X is the greatest odd element. Every comparison of a
logarithm with a rational or with another logarithm is decided exactly as
a comparison of integers 2^r 3^s with rationals.

What is checked:

 1. The constants: log2(12/5) > 5/4 > 11/10, because (12/5)^4 > 2^5, and
    log2(5/2) > log2(12/5).
 2. The two inequalities of the proof, log2(X/z) < h_a - h_b + eta for
    the phases a of X and b of z, and log2(X/z) < h_c - h_K with the
    cycle cut at z and c the phase of X, on every positive cycle of
    3x + q for odd q < 200 (q < 60 with --quick) reached from an odd
    start below 2000 (500), and on every positive rational cycle of
    3x + 1 given by a clock word with K <= 7 (5) and A <= 14 (11).
 3. On the integer cycles of 3x + 1 with K >= 1 found in check 2, only
    {1} (the cycle {1, 2} of T) appears, and it has Omega < 11/10.
 4. Controls. For 3x - 1 the cycles through 1, 5 and 17 have
    Omega < log2(X/z), so the sign of the step is used. The rational
    cycle of 3x + 1 with clock word (2, 1, 2, 1, 2), of denominator 13,
    has spread below 12/5, Omega < 11/10 and W <= 5/4, so integrality is
    used.

The full run takes under a minute. The input L2439 is taken as stated.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def pow23(r: int, s: int) -> Fraction:
    """Return 2^r 3^s as an exact fraction."""
    return Fraction(2) ** r * Fraction(3) ** s


def odd_cycle(x: int, q: int, mult: int, limit: int) -> list[int] | None:
    """Return the cycle of odd elements reached from odd x, or None if it leaves the bound."""
    seen: dict[int, int] = {}
    orbit = []
    while x not in seen:
        if x <= 0 or x > limit:
            return None
        seen[x] = len(orbit)
        orbit.append(x)
        y = mult * x + q
        while y % 2 == 0:
            y //= 2
        x = y
    return orbit[seen[x] :]


def clocks(cycle: list[Fraction] | list[int], q: int, mult: int) -> list[int]:
    """Return the clocks a_i with 2^(a_i) x_(i+1) = mult x_i + q."""
    out = []
    for i, x in enumerate(cycle):
        y = Fraction(mult * x + q) / cycle[(i + 1) % len(cycle)]
        a = y.numerator.bit_length() - 1
        if y != 2**a:
            raise ValueError('not a cycle')
        out.append(a)
    return out


def prefix(a: list[int]) -> list[int]:
    """Return the partial sums P_0, ..., P_K of the clocks."""
    p = [0]
    for ai in a:
        p.append(p[-1] + ai)
    return p


def inequalities_hold(cycle: list, a: list[int]) -> bool:
    """Decide log2(X/z) < (c - K) theta + A - P_c exactly, with the cycle cut at z.

    The right side is h_c - h_0 + eta, at most Omega, and also h_c - h_K, at
    most the width W.
    """
    k = len(cycle)
    r = cycle.index(min(cycle))
    xs, a = cycle[r:] + cycle[:r], a[r:] + a[:r]
    p = prefix(a)
    c = xs.index(max(xs))
    return Fraction(xs[c]) / xs[0] < pow23(p[k] - p[c], c - k)


def omega_below_ratio(cycle: list, a: list[int]) -> bool:
    """Decide Omega < log2(X/z): every pair has 2^(A - P_i + P_j) 3^(i - j - K) < X/z."""
    k = len(cycle)
    p = prefix(a)
    ratio = Fraction(max(cycle)) / min(cycle)
    return all(
        pow23(p[k] - p[i] + p[j], i - j - k) < ratio for i in range(k) for j in range(k)
    )


def omega_below(cycle: list, a: list[int], s: int, t: int) -> bool:
    """Decide Omega < s/t: every pair (i, j) has (i - j - K) theta + A - P_i + P_j < s/t."""
    k = len(cycle)
    p = prefix(a)
    big = p[k]
    # t((i - j - K) theta + A - P_i + P_j) < s  iff  2^(s - t(A - P_i + P_j)) 3^(-t(i - j - K)) > 1
    return all(
        pow23(s - t * (big - p[i] + p[j]), -t * (i - j - k)) > 1
        for i in range(k)
        for j in range(k)
    )


def width_at_most(cycle: list, a: list[int], s: int, t: int) -> bool:
    """Decide W <= s/t with the cycle cut at its least element."""
    k = len(cycle)
    r = cycle.index(min(cycle))
    p = prefix(a[r:] + a[:r])
    # (i - j) theta - P_i + P_j <= s/t  iff  2^(s + t(P_i - P_j)) 3^(-t(i - j)) >= 1
    return all(
        pow23(s + t * (p[i] - p[j]), -t * (i - j)) >= 1
        for i in range(k + 1)
        for j in range(k + 1)
    )


def word_cycle(word: tuple[int, ...]) -> list[Fraction]:
    """Return the rational odd cycle of 3x + 1 with the given clocks."""
    k, big = len(word), sum(word)
    # x_0 (2^A - 3^K) = sum_i 3^(K - 1 - i) 2^(P_i)
    p = prefix(list(word))
    x0 = Fraction(sum(3 ** (k - 1 - i) * 2 ** p[i] for i in range(k)), 2**big - 3**k)
    xs = [x0]
    for ai in word[:-1]:
        xs.append((3 * xs[-1] + 1) / 2**ai)
    return xs


def main() -> int:
    """Run the checks."""
    args = evidence_parser(__doc__).parse_args()
    chk = Checker()
    print('1. Constants')
    chk.check('(12/5)^4 > 2^5, so log2(12/5) > 5/4', Fraction(12, 5) ** 4 > 2**5)
    chk.check(
        '5/4 > 11/10 and 5/2 > 12/5',
        Fraction(5, 4) > Fraction(11, 10) and Fraction(5, 2) > Fraction(12, 5),
    )
    qmax, xmax, kmax, amax = (60, 500, 5, 11) if args.quick else (200, 2000, 7, 14)
    print(
        f'2. Cycles of 3x + q for odd q < {qmax}, and rational cycles with K <= {kmax}, A <= {amax}'
    )
    found: dict[tuple[int, int], list[int]] = {}
    for q in range(1, qmax, 2):
        for x in range(1, xmax, 2):
            cyc = odd_cycle(x, q, 3, 10**9)
            if cyc is not None:
                found.setdefault((q, min(cyc)), cyc)
    ok = all(inequalities_hold(c, clocks(c, q, 3)) for (q, _), c in found.items())
    chk.check(
        f'Both inequalities on {len(found)} integer cycles of 3x + q',
        ok and len(found) > 100,
    )
    rational = 0
    ok = True
    for k in range(1, kmax + 1):
        for word in product(range(1, amax + 1), repeat=k):
            if sum(word) > amax or 2 ** sum(word) <= 3**k:
                continue
            xs = word_cycle(word)
            ok &= clocks(xs, 1, 3) == list(word) and inequalities_hold(xs, list(word))
            rational += 1
    chk.check(
        f'Both inequalities on {rational} rational cycles of 3x + 1',
        ok and rational > 0,
    )
    print('3. Integer cycles of 3x + 1')
    ones = [c for (q, _), c in found.items() if q == 1]
    chk.check('Only the cycle through 1 is found', ones == [[1]])
    chk.check(
        'It has Omega < 11/10, so the trivial cycle is excluded by hypothesis',
        omega_below([1], [2], 11, 10),
    )
    print('4. Controls')
    minus = [odd_cycle(x, -1, 3, 10**6) for x in (1, 5, 17)]
    ok = all(c is not None and omega_below_ratio(c, clocks(c, -1, 3)) for c in minus)
    chk.check(
        '3x - 1 cycles through 1, 5, 17 have Omega < log2(X/z)',
        ok and [len(c or []) for c in minus] == [1, 2, 7],
    )
    xs = word_cycle((2, 1, 2, 1, 2))
    chk.check(
        'The rational cycle (2, 1, 2, 1, 2) has denominator 13',
        {x.denominator for x in xs} == {13},
    )
    chk.check('It has Omega < 11/10', omega_below(xs, [2, 1, 2, 1, 2], 11, 10))
    chk.check('It has W <= 5/4', width_at_most(xs, [2, 1, 2, 1, 2], 5, 4))
    chk.check('Its spread X/z is below 12/5', max(xs) / min(xs) < Fraction(12, 5))
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
