#!/usr/bin/env python3
"""Exact checks for L14700 (the two-sided bound for n ln 2 - K ln 3).

Notation: alpha = log2 3 and Lambda = n ln 2 - K ln 3. The proof follows
sections 3 to 6 of the proof of L13505 with a case split at n/K = 19/12,
and it reads two of that proof's certificates more tightly for the
exponent 79/19. A = f(-25) = 73122192/9025 is the bound on the circle
of Lemma 4.2 there, and d_h = lcm(1, ..., h).

What is checked:

 1. The case split. 3^12000 > 2^19013, so alpha - 19/12 > 13/12000, and
    ln 2 * 13/12000 > 1/1500. Also 2 * 19/12 - 3 = 1/6, ln(4/3) > 1/4
    and ln 2 / 8230 > 2^(-53).
 2. The arithmetic of Proposition 5.1 of L13505, which the proof reuses
    on both sides: m > 2000, the two exponent comparisons and the
    constants of both cases.
 3. The exponent 79/19. Every even h from 4000 to 2^18 has
    64 * bitlength(d_h) <= 93 h, and 1.000081 (1 + 1/512 + 18/4096) is
    below (93/64) ln 2, so 2^m d_(2m) < 2^(125 m/32) for m >= 2000. The
    two exponent comparisons 2^12250 A^608 <= 251^2528 and
    (253 A)^608 2^12250 <= 251^3136 hold, m > 2000 still holds, and both
    constants exceed 2^(-53).
 4. The comparison with L328: the bound of clause (b) for
    |alpha - n/K| exceeds 1/(360 K^(143/10)) at K = 29 and not at K = 28.
 5. Instances. For every K up to 2 * 10^5, with the two integers n next
    to K alpha, |Lambda| > 2^(-53) K^(-79/19). The same holds at every
    convergent of alpha with denominator up to 2^2000, on both sides.

With --quick, check 3 stops the least common multiples at 2^14 and
check 5 stops at K = 10^4 and at denominators up to 2^300.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L14700_two_sided_log_bound/evidence/main.py

The full run takes under three minutes and the quick run a few seconds. The
program uses Python integers and fractions and the repository checker,
reads no input and writes no file. Exit status 0 means every check
passed. Logarithms are enclosed between two rationals by the series of
2 atanh(1/3) for ln 2 and of 2 atanh(1/5) for ln(3/2).

Checks 1 to 4 are the finite facts the proof uses beyond the
certificates of L13505; check 3 recomputes one of those certificates.
Check 5 tests the statement at small sizes; it does not reach sizes
above 2^8192, where the proof does the work.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from math import isqrt

from tools import Checker, evidence_parser

CIRCLE = Fraction(73122192, 9025)
LCM_START = 4000
LCM_END = 2**18
QUICK_LCM_END = 2**14
INSTANCES = 2 * 10**5
QUICK_INSTANCES = 10**4
CONVERGENT_BITS = 2000
QUICK_CONVERGENT_BITS = 300
LOG_BITS = 4500
FIXED_BITS = 192


def atanh_enclosure(base: int, bits: int) -> tuple[int, int]:
    """Enclose 2^bits * 2 atanh(1/base) between two integers."""
    scale = 2**bits
    lower = 0
    terms = 0
    power = base
    while power <= 4 * scale:
        lower += 2 * scale // ((2 * terms + 1) * power)
        power *= base * base
        terms += 1
    return lower, lower + terms + 1


def log_enclosures(bits: int) -> tuple[Fraction, Fraction, Fraction, Fraction]:
    """Return rational bounds (ln 2 low, ln 2 high, ln 3 low, ln 3 high)."""
    two_low, two_high = atanh_enclosure(3, bits)
    half_low, half_high = atanh_enclosure(5, bits)
    scale = 2**bits
    return (
        Fraction(two_low, scale),
        Fraction(two_high, scale),
        Fraction(two_low + half_low, scale),
        Fraction(two_high + half_high, scale),
    )


def prime_powers(limit: int) -> dict[int, int]:
    """Map every prime power q <= limit to its prime."""
    sieve = bytearray([1]) * (limit + 1)
    sieve[0:2] = b'\x00\x00'
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p * p :: p] = bytearray(len(sieve[p * p :: p]))
    powers = {}
    for p in range(2, limit + 1):
        if sieve[p]:
            q = p
            while q <= limit:
                powers[q] = p
                q *= p
    return powers


def check_case_split(checker: Checker, logs: tuple[Fraction, ...]) -> None:
    """Check 1: the facts of the split at n/K = 19/12."""
    ln2_low, _, ln3_low, ln3_high = logs
    checker.check('3^12000 > 2^19013, so alpha > 19013/12000', 3**12000 > 2**19013)
    checker.check(
        '19013/12000 - 19/12 = 13/12000',
        Fraction(19013, 12000) - Fraction(19, 12) == Fraction(13, 12000),
    )
    checker.check(
        'ln 2 * 13/12000 > 1/1500, so K ln 3 - n ln 2 > K/1500 when n/K <= 19/12',
        ln2_low * Fraction(13, 12000) > Fraction(1, 1500),
    )
    checker.check('2 * 19/12 - 3 = 1/6', 2 * Fraction(19, 12) - 3 == Fraction(1, 6))
    checker.check('ln(4/3) > 1/4', 2 * ln2_low - ln3_high > Fraction(1, 4))
    checker.check('ln 2 / 8230 > 2^(-53)', ln2_low / 8230 > Fraction(1, 2**53))
    checker.check('the enclosure of ln 3 is positive', ln3_low > 1)


def check_proposition_arithmetic(checker: Checker) -> None:
    """Check 2: the comparisons of Proposition 5.1 of L13505."""
    checker.check(
        '251^2000 < 2^8192 * 15^2000, so m > 2000', 251**2000 < 2**8192 * 15**2000
    )
    checker.check('70 * 7/1176 = 5/12', Fraction(70 * 7, 1176) == Fraction(5, 12))
    checker.check(
        '1 - 5/12 = 7/12 > 1/2', 1 - Fraction(5, 12) == Fraction(7, 12) > Fraction(1, 2)
    )
    checker.check('45/140 > 1/4', Fraction(45, 140) > Fraction(1, 4))
    checker.check('(15 * 8192)^2 < 2^34', (15 * 8192) ** 2 < 2**34)
    checker.check('(15 * 8192)^6 * 15^25 < 251^25', (15 * 8192) ** 6 * 15**25 < 251**25)
    checker.check(
        '45/(6 * 12250) > 2^(-11)', Fraction(45, 6 * 12250) > Fraction(1, 2**11)
    )
    checker.check('(8192 * 253)^2 < 2^42', (8192 * 253) ** 2 < 2**42)
    checker.check(
        '(8192 * 253)^6 * 15^31 < 251^31', (8192 * 253) ** 6 * 15**31 < 251**31
    )


def check_sharper_exponent(
    checker: Checker, logs: tuple[Fraction, ...], quick: bool
) -> None:
    """Check 3: the exponent 79/19 from the certificates read tightly."""
    ln2_low = logs[0]
    end = QUICK_LCM_END if quick else LCM_END
    powers = prime_powers(end)
    value = 1
    certified = True
    worst = Fraction(0)
    for h in range(2, end + 1):
        if h in powers:
            value *= powers[h]
        if h >= LCM_START and h % 2 == 0:
            bits = value.bit_length()
            certified = certified and 64 * bits <= 93 * h
            worst = max(worst, Fraction(bits, h))
    checker.check(
        f'64 * bitlength(d_h) <= 93 h for every even h from {LCM_START} to {end}',
        certified,
        f'largest ratio {worst} = {float(worst):.6f}',
    )
    tail = Fraction(1000081, 10**6) * (1 + Fraction(1, 512) + Fraction(18, 4096))
    checker.check(
        '1.000081 (1 + 1/512 + 18/4096) < (93/64) ln 2, the range above 2^18',
        tail < Fraction(93, 64) * ln2_low,
    )
    checker.check(
        'A = f(-25) = 53 * 67 * 55 * 65 * 60^2/(625 * 95^2) = 73122192/9025',
        Fraction(53 * 67 * 55 * 65 * 60**2, 625 * 95**2) == CIRCLE,
    )
    checker.check(
        'I nonzero: 2^12250 A^608 <= 251^2528, that is (2^(125/32) A)^19 <= lambda^79',
        2**12250 * CIRCLE**608 <= 251**2528,
    )
    checker.check(
        'I = 0: (253 A)^608 2^12250 <= 251^3136, that is (253 A)^19 <= lambda^98',
        (253 * CIRCLE) ** 608 * 2**12250 <= 251**3136,
    )
    checker.check(
        'lambda^2000 < 2^8192 for lambda = 251/2^(125/32), so m > 2000',
        251**64000 < 2 ** (8192 * 32 + 125 * 2000),
    )
    checker.check(
        'I nonzero: (45/140) (2^(125/32) A)^(-2) > 2^(-53)',
        Fraction(45, 140) ** 16 * 2 ** (53 * 16) > 2**125 * CIRCLE**32,
    )
    checker.check(
        'I = 0: (45/73500) (253 A)^(-2) > 2^(-53)',
        73500 * (253 * CIRCLE) ** 2 < 45 * 2**53,
    )
    checker.check('79/19 < 25/6', Fraction(79, 19) < Fraction(25, 6))


def check_comparison_with_rhin(checker: Checker, logs: tuple[Fraction, ...]) -> None:
    """Check 4: where 2^(-53) K^(-31/6)/ln 2 exceeds 1/(360 K^(143/10))."""
    ln2_low, ln2_high = logs[0], logs[1]
    # the new bound exceeds the old one exactly when 360^15 K^137 > 2^795 (ln 2)^15
    checker.check(
        'K = 29: 2^(-53) K^(-31/6)/ln 2 > 1/(360 K^(143/10))',
        2**795 * ln2_high**15 < 360**15 * 29**137,
    )
    checker.check(
        'K = 28: 2^(-53) K^(-31/6)/ln 2 < 1/(360 K^(143/10))',
        2**795 * ln2_low**15 > 360**15 * 28**137,
    )


def exceeds_bound(low: int, scale_bits: int, size: int) -> bool:
    """Return whether low / 2^scale_bits > 2^(-53) size^(-79/19)."""
    return low > 0 and low**19 * size**79 * 2**1007 > 2 ** (19 * scale_bits)


def check_instances(checker: Checker, logs: tuple[Fraction, ...], quick: bool) -> None:
    """Check 5: the bound at small K on both sides and at convergents."""
    ln2_low, ln2_high, ln3_low, ln3_high = logs
    scale = 2**FIXED_BITS
    l2_low = ln2_low.numerator * scale // ln2_low.denominator
    l2_high = -(-ln2_high.numerator * scale // ln2_high.denominator)
    l3_low = ln3_low.numerator * scale // ln3_low.denominator
    l3_high = -(-ln3_high.numerator * scale // ln3_high.denominator)
    limit = QUICK_INSTANCES if quick else INSTANCES
    holds = True
    worst = {1: None, -1: None}
    for size in range(1, limit + 1):
        below = (size * l3_low) // l2_high
        if (size * l3_high) // l2_low != below:
            holds = False
            break
        # n = below gives Lambda < 0, n = below + 1 gives Lambda > 0
        negative = size * l3_low - below * l2_high
        positive = (below + 1) * l2_low - size * l3_high
        holds = holds and exceeds_bound(negative, FIXED_BITS, size)
        holds = holds and exceeds_bound(positive, FIXED_BITS, size)
        for sign, low in ((-1, negative), (1, positive)):
            if worst[sign] is None or size * low < worst[sign][0]:
                worst[sign] = (size * low, size)
    detail = ', '.join(
        f'{"Lambda > 0" if sign > 0 else "Lambda < 0"}: least K|Lambda| = '
        f'{worst[sign][0] / scale:.6g} at K = {worst[sign][1]}'
        for sign in (1, -1)
    )
    checker.check(
        f'|Lambda| > 2^(-53) K^(-79/19) for 1 <= K <= {limit}, both neighbours of K alpha',
        holds,
        detail,
    )
    cap = 2 ** (QUICK_CONVERGENT_BITS if quick else CONVERGENT_BITS)
    low = ln3_low / ln2_high
    high = ln3_high / ln2_low
    a, b, c, d = low.numerator, low.denominator, high.numerator, high.denominator
    previous_p, previous_q, p, q = 1, 0, a // b, 1
    count = 0
    holds = True
    sides = set()
    while q <= cap:
        if b == 0 or d == 0 or a // b != c // d:
            holds = False
            break
        lower_part = q * ln3_low - p * ln2_high
        upper_part = p * ln2_low - q * ln3_high
        gap = max(lower_part, upper_part)
        sides.add(lower_part > 0)
        holds = holds and gap > 0 and gap**19 * q**79 * 2**1007 > 1
        count += 1
        a, b = b, a - (a // b) * b
        c, d = d, c - (c // d) * d
        if b == 0 or d == 0 or a // b != c // d:
            holds = False
            break
        digit = a // b
        previous_p, previous_q, p, q = (
            p,
            q,
            digit * p + previous_p,
            digit * q + previous_q,
        )
    checker.check(
        f'|Lambda| > 2^(-53) q^(-79/19) at all {count} convergents p/q with q <= {cap.bit_length() - 1} bits, on both sides',
        holds and sides == {True, False},
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    logs = log_enclosures(LOG_BITS)
    check_case_split(checker, logs)
    check_proposition_arithmetic(checker)
    check_sharper_exponent(checker, logs, args.quick)
    check_comparison_with_rhin(checker, logs)
    check_instances(checker, logs, args.quick)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
