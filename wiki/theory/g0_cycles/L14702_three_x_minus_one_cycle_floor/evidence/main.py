#!/usr/bin/env python3
"""Exact checks for L14702 (cycles of 3x - 1 on the positive integers).

The map is U(x) = x/2 for even x and (3x - 1)/2 for odd x on the positive
integers. A cycle has n elements, K odd elements and least element z;
alpha = log2 3. The bound N = 2^30 is the verified range of clause (b).

What is checked:

 1. The three known cycles, through 1, 5 and 17. Each satisfies
    0 < K ln 3 - n ln 2 < K/(3z - 1) and the ceilings
    3z - 1 < 57 K^2/ln 2 < 8230 K^2/ln 2, and the odd successor map
    x -> (3x - 1)/2^v agrees with U on them.
 2. The verified range. Every odd x with 3 <= x < N, other than 5 and
    17, has an odd iterate below x; 5 and 17 return to themselves first.
    The scan follows the odd successor (3x - 1)/2^v in 64-bit integers
    and fails if a value could exceed 2^62. Below 2^16 the same is
    checked by iterating U itself with Python integers.
 3. The bound on K. With eps = 1/(ln 2 (3N - 1)), the least K with
    2 K^2 > ln 2 (3N - 1) is 33413, and among the convergents p/q of
    alpha with q < 33413 exactly one, 50508/31867, lies below alpha
    with alpha - p/q < eps.
 4. The join with L15011 (a). At the cell (A, K) = (50508, 31867), with
    D = 3^K - 2^A and rho_minus = sum_(j<K) 3^(K-1-j) 2^floor(jA/K), the
    number Q = floor(rho_minus/D) of L15011 is 1054720842, below 2^30.

With --quick, check 2 stops at 2^24; checks 1, 3 and 4 are unchanged, so
a quick run does not establish clause (b).

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L14702_three_x_minus_one_cycle_floor/evidence/main.py

The full run takes under two minutes and the quick run a few seconds. The
program uses numpy for the scan of check 2, Python integers and fractions
elsewhere, and the repository checker. It reads no input and writes no
file. Exit status 0 means every check passed. Logarithms are enclosed
between two rationals by the series of 2 atanh(1/3) for ln 2 and of
2 atanh(1/5) for ln(3/2).

Check 2 is the finite computation behind clause (b), and check 3 the one
behind clause (c). Clause (a) is a proof with no finite input beyond
those of L14701; check 1 tests it on the known cycles. Check 4 is not
used by the statement; it is the computation behind the remark on the card
that the case K = 31867 is excluded by joining clause (b) with L15011 (a).
"""

from __future__ import annotations

import sys
from fractions import Fraction

import numpy as np

from tools import Checker, evidence_parser

RANGE_BITS = 30
QUICK_RANGE_BITS = 24
SMALL_BITS = 16
CHUNK = 2**22
GUARD = 2**62
KNOWN_MINIMA = (1, 5, 17)
LEGENDRE_FLOOR = 33413
EXCEPTIONAL = (50508, 31867)
LOG_BITS = 256
EXCEPTIONAL_Q = 1054720842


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


def step(x: int) -> int:
    """Apply U once."""
    return x // 2 if x % 2 == 0 else (3 * x - 1) // 2


def check_known_cycles(checker: Checker, logs: tuple[Fraction, ...]) -> None:
    """Check 1: the cycles through 1, 5 and 17."""
    ln2_low, ln2_high, ln3_low, ln3_high = logs
    for z in KNOWN_MINIMA:
        cycle = [z]
        x = step(z)
        while x != z and len(cycle) < 1000:
            cycle.append(x)
            x = step(x)
        n = len(cycle)
        count = sum(1 for y in cycle if y % 2)
        least = min(cycle)
        margin_low = count * ln3_low - n * ln2_high
        margin_high = count * ln3_high - n * ln2_low
        odd = [y for y in cycle if y % 2]
        successors = all(
            (3 * y - 1) // ((3 * y - 1) & -(3 * y - 1)) in odd for y in odd
        )
        checker.check(
            f'the cycle through {z}: n = {n}, K = {count}, least element {least}, '
            f'0 < K ln 3 - n ln 2 < K/(3z - 1), 3z - 1 < 57 K^2/ln 2',
            x == z
            and least == z
            and margin_low > 0
            and margin_high < Fraction(count, 3 * z - 1)
            and (3 * z - 1) * ln2_high < 57 * count * count
            and successors,
        )


def scan(bits: int) -> tuple[bool, list[int], int, int]:
    """Check 2: every odd start below 2^bits falls below itself or returns."""
    limit = 2**bits
    returns: list[int] = []
    guarded = True
    largest = 0
    longest = 0
    for start in range(1, limit, 2 * CHUNK):
        base = np.arange(start, min(start + 2 * CHUNK, limit), 2, dtype=np.int64)
        x = base.copy()
        steps = 0
        while x.size:
            if int(x.max()) >= GUARD // 3:
                guarded = False
                return guarded, returns, largest, longest
            t = 3 * x - 1
            largest = max(largest, int(t.max()))
            x = t // (t & -t)
            steps += 1
            equal = x == base
            if equal.any():
                returns.extend(int(v) for v in base[equal])
            keep = (x > base) & ~equal
            x, base = x[keep], base[keep]
        longest = max(longest, steps)
    return guarded, sorted(returns), largest, longest


def small_scan(bits: int) -> bool:
    """Check 2 below 2^bits by iterating U with Python integers."""
    for n in range(3, 2**bits, 2):
        x = step(n)
        while x > n:
            x = step(x)
        if x == n and n not in KNOWN_MINIMA:
            return False
        if x < n and n in KNOWN_MINIMA:
            return False
    return True


def check_range(checker: Checker, quick: bool) -> None:
    """Check 2: the verified range of least elements."""
    bits = QUICK_RANGE_BITS if quick else RANGE_BITS
    guarded, returns, largest, longest = scan(bits)
    checker.check(
        f'no value of the scan below 2^{bits} reaches 2^62',
        guarded,
        f'largest value {largest}',
    )
    checker.check(
        f'every odd x < 2^{bits} other than 1, 5, 17 has an odd iterate below x',
        guarded and returns == list(KNOWN_MINIMA),
        f'returns {returns}, at most {longest} odd steps',
    )
    print(
        f'  scan below 2^{bits}: largest value {largest}, at most {longest} odd steps'
    )
    checker.check(
        f'below 2^{SMALL_BITS} the same by iterating U: only 5 and 17 return to themselves',
        small_scan(SMALL_BITS),
    )


def check_legendre(checker: Checker, logs: tuple[Fraction, ...]) -> None:
    """Check 3: the least K allowed by Legendre's criterion at z >= 2^30."""
    ln2_low, ln2_high, ln3_low, ln3_high = logs
    width = 3 * 2**RANGE_BITS - 1
    # 2 K^2 > ln 2 (3N - 1) is decided by the enclosure at both ends
    below = ln2_low * width > 2 * (LEGENDRE_FLOOR - 1) ** 2
    above = ln2_high * width < 2 * LEGENDRE_FLOOR**2
    checker.check(
        f'2 * {LEGENDRE_FLOOR - 1}^2 <= ln 2 (3 * 2^30 - 1) < 2 * {LEGENDRE_FLOOR}^2',
        below and above,
    )
    low, high = ln3_low / ln2_high, ln3_high / ln2_low
    a, b, c, d = low.numerator, low.denominator, high.numerator, high.denominator
    previous_p, previous_q, p, q = 1, 0, a // b, 1
    found = []
    decided = True
    while q < LEGENDRE_FLOOR:
        if b == 0 or d == 0 or a // b != c // d:
            decided = False
            break
        # alpha - p/q < eps exactly when (q ln 3 - p ln 2)(3N - 1) < q
        least = (q * ln3_low - p * ln2_high) * width
        most = (q * ln3_high - p * ln2_low) * width
        if most < 0:
            pass
        elif most < q and least > 0:
            found.append((p, q))
        elif not least >= q:
            decided = False
        a, b = b, a - (a // b) * b
        c, d = d, c - (c // d) * d
        if b == 0 or d == 0 or a // b != c // d:
            decided = False
            break
        digit = a // b
        previous_p, previous_q, p, q = (
            p,
            q,
            digit * p + previous_p,
            digit * q + previous_q,
        )
    checker.check(
        f'the only convergent p/q < alpha with q < {LEGENDRE_FLOOR} and alpha - p/q < eps is 50508/31867',
        decided and found == [EXCEPTIONAL],
        f'found {found}',
    )


def check_join(checker: Checker) -> None:
    """Check 4: the number Q of L15011 at the exceptional cell."""
    length, count = EXCEPTIONAL
    gap = 3**count - 2**length
    rho_minus = 0
    for j in range(count):
        rho_minus = 3 * rho_minus + 2 ** (j * length // count)
    q_value = rho_minus // gap
    checker.check(
        f'at the cell ({length}, {count}) Q = floor(rho_minus/D) is {EXCEPTIONAL_Q} < 2^30',
        gap > 0 and q_value == EXCEPTIONAL_Q < 2**RANGE_BITS,
        f'Q = {q_value}',
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    logs = log_enclosures(LOG_BITS)
    check_known_cycles(checker, logs)
    check_range(checker, args.quick)
    check_legendre(checker, logs)
    check_join(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
