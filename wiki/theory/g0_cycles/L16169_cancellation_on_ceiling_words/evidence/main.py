"""Check automatic cancellations and primitive ceiling words in L16169.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L16169_cancellation_on_ceiling_words/evidence/main.py

Allow a few seconds. Use Python integers and the gap arithmetic of L16167.
Check three six-block words, the short cancellation and reversal examples,
and nine balanced layouts up to 5640 odd sites. Use --quick for the layouts
with reduced odd count at most 17. No infinite family is certified here.
"""

from __future__ import annotations

import sys
from math import gcd, prod
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(
    0,
    str(
        Path(__file__)
        .resolve()
        .parents[2]
        .joinpath('L16167_radial_gap_polynomial', 'evidence', 'util')
    ),
)
from gap_words import (
    analyze,
    check,
    data,
    factors,
    lift_cost,
    phase_check,
    split,
    strip,
)


def examples():
    for P, U, common, denominator in (
        (3, 5, 889, 772015),
        (5, 8, 62377, 1211726191),
        (17, 27, 17358680937738889, 69568008483299577411108931515055),
    ):
        A = [
            h * U + j
            for h in range(6)
            for j in (0, 1 + h % 2, 3 + int(h % 3 == 0), *range(5, P + 2))
        ]
        g = [y - x for x, y in zip(A, A[1:] + [6 * U])]
        check(not any(g[i:] + g[:i] == g for i in range(1, len(g))), 'primitive')
        active, null, target = phase_check(g)
        p, S, _, _, _, _, D, N, _, _ = data(g)
        check(active == [1, 2, 3] and null == [6] and gcd(D, N) == target, 'sixth norm')
        check((S == (3**p).bit_length()) == (P != 3), 'ceiling status')
        check(
            (target, D // target) == (common, denominator), 'component and denominator'
        )
    g = [1] * 6 + [2, 5]
    check(analyze(g)[:3] == (1631, 6433, 233), 'small ceiling')
    w = data(g)
    check(6 in strip(w[5])[0] and lift_cost(6, 7, 1, w[-1]) == 7, 'sixth order')
    check(w[4] == [0, -5, -10, -15, -20, -25, -30, -27], 'small deviations')
    a = data([1, 1, 1, 2, 1, 1, 4])
    b = data([4, 1, 1, 2, 1, 1, 1])
    check(a[5] == b[5][::-1] and b[7] == 13801 and gcd(b[6], b[7]) == 1, 'reversal')
    return a[6:8] == (-139, 2363) and abs(b[6]) == 139


def balanced_examples(quick):
    count = 0
    for periods, P in (
        ((2, 3), 5),
        ((3, 4), 5),
        ((4, 5), 29),
        ((7, 8), 41),
        ((2, 3, 5), 41),
        ((3, 4, 5), 94),
        ((2, 5), 17),
        ((2, 7), 17),
        ((2, 7), 29),
    ):
        if quick and P > 17:
            continue
        count += 1
        d = prod(periods)
        U = (3**P).bit_length()
        p, S = d * P, d * U
        check((3**p).bit_length() == S and gcd(P, U) == 1, 'balanced ceiling')
        X, Y = 1 << U, 3**P
        M = X - Y
        D = X**d - Y**d
        A = []
        base = 0
        k = len(periods)
        for j in range(P):
            base = 3 * base + (1 << (U * j // P))
        for h in range(d):
            for j in range(P):
                i = P - 1 - (U * j % P)
                change = int(i < k and h % periods[i] == 0)
                A.append(h * U + U * j // P + change)
        check(
            A[0] == 0 and A[-1] < S and all(x < y for x, y in zip(A, A[1:])), 'layout'
        )
        aset = set(A)
        for q, _ in factors(d):
            check(any((x + S // q) % S not in aset for x in A), 'balanced primitive')
        N = 0
        B = [0] * (P + k)
        for j, x in enumerate(A):
            N = 3 * N + (1 << x)
            e = P * x - U * j + P - 1
            check(0 <= e < P + k, 'balanced range')
            B[e] += 1
        Ls = [(X**a - Y**a) // M for a in periods]
        product = prod(Ls)
        mixed, rem = divmod(D, M * product)
        check(rem == 0 and gcd(mixed, M) == 1, 'mixed quotient')
        residual = [d] + [0] * k
        quotient = base * product
        for i, a in enumerate(periods):
            c = d // a
            residual[i] -= c
            residual[i + 1] += c
            j = next(j for j in range(P) if P - 1 - U * j % P == i)
            quotient += (
                (1 << (U * j // P))
                * 3 ** (P - 1 - j)
                * Y ** (a - 1)
                * (product // Ls[i])
            )
        check(N == mixed * quotient and gcd(quotient, product) == 1, 'exact numerator')
        check(split(B, (1,) * P) == (tuple(residual), True), 'balanced residual')
        check(not strip(tuple(residual))[0], 'torsion-free residual')
        check(gcd(D, N) == mixed * gcd(M, N), 'exact mixed cancellation')
        Q = D // gcd(D, N)
        check(Q == product * (M // gcd(M, N)) and Q > 1, 'balanced denominator')
        if (periods, P) == ((2, 5), 17):
            check(gcd(M, product) == 5, 'shared diagonal prime')
        if (periods, P) == ((2, 7), 17):
            check(gcd(M, N) == 5, 'residual charge')
        if (periods, P) == ((2, 7), 29):
            check(gcd(product, mixed) == 7, 'shared mixed prime')
        if P == 94:
            check((D.bit_length(), Q.bit_length()) == (8939, 1490), 'large bit lengths')
        # Follow the rational labels in their common reduced grid.
        start = N // gcd(D, N)
        z = start
        low = high = z
        for x, y in zip(A, A[1:] + [S]):
            z, rem = divmod(3 * z + Q, 1 << (y - x))
            check(not rem and z % 2 == 1 and gcd(z, Q) == 1, 'reduced odd label')
            low = min(low, z)
            high = max(high, z)
        check(z == start and high < 8 * low, 'rational range')
    return count


def main() -> int:
    """Compare homogeneous factors, residual charges, and rational returns."""
    args = evidence_parser(__doc__ or 'Check ceiling words.').parse_args()
    chk = Checker()
    chk.check('Six-block cancellations, order six, and reversal', examples())
    chk.check(
        'Balanced words including shared primes',
        balanced_examples(args.quick) == (4 if args.quick else 9),
    )
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
