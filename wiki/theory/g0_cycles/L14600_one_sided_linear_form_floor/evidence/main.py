"""Check the constants of L14600 and test its three clauses on exact cases.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L14600_one_sided_linear_form_floor/evidence/main.py
It takes a few seconds; --quick tests fewer values of K. Integer arithmetic only.

Logarithms enter only through integer enclosures lo/2^P < ln x < hi/2^P,
built from the series ln 2 = 2 atanh(1/3) and ln(3/2) = 2 atanh(1/5) with
every rounding and the tail bounded explicitly. Every comparison below is
an exact comparison of integers.

The program checks:

- the constants of the proof: 256/243 > 421/400, ln(256/243) > 1/20,
  ln 2 > 2/3, ln 2/(2^32 + 2) > 2^(-33), 3^50 > 2^79, 4^13 > 2^24,
  79^133 >= 2^84 50^133, and the two exponent comparisons above the cap;
- the comparison 29^274 79^399 >= 2^1590 50^399 behind the remark that
  L13505(b) gives Lambda > n^(-133/10) once K >= 29;
- clauses (a) to (c), and the sector bound of L2921 in the coordinates
  n, K that the proof of clause (c) uses, at every K from 1 to 3000 (600
  with --quick), for the three least n with n ln 2 > K ln 3;
- clauses (b) and (c) at every upper convergent p/q of log_2 3 with
  q < 2^400, whose continued fraction is computed from the enclosures;
- that every partial quotient so computed is below 2^32, which agrees
  with the digit clause of L2920 on this range (it is not that clause's
  certificate, which reaches the cap);
- a control: at the upper convergent 485/306 the bound ln 2/(2K), which
  holds at every n/K that is not a convergent, fails, so the digit clause
  is needed in clause (b).

The sector bound beyond the tested range and clause (b) up to the cap
rest on L2921 and L2920; no program reaches K above 2^400.
"""

from __future__ import annotations

from tools import Checker, evidence_parser

P = 1100
TERMS = 360
CAP_EXP = 327680


def atanh_scaled(m: int) -> tuple[int, int]:
    """Return integers lo, hi with lo < 2^P atanh(1/m) < hi."""
    total = 0
    for j in range(TERMS):
        total += (1 << P) // ((2 * j + 1) * m ** (2 * j + 1))
    # each floor loses less than one; the tail is below m^-(2 TERMS + 1)
    tail = -(-(1 << P) // m ** (2 * TERMS + 1))
    return total, total + TERMS + tail + 1


A3 = atanh_scaled(3)
A5 = atanh_scaled(5)
LN2 = (2 * A3[0], 2 * A3[1])
LN3 = (2 * A3[0] + 2 * A5[0], 2 * A3[1] + 2 * A5[1])
ONE = 1 << P


def lam_lo(n: int, k: int) -> int:
    """Return a lower bound for 2^P (n ln 2 - k ln 3)."""
    return n * LN2[0] - k * LN3[1]


def lam_hi(n: int, k: int) -> int:
    """Return an upper bound for 2^P (n ln 2 - k ln 3)."""
    return n * LN2[1] - k * LN3[0]


def clauses_hold(n: int, k: int) -> tuple[bool, str]:
    """Test every clause of L14600 that applies to (n, k)."""
    low = lam_lo(n, k)
    if low <= 0:
        return False, 'enclosure does not certify a positive Lambda'
    if 5 * n >= 8 * k:
        # clause (a): Lambda > K/100
        if not 100 * low > k * ONE:
            return False, 'clause (a)'
    else:
        # clause (b): Lambda > ln 2/((2^32 + 2) K)
        if not low * (2**32 + 2) * k > LN2[1]:
            return False, 'clause (b)'
        # sector bound of L2921 used for clause (c): Lambda^3 > 2^(-3 18433) K^(-14)
        if not low**3 * 2 ** (3 * 18433) * k**14 > ONE**3:
            return False, 'sector bound of L2921'
    if k >= 4:
        # clause (c): Lambda > 2^(-9) K^(-14) and Lambda^10 n^133 > 1
        if not low * 512 * k**14 > ONE:
            return False, 'clause (c), first bound'
        if not low**10 * n**133 > ONE**10:
            return False, 'clause (c), second bound'
    return True, ''


def check_constants(chk: Checker) -> None:
    """Check every fixed comparison the proof uses."""
    chk.check('ln 2 enclosure is narrow', LN2[1] - LN2[0] < 2 ** (P - 1000))
    chk.check('ln 3 enclosure is narrow', LN3[1] - LN3[0] < 2 ** (P - 1000))
    chk.check('256/243 > 421/400', 256 * 400 > 421 * 243)
    chk.check(
        'ln(256/243) > 1/20 from the enclosures', 20 * (8 * LN2[0] - 5 * LN3[1]) > ONE
    )
    chk.check('ln 2 > 2/3', 3 * LN2[0] > 2 * ONE)
    chk.check('2^34 > 3 (2^32 + 2)', 2**34 > 3 * (2**32 + 2))
    chk.check('ln 2/(2^32 + 2) > 2^(-33)', LN2[0] * 2**33 > (2**32 + 2) * ONE)
    chk.check('3^2 > 2^3, so log_2 3 > 3/2', 3**2 > 2**3)
    chk.check('3^50 > 2^79, so log_2 3 > 79/50', 3**50 > 2**79)
    chk.check('3^5 < 2^8, so log_2 3 < 8/5', 3**5 < 2**8)
    chk.check('4^13 > 2^24', 4**13 > 2**24)
    chk.check('79^133 >= 2^84 50^133', 79**133 >= 2**84 * 50**133)
    chk.check(
        'comparison remark: 29^274 79^399 >= 2^1590 50^399',
        29**274 * 79**399 >= 2**1590 * 50**399,
    )
    # above the cap, log_2 K > CAP_EXP + 1
    chk.check('28 (327681) > 3 (18424)', 28 * (CAP_EXP + 1) > 3 * 18424)
    chk.check('259 (327681) > 30 (18433)', 259 * (CAP_EXP + 1) > 30 * 18433)


def check_small(chk: Checker, kmax: int) -> None:
    """Test every clause at the three least admissible n for each K."""
    failures: list[str] = []
    tested = 0
    for k in range(1, kmax + 1):
        n0 = (3**k).bit_length()
        for n in (n0, n0 + 1, n0 + 2):
            ok, why = clauses_hold(n, k)
            tested += 1
            if not ok:
                failures.append(f'(n, K) = ({n}, {k}): {why}')
    detail = '; '.join(failures[:5])
    chk.check(
        f'clauses (a) to (c) at {tested} pairs with K <= {kmax}', not failures, detail
    )


def continued_fraction() -> list[int]:
    """Return the partial quotients of log_2 3 fixed by both enclosure endpoints."""
    lo_num, lo_den = LN3[0], LN2[1]
    hi_num, hi_den = LN3[1], LN2[0]
    digits: list[int] = []
    while lo_den and hi_den:
        a_lo, a_hi = lo_num // lo_den, hi_num // hi_den
        if a_lo != a_hi:
            break
        digits.append(a_lo)
        lo_num, lo_den = lo_den, lo_num - a_lo * lo_den
        hi_num, hi_den = hi_den, hi_num - a_hi * hi_den
    return digits


def check_convergents(chk: Checker) -> None:
    """Test clauses (b) and (c) at the upper convergents with q < 2^400."""
    digits = continued_fraction()
    p_prev, q_prev, p, q = 1, 0, digits[0], 1
    convergents = [(p, q)]
    for a in digits[1:]:
        p_prev, q_prev, p, q = p, q, a * p + p_prev, a * q + q_prev
        convergents.append((p, q))
    usable = [i for i, (_, den) in enumerate(convergents) if den < 2**400]
    largest = max(digits[i + 1] for i in usable if i + 1 < len(digits))
    chk.check(
        f'{len(usable)} convergents with q < 2^400 are certified',
        len(usable) > 100 and usable[-1] + 1 < len(digits),
    )
    chk.check(
        f'their successor digits are below 2^32 (largest {largest})', largest < 2**32
    )
    failures = []
    upper = 0
    for i in usable:
        num, den = convergents[i]
        if lam_lo(num, den) > 0:
            upper += 1
            ok, why = clauses_hold(num, den)
            if not ok:
                failures.append(f'{num}/{den}: {why}')
        elif lam_hi(num, den) >= 0:
            failures.append(f'{num}/{den}: sign not certified')
    chk.check(
        f'clauses (b) and (c) at {upper} upper convergents',
        not failures,
        '; '.join(failures[:3]),
    )
    # control: the non-convergent bound ln 2/(2K) fails at 485/306
    chk.check('485/306 is a convergent of log_2 3', (485, 306) in convergents)
    chk.check(
        'control: Lambda < ln 2/(2K) at (n, K) = (485, 306)',
        lam_lo(485, 306) > 0 and lam_hi(485, 306) * 2 * 306 < LN2[0],
    )


def main() -> int:
    """Run every check."""
    args = evidence_parser(__doc__ or 'Check L14600.').parse_args()
    chk = Checker()
    check_constants(chk)
    check_small(chk, 600 if args.quick else 3000)
    check_convergents(chk)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
