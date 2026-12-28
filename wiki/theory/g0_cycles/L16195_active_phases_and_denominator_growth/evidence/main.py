"""Check active phases and cancellation in L16195.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L16195_active_phases_and_denominator_growth/evidence/main.py

Allow about a minute for all 4095 marked masks through length 12,
seven balanced words, five overlapping examples and the finite exclusion.
Use --quick to limit just the mask sweep to length 7. The examples
test exact denominators and resultant bounds, without extrapolation.
Use Python integers, exact fractions, the repository checker and the
cycle_words helper from L16194.
"""

from math import gcd, prod
import sys
from pathlib import Path

from tools import Checker, evidence_parser

helpers = Path(__file__).resolve().parents[2].joinpath(
    "L16194_two_logarithms_and_reduced_period", "evidence", "util"
)
sys.path.insert(0, str(helpers))
from cycle_words import (
    analyze, check, data, divisors, factors, phase_check, phi, split, strip,
)


def balanced_examples():
    sizes = []
    for periods, P in (((2, 3), 5), ((3, 4), 5), ((4, 5), 29), ((7, 8), 41),
                       ((2, 5), 17), ((2, 3, 5), 41), ((3, 4, 5), 94)):
        d = prod(periods)
        U = (3**P).bit_length()
        p, S = d*P, d*U
        check((3**p).bit_length() == S and gcd(P, U) == 1, "balanced ceiling")
        X, Y = 1 << U, 3**P
        M = X-Y
        D = X**d-Y**d
        A = []
        base = 0
        k = len(periods)
        for j in range(P):
            base = 3*base+(1 << (U*j//P))
        for h in range(d):
            for j in range(P):
                i = P-1-(U*j % P)
                change = int(i < k and h % periods[i] == 0)
                A.append(h*U+U*j//P+change)
        check(A[0] == 0 and A[-1] < S and all(x < y for x, y in zip(A, A[1:])), "layout")
        aset = set(A)
        for q, _ in factors(d):
            check(any((x+S//q) % S not in aset for x in A), "balanced primitive")
        N = 0
        B = [0]*(P+k)
        for j, x in enumerate(A):
            N = 3*N+(1 << x)
            e = P*x-U*j+P-1
            check(0 <= e < P+k, "balanced range")
            B[e] += 1
        Ls = [(X**a-Y**a)//M for a in periods]
        product = prod(Ls)
        mixed, rem = divmod(D, M*product)
        check(rem == 0 and gcd(mixed, M) == 1, "mixed quotient")
        residual = [d]+[0]*k
        quotient = base*product
        for i, a in enumerate(periods):
            c = d//a
            residual[i] -= c
            residual[i+1] += c
            j = next(j for j in range(P) if P-1-U*j % P == i)
            quotient += (1 << (U*j//P))*3**(P-1-j)*Y**(a-1)*(product//Ls[i])
        check(N == mixed*quotient and gcd(quotient, product) == 1, "exact numerator")
        check(split(B, (1,)*P) == (tuple(residual), True), "balanced residual")
        check(not strip(tuple(residual))[0], "torsion-free residual")
        check(gcd(D, N) == mixed*gcd(M, N), "exact mixed cancellation")
        Q = D//gcd(D, N)
        check(Q == product*(M//gcd(M, N)) and Q > 1, "balanced denominator")
        g = [y-x for x, y in zip(A, A[1:]+[S])]
        active, _, count = phase_check(g, True)
        check(count == 1+sum(a-1 for a in periods), "balanced phase count")
        check(active == [n for n in divisors(d) if any(a % n == 0 for a in periods)], "orders")
        if P == 17:
            check(gcd(M, product) == 5, "shared base prime")
        if P == 94:
            check(gcd(mixed, product) == 5, "shared mixed prime")
        sizes.append((D.bit_length(), Q.bit_length()))
        print("balanced", *periods, "p S", p, S, "r Lambda", k, count, "D Q bits",
              D.bit_length(), Q.bit_length(), "gcd(M,V) gcd(Z,V)", gcd(M, product), gcd(mixed, product))
    return sizes


def finite_exclusion():
    check(20*160+89*9 < 20*256, "finite threshold")
    P, U, d = 2005, 3178, 4
    p, S = P*d, U*d
    J = ((3*p)**4-1).bit_length()
    check(gcd(P, U) == 1 and (3**p).bit_length() == S, "finite ceiling")
    E = []
    N = 0
    last = -1
    for h in range(d):
        for j in range(P):
            i = P-1-U*j % P
            shift = (i == 0 and h == 0) or (i == 1 and h % 2 == 0)
            t = h*U+U*j//P+int(shift)
            check(last < t < S, "dates")
            last = t
            E.append(t*P-(h*P+j)*U)
            N = 3*N+(1 << t)
    L = max(E)-min(E)-P+1
    check(E[:p//2] != E[p//2:] and L == 2 and 4*(1+2*J)*L <= P, "finite hypotheses")
    D = (1 << S)-3**p
    Q = D//gcd(N, D)
    check(Q**2 > (1 << (P*(1+2*phi(d)))), "finite denominator")
    return L, J, D.bit_length(), Q.bit_length()


def overlapping_masks():
    sizes = []
    P, U = 17, 27
    for d in (4, 8, 9, 12, 15):
        A = []
        for h in range(d):
            for j in range(P):
                i = P-1-U*j % P
                change = h == 0 if i == 0 else i < 6 and (h*h+i*h+1) % d <= i
                A.append(h*U+U*j//P+int(change))
        gaps = [y-x for x, y in zip(A, A[1:]+[d*U])]
        p, S, _, _, _, B, D, N, _, _ = data(gaps)
        check((3**p).bit_length() == S and len(B) == P+6, "mask ceiling width")
        active, _, count = phase_check(gaps, True)
        check(count == d and active == list(divisors(d)), "full support")
        check(all(gaps[i:]+gaps[:i] != gaps for i in range(1, p)), "mask primitive")
        Q = D//gcd(D, N)
        check(Q > 1, "mask nonintegral")
        sizes.append((D.bit_length(), Q.bit_length()))
    return sizes


def sweep(bound):
    count = ceiling = zero = native = 0
    for S in range(1, bound+1):
        for bits in range(1, 1 << S, 2):
            A = [j for j in range(S) if bits >> j & 1]
            gaps = [y-x for x, y in zip(A, A[1:]+[S])]
            D, N, Q, _, _, _, _ = analyze(gaps)
            count += 1
            zero += len(phase_check(gaps)[1])
            if S == (3**len(A)).bit_length():
                ceiling += 1
            if D > 0 and Q == 1:
                native += 1
                check(set(gaps) == {2}, "small integral words")
    return count, ceiling, zero, native


def main() -> int:
    """Run the finite checks in the selected ranges."""
    args = evidence_parser(__doc__ or "Check cycle bounds.").parse_args()
    chk = Checker()
    chk.check("Balanced words, bit lengths of D and reduced denominator",
              balanced_examples() == [(47, 31), (95, 48), (919, 367), (3639, 910),
                                      (269, 161), (1949, 519), (8939, 1490)])
    chk.check("Overlapping masks with full support",
              overlapping_masks() == [(106, 106), (215, 215), (242, 242), (323, 319), (404, 404)])
    chk.check("Excess, log cutoff and bit lengths at reduced period 2005",
              finite_exclusion() == (2, 59, 12711, 12711))
    bound = 7 if args.quick else 12
    totals = sweep(bound)
    chk.check(f"All marked masks through length {bound}", totals[0] == (1 << bound)-1)
    chk.check("Positive integral words are exactly repetitions of gap two", totals[3] == bound//2)
    if not args.quick:
        chk.check("Masks, ceiling words, inactive components and integral returns",
                  totals == (4095, 653, 166, 6))
    return chk.finish()


if __name__ == "__main__":
    raise SystemExit(main())
