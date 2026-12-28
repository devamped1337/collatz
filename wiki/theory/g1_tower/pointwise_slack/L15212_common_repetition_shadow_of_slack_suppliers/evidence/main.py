"""Check the finite steps of L15212 in exact integer and rational arithmetic.

Run from the repository root with the repository Python environment.
The program checks the constants of the statement, rebuilds eight explicit
floor cycles and checks on each the facts the proof uses (positivity of
2^N-3^E, the floor of the toll product, the two concavity bounds, the
minimum clock below the mean, closure of repetitions), certifies explicit
mean-clock caps for sample constants of the shadows of L8833 and L8859,
compares each cap with its pinned value, and tests every cap against the
direct shadow inequality on every witness above it. The quick run uses
fewer repetitions and fewer sample constants. The implications of the
statement are proved on paper.
"""

from __future__ import annotations

from fractions import Fraction as F
from math import gcd

from tools import Checker, evidence_parser

# Explicit floor cycles: start bank, (D_i, K_i) edges, and the banks when
# they are not the least banks above 3^D m / 2^K. Expected (t, N, E, min D,
# min K) are pinned beside each.
SEVEN = (
    (189, 183),
    (108, 277),
    (137, 192),
    (199, 237),
    (124, 252),
    (99, 210),
    (115, 188),
)
# Part (e). Found by a best-first search from bank 1 over depths 115 to 295; every bank
# is the least bank, so the edge list determines the cycle.
SIXTEEN = (
    (118, 131),
    (179, 329),
    (120, 179),
    (154, 196),
    (135, 232),
    (119, 175),
    (179, 288),
    (211, 357),
    (202, 283),
    (119, 211),
    (139, 230),
    (120, 138),
    (118, 237),
    (150, 264),
    (122, 201),
    (116, 196),
)
WITNESSES = {
    'seven-edge cycle of L15005(b)': (None, SEVEN, (7, 1539, 971, 99, 183)),
    'sixteen-edge cycle through 1': (None, SIXTEEN, (16, 3647, 2301, 116, 131)),
    'loop (46,73) at bank 1': ([1, 1], ((46, 73),), (1, 73, 46, 46, 73)),
    'loop (41,65) at bank 1': ([1, 1], ((41, 65),), (1, 65, 41, 41, 65)),
    'three-cycle 1,43283,53': (
        [1, 43283, 53, 1],
        ((93, 132), (98, 165), (115, 188)),
        (3, 485, 306, 93, 132),
    ),
    'nine-edge cycle through 65': (
        [65, 35, 3637, 3277, 2765, 2333, 947, 5, 19, 65],
        (
            (7, 12),
            (20, 25),
            (10, 16),
            (3, 5),
            (3, 5),
            (20, 33),
            (11, 25),
            (5, 6),
            (15, 22),
        ),
        (9, 149, 94, 3, 5),
    ),
    'five-edge cycle through 1': (
        [1, 173, 73, 1871, 37, 1],
        ((11, 10), (3, 6), (8, 8), (4, 12), (3, 10)),
        (5, 46, 29, 3, 6),
    ),
    'unit-toll cycle 1,7,71,719,455': (
        [1, 7, 71, 719, 455, 1],
        ((3, 2), (4, 3), (4, 3), (4, 7), (2, 12)),
        (5, 27, 17, 2, 2),
    ),
}


def least_banks(start: int, edges: tuple[tuple[int, int], ...]) -> list[int]:
    """Return the banks when each next bank is ceil(3^D m / 2^K)."""
    banks = [start]
    for d, k in edges:
        banks.append(-(-(3**d * banks[-1]) // 2**k))
    return banks


def floor_ok(toll: int, k: int) -> bool:
    """Return whether log2 C <= 951K/1000, decided by exact powers."""
    return toll > 0 and toll**1000 <= 2 ** (951 * k)


def log2_3_between(lo: F, hi: F) -> bool:
    """Return whether lo < log2 3 < hi, decided by exact powers."""
    return 3**lo.denominator > 2**lo.numerator and 3**hi.denominator < 2**hi.numerator


def check_constants(checker: Checker) -> None:
    """Check the margins and the range of epsilon used in the proof."""
    checker.check('99/100-951/1000 = 39/1000', F(99, 100) - F(951, 1000) == F(39, 1000))
    checker.check('97/100-951/1000 = 19/1000', F(97, 100) - F(951, 1000) == F(19, 1000))
    # 0 < 49/1000-a/100 iff a < 49/10; 49/1000-a/100 < 39/1000 iff a > 1.
    checker.check('epsilon = 0 is admissible: 3^10 < 2^49', 3**10 < 2**49)
    checker.check(
        'epsilon < 39/1000 on its range: log2 3 > 1', log2_3_between(F(1), F(2))
    )
    # 1.584 < a < 1.585 places the bound on epsilon in (0.03315, 0.03316).
    checker.check(
        '1.584 < log2 3 < 1.585', log2_3_between(F(1584, 1000), F(1585, 1000))
    )
    # gamma = 1+1/a < 1631/1000 iff a > 1000/631.
    checker.check('1+1/log2 3 < 1631/1000', 3**631 > 2**1000)


def rebuild(name: str) -> tuple[list[int], list[int], tuple[tuple[int, int], ...]]:
    """Return the banks, tolls and edges of one explicit cycle."""
    banks, edges, _ = WITNESSES[name]
    if banks is None:
        banks = least_banks(1, edges)
    tolls = [2**k * banks[i + 1] - 3**d * banks[i] for i, (d, k) in enumerate(edges)]
    return banks, tolls, edges


def check_witness(checker: Checker, name: str, reps: tuple[int, ...]) -> None:
    """Check on one explicit cycle every fact that the proof uses."""
    banks, tolls, edges = rebuild(name)
    t = len(edges)
    n = sum(k for _, k in edges)
    e = sum(d for d, _ in edges)
    min_d = min(d for d, _ in edges)
    min_k = min(k for _, k in edges)
    p = 1
    for c in tolls:
        p *= c
    checker.check(f'{name}: closes', banks[-1] == banks[0])
    checker.check(
        f'{name}: banks and tolls prime to six, tolls positive',
        all(gcd(m, 6) == 1 for m in banks)
        and all(c > 0 and gcd(c, 6) == 1 for c in tolls),
    )
    checker.check(
        f'{name}: floor on every edge',
        all(floor_ok(c, k) for c, (_, k) in zip(tolls, edges)),
    )
    checker.check(
        f'{name}: (t,N,E,min D,min K) pinned',
        (t, n, e, min_d, min_k) == WITNESSES[name][2],
        f'{(t, n, e, min_d, min_k)}',
    )
    # Facts (F1)-(F4) of the proof.
    checker.check(f'{name}: 2^N > 3^E, so E < N/a', 2**n > 3**e)
    checker.check(
        f'{name}: 1 <= P and P^1000 <= 2^(951N)', p >= 1 and p**1000 <= 2 ** (951 * n)
    )
    checker.check(
        f'{name}: N >= t min K, so the mean clock is at least min K', n >= t * min_k
    )
    prod_k = 1
    prod_dk = 1
    for d, k in edges:
        prod_k *= k + 1
        prod_dk *= d + k
    checker.check(
        f'{name}: sum log2(K_i+1) <= t log2(N/t+1)', t**t * prod_k <= (n + t) ** t
    )
    checker.check(
        f'{name}: sum log2(D_i+K_i) <= t log2((N+E)/t)', t**t * prod_dk <= (n + e) ** t
    )
    # The per-period excess of the shadows of L8843 and L8864 at A = 0.
    checker.check(
        f'{name}: 97N/100 - L > 0, so S8843 fails at k0 <= min', p**100 < 2 ** (97 * n)
    )
    checker.check(
        f'{name}: 99N/100 - L > 0, so S8864 fails at h,k* <= min',
        p**100 < 2 ** (99 * n),
    )
    # Repetitions from the first bank under the cycle's own tolls.
    for r in reps:
        m = banks[0]
        good = True
        seen = []
        for j in range(r * t):
            d, k = edges[j % t]
            x = 3**d * m + tolls[j % t]
            good = good and x % 2**k == 0
            m = x // 2**k
            seen.append(m)
        good = good and seen == (banks[1:] * r) and m == banks[0]
        checker.check(
            f'{name}: {r}-fold repetition returns to its bank each period', good
        )


# Certified caps, pinned: X+1 for the least X found by certified_cap.
CAPS_8833 = {F(1, 8): 18, F(1, 4): 42, F(1, 2): 99, F(1): 228, F(7, 4): 440, F(2): 515}
CAPS_8859 = {
    (F(1, 8), F(0)): 21,
    (F(1, 4), F(0)): 48,
    (F(1, 4), F(1, 50)): 114,
    (F(1), F(0)): 249,
    (F(2), F(0)): 556,
    (F(2), F(1, 50)): 1266,
}


def log2_less(lhs: F, rhs: F) -> bool:
    """Return whether log2(lhs) < rhs for a rational lhs >= 1, by exact powers."""
    u, w = rhs.numerator, rhs.denominator
    if u <= 0:
        return False
    return lhs.numerator**w < 2**u * lhs.denominator**w


def certified_cap(mu: F, a_coef: F, c: F, s: int) -> int | None:
    """Return X+1 for the least integer X >= 1 certified below.

    Here f(x) = mu x - A(1 + log2(c(x+s))) is convex on x >= 1 and
    c(x+s) >= 1 there. If f(X) > 0 and f(X+1) >= f(X), then the slopes of f
    are nonnegative from X on, so f > 0 on [X+1, infinity). Both conditions
    are decided by exact powers of integers.
    """
    bound = mu / a_coef
    for x in range(1, 100000):
        # f(X) > 0 iff log2(c(X+s)) < (mu X - A)/A
        if not log2_less(c * (x + s), (mu * x - a_coef) / a_coef):
            continue
        # f(X+1) >= f(X) iff ((X+1+s)/(X+s))^q <= 2^p for mu/A = p/q
        num, den = x + 1 + s, x + s
        if num**bound.denominator <= 2**bound.numerator * den**bound.denominator:
            return x + 1
    return None


def tolls_and_clocks(name: str) -> tuple[int, int, int, tuple[tuple[int, int], ...]]:
    """Return the toll product, N, E and the edges of one explicit cycle."""
    _, tolls, edges = rebuild(name)
    p = 1
    for c in tolls:
        p *= c
    return p, sum(k for _, k in edges), sum(d for d, _ in edges), edges


def shadow_fails(name: str, lead: F, a_coef: F, entropy: str) -> bool:
    """Return whether lead N - L > A sum_i(1+log2 x_i) on the witness.

    Here x_i is K_i+1 for the shadow of L8833 and D_i+K_i for that of L8859.
    With R the least common denominator of lead N and A, the inequality is
    2^(R lead N) > P^R prod_i(2 x_i)^(R A), decided in integers.
    """
    p, n, _, edges = tolls_and_clocks(name)
    w = 1
    for d, k in edges:
        w *= 2 * (k + 1) if entropy == 'K+1' else 2 * (d + k)
    lead_n = lead * n
    r = (
        lead_n.denominator
        * a_coef.denominator
        // gcd(lead_n.denominator, a_coef.denominator)
    )
    return 2 ** int(lead_n * r) > p**r * w ** int(a_coef * r)


def check_caps(
    checker: Checker, samples_8833: list[F], samples_8859: list[tuple[F, F]]
) -> None:
    """Certify mean-clock caps and test each against the witnesses above it."""
    kappa = {}
    for name in WITNESSES:
        _, n, _, edges = tolls_and_clocks(name)
        kappa[name] = F(n, len(edges))
    above = 0
    for a_coef in samples_8833:
        cap = certified_cap(F(39, 1000), a_coef, F(1), 1)
        label = f'S8833 at A={a_coef}'
        checker.check(
            f'{label}: mean-clock cap certified and equal to its pinned value',
            cap is not None and cap == CAPS_8833[a_coef],
            f'{cap}',
        )
        if cap is None:
            continue
        print(f'    {label}: every cycle of F_h obeying it has mean clock < {cap}')
        for name, value in kappa.items():
            if value >= cap and min(k for _, k in WITNESSES[name][1]) >= 2:
                above += 1
                checker.check(
                    f'{label}: {name} lies above the cap and violates the inequality',
                    shadow_fails(name, F(99, 100), a_coef, 'K+1'),
                )
    for a_coef, eps in samples_8859:
        cap = certified_cap(F(39, 1000) - eps, a_coef, F(1631, 1000), 0)
        label = f'S8859 at A={a_coef}, eps={eps}'
        checker.check(
            f'{label}: mean-clock cap certified and equal to its pinned value',
            cap is not None and cap == CAPS_8859[(a_coef, eps)],
            f'{cap}',
        )
        if cap is None:
            continue
        print(f'    {label}: every cycle of F_h obeying it has mean clock < {cap}')
        for name, value in kappa.items():
            if value >= cap:
                above += 1
                checker.check(
                    f'{label}: {name} lies above the cap and violates the inequality',
                    shadow_fails(name, F(99, 100) - eps, a_coef, 'D+K'),
                )
    checker.check('some witness lies above some cap', above > 0, f'{above}')


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser('Check the finite steps of L15212.').parse_args()
    checker = Checker()
    check_constants(checker)
    reps = (1, 2, 3) if args.quick else (1, 2, 3, 10, 40)
    for name in WITNESSES:
        check_witness(checker, name, reps)
    if args.quick:
        samples_8833 = [F(1, 4), F(2)]
        samples_8859 = [(F(1, 4), F(0)), (F(2), F(0))]
    else:
        samples_8833 = [F(1, 8), F(1, 4), F(1, 2), F(1), F(7, 4), F(2)]
        samples_8859 = [
            (F(1, 8), F(0)),
            (F(1, 4), F(0)),
            (F(1, 4), F(1, 50)),
            (F(1), F(0)),
            (F(2), F(0)),
            (F(2), F(1, 50)),
        ]
    check_caps(checker, samples_8833, samples_8859)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
