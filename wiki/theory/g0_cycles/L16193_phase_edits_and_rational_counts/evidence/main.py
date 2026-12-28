"""Check word costs and joint rational prefixes for L16193.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L16193_phase_edits_and_rational_counts/evidence/main.py

Allow a few seconds. With integers, fractions and the ceiling_words helper
of L16191, check the walk constants, eight cost bounds and all ceiling
necklaces through eight odd departures (five with --quick). Test every
reference phase. The census does not prove the infinite weighted sums.
"""

from __future__ import annotations

import sys
from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(
    0,
    str(
        Path(__file__)
        .resolve()
        .parents[2]
        .joinpath('L16191_spread_from_eight_sums', 'evidence', 'util')
    ),
)
from ceiling_words import (
    ceil,
    ceil_log_ratio,
    check,
    hamming,
    labels,
    necklaces,
    phase_checks,
    rot,
)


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
    check(13**2 >= 2 * 9**2 and 2**3 < 3**2, 'exit, variance')
    i = 63092
    check(
        i * 158497 < 10**10
        and 100000**100000 < (i**i * (100000 - i) ** (100000 - i)) << 95000,
        'strict subcritical weight',
    )
    check(400 * 4 * 8 * 150 * 31 + 2**12 < 2**26, 'two ends')
    check(31**20 < 2 * 30**20 and 16**10 < 2 * 15**10, 'dyadic ratios')
    v = F(20, 9)
    check(3 * ((1 + F(11, 20)) * v**3 + 2 * v**2 + v) + 31 < 2**8, 'octave sum')
    check(4 * 16 <= 2**6 and 4 * 31 <= 2**7 and 4 * (1 + 1) <= 2**3, 'denominator sums')

    return 400 * 4 * 8 * 150 * 31 + 2**12


def mechanical_costs(w):
    S, p = len(w), sum(w)
    u = tuple((i + 1) * p // S - i * p // S for i in range(S))
    height = [0]
    for bit in w:
        height.append(height[-1] + S * bit - p)
    width = max(height) - min(height)
    N = sum(3 ** (p - 1 - j) << k for j, k in enumerate(i for i in range(S) if w[i]))
    D = (1 << S) - 3**p
    y = ceil_log_ratio(p << S, 3 * gcd(N, D))
    primitive = all(w != rot(w, i) for i in range(1, S))
    for phase in range(S):
        reference = rot(u, phase)
        flow = [0]
        row = list(range(S + 1))
        for i, bit in enumerate(w):
            flow.append(flow[-1] + bit - reference[i])
            nxt = [i + 1]
            for j, other in enumerate(reference):
                nxt.append(min(nxt[-1] + 1, row[j + 1] + 1, row[j] + (bit != other)))
            row = nxt
        check(flow.pop() == 0 and 2 * width <= S * (2 + row[-1]), 'edit range')
        center = sorted(flow)[S // 2]
        cost = sum(abs(z - center) for z in flow)
        check(
            (max(flow) - min(flow)) ** 2 <= 2 * cost
            and max(0, width - S) ** 2 <= 2 * S * S * cost,
            'flow range',
        )
        check(hamming_between(w, reference) <= 2 * cost, 'flow support')
        if primitive:
            check(S <= edit_cap(S, p, y, row[-1]), 'clean windows')
            check(S <= swap_cap(S, p, y, cost, center - min(flow)), 'zero runs')


def hamming_between(w, u):
    return sum(x != y for x, y in zip(w, u))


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


def small_words(limit):
    cases = phases = 0
    seen = {}
    for w in necklaces(limit):
        S, p = len(w), sum(w)
        positions = [i for i, bit in enumerate(w) if bit]
        phases += S
        D, q, z, h, primitive = labels(w)
        if primitive:
            phase_checks(w, D, q, z, h)
        mechanical_costs(w)
        if primitive:
            for r in range(S):
                tape = rot(w, r)
                x = F(
                    sum(
                        3 ** (p - 1 - j) << k
                        for j, k in enumerate(i for i in range(S) if tape[i])
                    ),
                    D,
                )
                Q = 1 << (x.denominator - 1).bit_length()
                length = (Q * Q * x.numerator // x.denominator).bit_length() - 1
                key = (Q, (tape * (1 + length // S))[:length])
                check(key not in seen, 'joint rational prefixes')
                seen[key] = x
        N = sum(3 ** (p - 1 - j) << k for j, k in enumerate(positions))
        for i in range(S - 1):
            if w[i : i + 2] == (1, 0):
                new = w[:i] + (0, 1) + w[i + 2 :]
                altered = sum(
                    3 ** (p - 1 - j) << k
                    for j, k in enumerate(u for u in range(S) if new[u])
                )
                check(altered - N == 3 ** (p - 1 - sum(w[:i])) << i, 'flip identity')
        cases += 1
    for p in range(1, limit + 1):
        S = (3**p).bit_length()
        m = gcd(S, p)
        a, n = S // m, p // m
        reference_blocks(a, n)
        w = tuple((i + 1) * n // a - i * n // a for i in range(a))
        check(hamming(w, pow(n, -1, a)) == 2, 'mechanical pair')
        N = sum(
            3 ** (n - 1 - j) << k for j, k in enumerate(i for i in range(a) if w[i])
        )
        check(gcd(N, (1 << a) - 3**n) == 1, 'full denominator')
    return cases, phases, len(seen)


def edit_cap(S, p, y, d):
    if not d:
        return y + ceil(S, p) + 1
    h = isqrt(d - 1) + 1
    total = d
    for r in range(0, d // 2 + 1, h):
        top = min(r + h - 1, d // 2)
        number = 2 * (top - r + 1) - int(not r) - int(2 * top == d)
        c = y + ceil(S * (1 + top), p)
        total += number * (c - 1) + c + 1
    return total


def swap_cap(S, p, y, K, depth):
    c = y + ceil(S * (1 + depth), p)
    return K + (K - max(0, depth - 1) ** 2) * c + c + 1


def examples():
    rows = (
        (1539, 971, 19, 36, 60),
        (13133, 8286, 23, 141, 384),
        (23673, 14936, 27, 196, 591),
        (24727, 15601, 29, 199, 592),
        (74181, 46803, 29, 373, 1500),
        (296724, 187212, 29, 794, 4514),
        (125743, 79335, 33, 496, 2199),
        (301994, 190537, 40, 789, 4150),
    )
    for S, p, Y, edits, swaps in rows:
        y = ceil_log_ratio(p << S, 3 * ((1 << S) - 3**p))
        d = next((d for d in range(edits + 1) if edit_cap(S, p, y, d) >= S), None)
        K = next(
            (
                k
                for k in range(swaps + 1)
                if max(swap_cap(S, p, y, k, depth) for depth in range(isqrt(k) + 1))
                >= S
            ),
            None,
        )
        check((y, d, K) == (Y, edits, swaps), 'first surviving costs')
    return len(rows)


def main() -> int:
    args = evidence_parser(__doc__ or 'Check word costs.').parse_args()
    chk = Checker()
    chk.check(
        'Entropy, stopping and denominator sum constants', walk_constants() < 2**26
    )
    chk.check('First surviving edit and exchange costs', examples() == 8)
    limit = 5 if args.quick else 8
    cases, phases, sites = small_words(limit)
    chk.check(
        f'Through p={limit}, {cases} necklaces, {phases} reference phases and {sites} pooled prefixes',
        cases == 17 and phases >= sites > 0
        if args.quick
        else (cases, phases, sites) == (204, 2410, 2386),
    )
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
