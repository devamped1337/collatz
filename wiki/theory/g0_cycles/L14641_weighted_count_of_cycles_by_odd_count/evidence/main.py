#!/usr/bin/env python3
"""Exact checks for L14641 (a weighted count of cycles by odd count).

Notation: theta = log2 3, n(K) = ceil(K theta), eta(K) = n(K) - K theta,
N_K is the number of nontrivial cycles of the shortcut map with K odd
elements. The margin bound is S = 99254/100000 (L13628 (1a)).

What is checked:

 1. The constants of the statement. ln 2 < 69315/100000, because a partial
    sum of the exponential series at that point exceeds 2; then
    S * 69315/100000 < 688/1000, S * 8230 < 8169, S * 57 < 57, and
    S / 2 = 49627/100000.
 2. The chain of the proof on small odd counts. With an enclosure of
    theta of width 2^-200, for every K <= 20000 (5000 with --quick):
    n(K) = ceil(K theta) is decided by the bit length of 3^K, eta(K) lies
    above 1/(8230 K) and, since K <= 2^48, above 1/(57 K), and
    S / min(eta(k) : k <= X) is below 57 X, 8169 X and
    0.688 * 2^53 * X^(25/6) for every X in the range. As a control,
    eta(K) < 1/K holds in the range exactly at K = 1, 3, 5, 17, 41, 306
    and 15601, so the linear bounds have the right order.
 3. The exponent of the comparison: (31/6)(19/20) = 589/120.

Both modes take a few seconds. No nontrivial integer cycle is known, so
N_K is not tested. The inputs L13505 (b), its Corollary 6.2 and L13628
are taken as stated; check 2 only tests them on small K. There eta(K)
lies far above 1/(8230 K), so check 2 would also pass with a much
smaller constant in place of 8230: it is a consistency check of the
chain, not a test of that constant.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser, log2_enclosure

S = Fraction(99254, 100000)
LN2_HI = Fraction(69315, 100000)

THETA_LO, THETA_HI = log2_enclosure(3, 200)


def exp_lower(x: Fraction, terms: int) -> Fraction:
    """Return a partial sum of the exponential series, a lower bound for e^x when x > 0."""
    total, term = Fraction(0), Fraction(1)
    for j in range(terms):
        total += term
        term = term * x / (j + 1)
    return total


def main() -> int:
    """Run the checks."""
    args = evidence_parser(__doc__).parse_args()
    chk = Checker()
    print('1. Constants')
    chk.check('ln 2 < 0.69315 since e^0.69315 > 2', exp_lower(LN2_HI, 30) > 2)
    chk.check('0.99254 ln 2 < 0.688', Fraction(688, 1000) > S * LN2_HI)
    chk.check('0.99254 * 8230 < 8169', S * 8230 < 8169)
    chk.check('0.99254 * 57 < 57', S * 57 < 57)
    chk.check('0.99254 / 2 = 0.49627', Fraction(49627, 100000) == S / 2)
    kmax = 5000 if args.quick else 20000
    print(f'2. Odd counts K <= {kmax}')
    ceil_ok = sixty_ok = small_ok = count_ok = True
    eta_min = None
    for k in range(1, kmax + 1):
        n = (3**k).bit_length()
        ceil_ok &= (k * THETA_HI).__floor__() + 1 == n == (k * THETA_LO).__floor__() + 1
        # a lower bound for eta(K) = n - K theta
        eta_lo = n - k * THETA_HI
        small_ok &= eta_lo * 8230 * k > 1
        sixty_ok &= eta_lo * 57 * k > 1
        eta_min = eta_lo if eta_min is None else min(eta_min, eta_lo)
        count = S / eta_min
        x = Fraction(k)
        count_ok &= count < 57 * x and count < 8169 * x
        count_ok &= count**6 < (Fraction(688, 1000) * 2**53) ** 6 * x**25
    chk.check('n(K) = ceil(K theta) agrees with the bit length of 3^K', ceil_ok)
    chk.check('eta(K) > 1/(8230 K)', small_ok)
    chk.check('eta(K) > 1/(57 K)', sixty_ok)
    chk.check('S / min eta below 57 X, 8169 X and 0.688 2^53 X^(25/6)', count_ok)
    # eta(K) K < 1 decided at both ends of the enclosure
    below = [
        k for k in range(1, kmax + 1) if ((3**k).bit_length() - k * THETA_LO) * k < 1
    ]
    above = [
        k for k in range(1, kmax + 1) if ((3**k).bit_length() - k * THETA_HI) * k < 1
    ]
    rungs = [k for k in (1, 3, 5, 17, 41, 306, 15601) if k <= kmax]
    chk.check(
        'Control: eta(K) < 1/K exactly at K = 1, 3, 5, 17, 41, 306, 15601',
        below == above == rungs,
    )
    print('3. Comparison')
    chk.check(
        '(31/6)(19/20) = 589/120',
        Fraction(31, 6) * Fraction(19, 20) == Fraction(589, 120),
    )
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
