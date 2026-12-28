#!/usr/bin/env python3
"""Exact checks for L14640 (cycles excluded by their boundary count).

Notation: a cycle of the shortcut map T has A elements, K of them odd, with
gcd(A, K) = 1; b_i is the parity of its i-th element, k_i counts the odd
elements among the first i, J = {-K i mod A : b_i = 1} and d is the number
of boundaries of J in Z/A. theta = log2 3, c = 158497/100000 and
eta = A - K theta. The criterion of the proof for a row (K0, d, u/q, eta0)
is: gcd(u, q) = 1, q^2 |K/A - u/q| < 1 for every K/A in
(alpha (1 - eta0/A0), alpha), kappa = 1 - 3 c d^2 / (2q) > 0, and
A0 kappa > d (c q + 55 + (31/6)(bitlength(A0) + 1)) >= (31/6) d, where
A0 is the least A with 2^A > 3^K0 and alpha = 1/theta.

What is checked (section numbers are those of the proof page):

 1. The constants. An enclosure of log2 3 of width 2^-200 lies below c.
    The least totals at K0 = 12276, 2^16, 2^18, 2^19 and 72057431991 are
    19457, 103873, 415489, 830977 and 114208327604, by the enclosure and,
    for the first four, by the bit length of 3^K0. Both margins are
    below 1.
 2. Section 5, the five rows of the statement: the criterion holds for
    each row with the fraction of the table, by exact rational
    arithmetic.
 3. Controls. The criterion fails for d = 6 at K0 = 12276 with 41/65,
    for d = 14 at K0 = 2^17 with 306/485, and for a fraction not in
    lowest terms.
 4. Section 2, the boundary count. On every binary word of length A <= 14
    with gcd(A, K) = 1 the count d equals #{i : b_i != b_(i + ell)} with
    ell = K^(-1) mod A, and d is even and at least 2.
 5. Section 2, the discrepancy. On the same words, for every coprime u/q
    with q <= A and q^2 |K/A - u/q| < 1 and every start,
    |k_i - i K/A| < 3 d A / (2q) + q for 0 <= i < A.
 6. Section 4, the windows. On the same words, for window lengths
    1, 2, 3 and 5, the windows of adjacent residues r and r + 1 differ at
    most d L times around Z/A.
 7. Section 3, the heights. On every rational cycle of a word of length
    A <= 14 with 2^A > 3^K, x_i <= (2^A / 3^K)(3^(k_i) / 2^i) z from the
    least element z, with equality at some phase.

With --quick, checks 4 to 7 stop at length 12. The full run takes
about a minute.

No nontrivial integer cycle is known, so the exclusion itself is not
tested. The inputs L13505, L13628 and L46 are taken as stated.
"""

from __future__ import annotations

from collections.abc import Iterator
from fractions import Fraction
from itertools import product
from math import gcd

from tools import Checker, evidence_parser, log2_enclosure

#: the constant c of the proof, above log2 3
C = Fraction(158497, 100000)
#: bounds on the margin eta of one cycle: L13628 (1a) and (1b)
ETA_ALL = Fraction(99254, 100000)
ETA_H68 = Fraction(15091, 100000)
#: least odd counts: L13628 (1a), and L46 (T7) under (H68)
K_ALL = 12276
K_H68 = 72_057_431_991
#: the rows of the statement: name, K0, d, u, q, eta0
ROWS = (
    ('every K', K_ALL, 5, 41, 65, ETA_ALL),
    ('K >= 2^16', 2**16, 13, 306, 485, ETA_ALL),
    ('K >= 2^18', 2**18, 14, 306, 485, ETA_ALL),
    ('K >= 2^19', 2**19, 20, 665, 1054, ETA_ALL),
    ('every K under (H68)', K_H68, 356, 190537, 301994, ETA_H68),
)

THETA_LO, THETA_HI = log2_enclosure(3, 200)


def least_total(k: int) -> int:
    """Return the least A with 2^A > 3^k, which is floor(k theta) + 1."""
    lo, hi = (k * THETA_LO).__floor__(), (k * THETA_HI).__floor__()
    if lo != hi:
        raise ValueError(f'enclosure too wide at {k}')
    return lo + 1


def row_holds(k0: int, d: int, u: int, q: int, eta0: Fraction) -> bool:
    """Decide the criterion of section 5 for every total A >= least_total(k0)."""
    if gcd(u, q) != 1:
        return False
    a0 = least_total(k0)
    # K/A lies in (alpha (1 - eta0/A0), alpha)
    lower = (1 / THETA_HI) * (1 - eta0 / a0)
    upper = 1 / THETA_LO
    dist = max(Fraction(u, q) - lower, upper - Fraction(u, q))
    kappa = 1 - 3 * C * d * d / (2 * q)
    # log2 K < bitlength(A0) + 1 on the first bracket [A0, 2 A0)
    rhs = d * (C * q + 55 + Fraction(31, 6) * (a0.bit_length() + 1))
    return q * q * dist < 1 and kappa > 0 and a0 * kappa > rhs >= Fraction(31, 6) * d


def boundary_count(bits: tuple[int, ...], k: int) -> int:
    """Count the boundaries of J = {-k i mod A : b_i = 1} in Z/A."""
    a = len(bits)
    member = [0] * a
    for i, b in enumerate(bits):
        if b:
            member[(-k * i) % a] = 1
    return sum(member[r] != member[(r + 1) % a] for r in range(a))


def close_fractions(k: int, a: int) -> list[tuple[int, int]]:
    """Return the coprime u/q with q <= a and q^2 |k/a - u/q| < 1."""
    out = []
    for q in range(1, a + 1):
        for u in range(k * q // a - 1, k * q // a + 3):
            if gcd(u, q) == 1 and q * abs(k * q - u * a) < a:
                out.append((u, q))
    return out


def coprime_words(amax: int) -> Iterator[tuple[tuple[int, ...], int]]:
    """Yield every binary word of length 2..amax with 0 < K < A and gcd(A, K) = 1."""
    for a in range(2, amax + 1):
        for bits in product((0, 1), repeat=a):
            k = sum(bits)
            if 0 < k < a and gcd(a, k) == 1:
                yield bits, k


def word_lemmas(chk: Checker, amax: int) -> None:
    """Test the boundary identity, the discrepancy and the window count."""
    words = identity_ok = discrepancy_ok = windows_ok = 0
    worst = Fraction(0)
    for bits, k in coprime_words(amax):
        a = len(bits)
        words += 1
        d = boundary_count(bits, k)
        ell = pow(k, -1, a)
        alt = sum(bits[i] != bits[(i + ell) % a] for i in range(a))
        identity_ok += d == alt and d % 2 == 0 and d >= 2
        # |k_i - iK/A| < (3dA + 2q^2)/(2q), compared as integers
        ok = True
        for _, q in close_fractions(k, a):
            rhs = a * (3 * d * a + 2 * q * q)
            for start in range(a):
                count = 0
                for i in range(a):
                    lhs = 2 * q * abs(a * count - i * k)
                    ok &= lhs < rhs
                    worst = max(worst, Fraction(lhs, rhs))
                    count += bits[(start + i) % a]
        discrepancy_ok += ok
        # the phase of residue -s is s ell, so adjacent s are adjacent residues
        ok = True
        for length in (1, 2, 3, 5):
            changes = 0
            for s in range(a):
                i, j = (s * ell) % a, ((s + 1) * ell) % a
                wi = tuple(bits[(i + t) % a] for t in range(length))
                wj = tuple(bits[(j + t) % a] for t in range(length))
                changes += wi != wj
            ok &= changes <= d * length
        windows_ok += ok
    chk.check(
        f'd = #(b_i != b_(i+ell)), even and >= 2, on {words} words',
        identity_ok == words > 0,
    )
    chk.check(
        f'Discrepancy below 3dA/(2q) + q on {words} words',
        discrepancy_ok == words,
        f'largest ratio {worst}',
    )
    chk.check(
        f'Adjacent windows change at most dL times on {words} words',
        windows_ok == words,
    )


def rational_cycle_heights(chk: Checker, amax: int) -> None:
    """Check x_i <= (2^A/3^K)(3^k_i/2^i) z exactly on rational cycles."""
    ok = tight = True
    cycles = 0
    for a in range(2, amax + 1):
        for bits in product((0, 1), repeat=a):
            k = sum(bits)
            if k == 0 or 2**a <= 3**k:
                continue
            # 2^A x_A = 3^K x_0 + sum over odd steps j of 3^(odd steps after j) 2^j
            num = sum(3 ** sum(bits[j + 1 :]) * 2**j for j in range(a) if bits[j])
            xs = [Fraction(num, 2**a - 3**k)]
            for b in bits[:-1]:
                xs.append((3 * xs[-1] + 1) / 2 if b else xs[-1] / 2)
            r = xs.index(min(xs))
            xs, rot = xs[r:] + xs[:r], bits[r:] + bits[:r]
            cycles += 1
            ki, equal = 0, False
            for i in range(a):
                bound = Fraction(2**a * 3**ki, 3**k * 2**i) * xs[0]
                ok &= xs[i] <= bound
                equal |= xs[i] == bound
                ki += rot[i]
            tight &= equal
    chk.check(
        f'x_i <= (2^A/3^K)(3^k_i/2^i) z on {cycles} rational cycles', ok and cycles > 0
    )
    chk.check('Equality holds at some phase of each of them', tight)


def main() -> int:
    """Run the checks."""
    args = evidence_parser(__doc__).parse_args()
    chk = Checker()
    print('1. Constants')
    chk.check(
        'The enclosure of log2 3 lies in (19/12, c)',
        Fraction(19, 12) < THETA_LO <= THETA_HI < C,
    )
    totals = {K_ALL: 19457, 2**16: 103873, 2**18: 415489, 2**19: 830977}
    chk.check(
        'Least totals at the floors of rows (a) to (d)',
        all(least_total(k) == a for k, a in totals.items()),
    )
    chk.check(
        'They agree with the bit lengths of 3^K0',
        all((3**k).bit_length() == a for k, a in totals.items()),
    )
    chk.check(
        'Least total at K = 72057431991 is 114208327604',
        least_total(K_H68) == 114_208_327_604,
    )
    chk.check('Both margins are below 1', ETA_H68 < ETA_ALL < 1)
    print('2. Rows')
    for name, k0, d, u, q, eta0 in ROWS:
        chk.check(f'Row {name}: d <= {d} with {u}/{q}', row_holds(k0, d, u, q, eta0))
    print('3. Controls')
    chk.check(
        'd = 6 fails at K0 = 12276 with 41/65', not row_holds(K_ALL, 6, 41, 65, ETA_ALL)
    )
    chk.check(
        'd = 14 fails at K0 = 2^17 with 306/485',
        not row_holds(2**17, 14, 306, 485, ETA_ALL),
    )
    chk.check(
        'A fraction not in lowest terms is refused',
        not row_holds(K_ALL, 2, 82, 130, ETA_ALL),
    )
    amax = 12 if args.quick else 14
    print(f'4 to 6. Words of length at most {amax}')
    word_lemmas(chk, amax)
    print(f'7. Rational cycles of length at most {amax}')
    rational_cycle_heights(chk, amax)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
