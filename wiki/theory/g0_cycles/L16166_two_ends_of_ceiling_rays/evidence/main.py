"""Check the two-endpoint estimates for L16166.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L16166_two_ends_of_ceiling_rays/evidence/main.py

Allow a few seconds. Use Python integers and fractions, the repository
harness and the shared ceiling word helpers in L16164.
Check the walk constants, shell injections, positive remainders
and two moving barriers on distinct primitive ceiling words.
Use --quick for one instead of 21 long directions and for all
short necklaces through four odd departures instead of eight.
These finite tests cannot establish the walk or infinite sums.
"""

from __future__ import annotations

import sys
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(
    0,
    str(
        Path(__file__)
        .resolve()
        .parents[2]
        .joinpath('L16164_height_and_mechanical_edits', 'evidence', 'util')
    ),
)
from ceiling_words import check, labels, necklaces, rot


def walk_constants():
    # Entropy endpoints use only integer powers.
    for i in (6309, 6310):
        a = 10000**10000
        b = i**i * (10000 - i) ** (10000 - i)
        check(b << 9400 < a < b << 9501, 'entropy endpoints')
        check(3**2 * (10000 - i) ** 5 < i**5 and i * i < 3 * (10000 - i) ** 2, 'tilt')
    check(6309 * 158497 < 10**9 < 6310 * 158496, 'bias')
    check(5**5 < 4 * 4**5 and 2**94 * 11**100 > 20**100, 'geometric ratios')
    # Sum from l=16 of 13*(b+1+2l)*2^(-l/2).
    slope = F(13 * 4, 256)
    intercept = F(13 * (33 * 4 + 2 * 12), 256)
    check(1 + 2 * slope <= 2 and 1 + 32 + 2 * intercept <= 50, 'moving barrier')
    check(
        (1 << 13) > 4097
        and F(1, 8) + F(27, 64) < F(55, 100)
        and 1 + F(1, 64) < F(102, 100)
        and 1 + 2 * F(157, 100) < 5,
        'stopping',
    )
    check(
        F(1) - F(9501, 10000) - F(1, 64) > F(1, 30) and 51**30 < 2 * 50**30,
        'shell ratio',
    )
    check(400 * 4 * 6 * 150 * (30 * 51 + F(50 * 51, 32)) < 2**32, 'shell total')
    check(2 ** (3 * 6) * 8**100 < 10**100, 'dyadic loss')
    check(2 * (1 + F(11, 20)) * F(20, 9) ** 3 < 36, 'shell pooling')
    check(1 + F(10000, 499) < 22 and 1 + F(2 * 693148, 10**6) < 4, 'denominator tails')
    check(
        13**2 >= 2 * 9**2 and 2**3 < 3**2 and F(8, 3) * 10 + 2 < 32,
        'exit, variance and shell constants',
    )
    return sum((l + 26) * F(4, 5) ** l for l in range(8)) + F(4, 5) ** 8 * (34 * 5 + 20)


def charge(w, seen):
    """Check the two-ended debit and word injection on one primitive lap."""
    S, p = len(w), sum(w)
    D, q, z = labels(w)
    if len(set(z)) < S:
        return False
    u = F(1)
    while D * 2 * u.denominator <= 3**p:
        u *= F(1, 2)
    check(D * u.denominator <= 3**p < 2 * D * u.denominator, 'dyadic shell')
    L = max(0, (q * u.denominator // 3).bit_length() - 1)
    check(L <= S, 'shell floor')
    P = sum(F(1, v) for v in z if v % 2)
    check(4 * q * P >= 3 * u and sum(F(1, v) for v in z) <= 2 * P, 'reciprocal mass')
    dates = set()
    total = F(0)
    for i, v in enumerate(z):
        n = v.bit_length() - 1
        check(n >= L, 'local length')
        if not w[i]:
            continue
        dates.add((i + n) % S)
        word = (rot(w, i) * (1 + n // S))[:n]
        key = (q, word)
        check(key not in seen, 'unique label on this grid and octave')
        seen.add(key)
        debit = sum(
            (F(1, z[(i + k) % S]) + F(1, z[(i + n - k) % S])) * F(1, 16 * (1 + k) ** 2)
            for k in range(n + 1)
        )
        remainder = max(F(0), F(1, v) - debit)
        total += remainder
        if remainder and S >= 32:
            count = 0
            for t in range(n + 1):
                distance = 1 + min(t, n - t)
                check(
                    ((3**count * 32 * distance**2) ** 32 << (n - L)) >= 1 << (32 * t),
                    'moving barrier',
                )
                if t < n:
                    count += word[t]
    check(len(dates) == p and 2 * total >= P, 'terminal dates and positive remainders')
    return True


def main() -> int:
    """Run all exact inequalities and a finite sample of ceiling directions."""
    args = evidence_parser(__doc__ or 'Check two-ended estimates.').parse_args()
    chk = Checker()
    chk.check(
        'entropy, barrier, shell and denominator constants', walk_constants() == 150
    )
    seen = set()
    limit = 4 if args.quick else 8
    cases = sum(charge(w, seen) for w in necklaces(limit))
    chk.check(
        f'primitive necklaces through p={limit}', cases == (9 if args.quick else 201)
    )
    stop = 20 if args.quick else 40
    for p in range(20, stop + 1):
        S = (3**p).bit_length()
        # One run, then a single internal swap separating two runs.
        left = (1,) * p + (0,) * (S - p)
        right = (1,) * (p - 1) + (0, 1) + (0,) * (S - p - 1)
        chk.check(
            f'two primitive words at S={S}, p={p}',
            charge(left, seen) and charge(right, seen),
        )
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
