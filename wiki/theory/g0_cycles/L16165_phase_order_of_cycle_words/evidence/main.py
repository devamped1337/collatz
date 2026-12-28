"""Check phase order and finite distance bounds in L16165.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L16165_phase_order_of_cycle_words/evidence/main.py

Allow a few seconds. Use Python integers, the repository
harness and the shared ceiling word helpers in L16164.
Check all grid phases through eight odd departures, eight exact
directions and six longer columns. Use --quick for four departures,
the first six directions and one longer column. The inequalities
bound distances without establishing existence or sharpness.
"""

from __future__ import annotations

import sys
from math import gcd, isqrt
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
from ceiling_words import (
    ceil,
    ceil_log_ratio,
    cf_table,
    check,
    digit_sum,
    hamming,
    necklaces,
    rot,
)


def reference_blocks(a, n):
    # Include both choices for ownership of a boundary point.
    lo, hi = n, a
    c, d, P, Q = 0, 1, 1, 0
    while hi:
        digit, rem = divmod(lo, hi)
        lo, hi = hi, rem
        c, d, P, Q = P, Q, c + digit * P, d + digit * Q
        for phase in range(a):
            for offset in (0, a * Q - 1):
                changes = 0
                for j in range(1, Q + 1):
                    r = (phase * Q + j * n * Q + offset) // (a * Q)
                    s = (phase * Q + j * P * a + offset) // (a * Q)
                    changes += abs(r - s)
                check(changes <= 1, 'convergent block correction')
    check((P, Q) == (n, a), 'last block')


def phase_words(limit):
    """Test the two fiber estimates on every cyclic interval."""
    cases = 0
    for p in range(1, limit + 1):
        S = (3**p).bit_length()
        m = gcd(S, p)
        reference_blocks(S // m, p // m)
    for w in necklaces(limit):
        S, p = len(w), sum(w)
        m = gcd(S, p)
        a, n = S // m, p // m
        B = digit_sum(a, n)
        t = pow(n, -1, a)
        T = min(hamming(w, t), hamming(w, a - t))
        base = hamming(w, a)
        counts = [0] * a
        for i, bit in enumerate(w):
            counts[n * i % a] += bit
        check(hamming(counts, 1) <= T, 'changing fibers')
        check(
            sum(abs(u - v) for u, v in zip(counts, rot(counts, 1))) <= T,
            'phase variation',
        )
        check(2 * sum(0 < c < m for c in counts) <= base, 'mixed fibers')
        for start in range(S):
            count = weighted = 0
            for length in range(1, S + 1):
                i = (start + length - 1) % S
                count += w[i]
                weighted += counts[n * i % a]
                check(8 * abs(count * m - weighted) <= m * m * base, 'within fibers')
                check(abs(a * weighted - length * p) <= a * B * T, 'between fibers')
        cases += 1
    return cases


SMALL = (
    (1539, 971, 1, 485, 19, 19, 8, 33, 24),
    (13133, 8286, 1, 1054, 30, 23, 18, 114, 129),
    (23673, 14936, 1, 1054, 40, 27, 20, 155, 194),
    (24727, 15601, 1, 1054, 41, 29, 20, 158, 196),
    (74181, 46803, 3, 1054, 41, 29, 116, 287, 464),
    (296724, 187212, 12, 1054, 41, 29, 340, 593, 1301),
    (125743, 79335, 1, 50508, 45, 33, 42, 377, 669),
    (301994, 190537, 1, 125743, 47, 40, 64, 592, 1248),
)

LARGE = (
    (17087915, 10781274, 103, 50, 324),
    (272500658, 171928773, 110, 57, 1252),
    (630138897, 397573379, 112, 62, 1884),
    (10439860591, 6586818670, 128, 70, 7174),
    (217976794617, 137528045312, 139, 78, 31456),
    (8573543875303, 5409303924479, 151, 87, 189272),
)


def certificates(S, p):
    m = gcd(S, p)
    a, n = S // m, p // m
    B = digit_sum(a, n)
    t = min(pow(n, -1, a), a - pow(n, -1, a))
    power = 3**p
    D = (1 << S) - power
    check(0 < D < power, 'ceiling example')
    y = ceil_log_ratio(p << S, 3 * D)
    T = 2
    if m == 1:
        while T * (y + ceil(S * T * B, p)) < S:
            T += 2
    else:
        T = 4
        while (2 * (T // 4)) * (
            y + ceil(S * (8 * B * (2 * (T // 4)) + m * m * T), 8 * p * m)
        ) < S:
            T += 2
    d = 0
    while (1 + d) * (y + ceil(S * (2 + d), 2 * p)) + 1 < S:
        d += 1
    k = 0
    while (1 + 2 * k) * (y + ceil(S * (1 + ceil_root(2 * k)), p)) + 1 < S:
        k += 1
    return S, p, m, t, B, y, T, d, k


def ceil_root(n):
    u = isqrt(n)
    return u + (u * u < n)


def rays(chk, quick):
    """Use positive error enclosures and compare every field in each row."""
    bits = 256
    UNIT = 1 << bits
    cf, logs_two, logs_three = cf_table(bits, 44)
    rows = []
    for i in range(9, 11 if quick else 15, 2):
        S, p, _, c = cf[i]
        A, n, _, _ = cf[i - 1]
        R, h, _, _ = cf[i - 2]
        check(S == c * A + R and p == c * n + h and S * n - p * A == 1, 'column')
        if i == 9:
            for r in (1, 12, 22):
                rows.append(certificates(r * A + R, r * n + h))
        rows.append(certificates(S, p))
        if i == 9:
            for m in (3, 12):
                rows.append(certificates(m * S, m * p))
    # The next, much longer columns only need rational log enclosures.
    chk.check(
        'integer grid, phase distances, edits and exchanges',
        tuple(rows) == (SMALL[:6] if quick else SMALL),
        str(rows),
    )
    upper = []
    for i in range(15, 17 if quick else 27, 2):
        S, p, gap, _ = cf[i]
        A, n, _, _ = cf[i - 1]
        check(
            S * n - p * A == 1
            and S * logs_two[0] - p * logs_three[1] == gap
            and S * logs_two[1] - p * logs_three[0] < UNIT // 2,
            'upper ray',
        )
        B = digit_sum(S, p)
        y = ceil_log_ratio(UNIT * p, gap)
        d = 2
        while d * (y + ceil(S * d * B, p)) < S:
            d += 2
        upper.append((S, p, B, y, d))
    chk.check(
        'upper columns and safe phase distances',
        tuple(upper) == (LARGE[:1] if quick else LARGE),
        str(upper),
    )


def main() -> int:
    """Check the reference blocks, ordered fibers and arithmetic tables."""
    args = evidence_parser(__doc__ or 'Check phase order.').parse_args()
    chk = Checker()
    limit = 4 if args.quick else 8
    chk.check(
        f'convergent blocks and all intervals through p={limit}',
        phase_words(limit) == (10 if args.quick else 204),
    )
    rays(chk, args.quick)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
