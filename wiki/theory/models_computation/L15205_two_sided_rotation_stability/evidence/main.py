"""Check the two-sided stability law for rotation sums of integer words.

Run from the repository root with uv run --no-sync python and the path
wiki/theory/models_computation/L15205_two_sided_rotation_stability/evidence/main.py
Allow about two minutes. With --quick the run takes a few seconds.

A word of type (K, A) is an integer vector of length K and sum A. For
bases alpha > 1, beta > 0 and positive weights c_j the program computes
every rotation value V_r = sum_j c_j alpha^(P^r_j) in exact rational
arithmetic and checks:

- on every word with letters in [floor(A/K) - 2, ceil(A/K) + 2], for
  K <= 5 (K <= 3 with --quick), -K <= A <= 3K and eight base pairs:
  the profiles t, s are nonnegative and Theta^+, Theta^- and the support
  do not depend on the cut; clauses (i) and (ii) for the geometric
  weights and for two seeded random positive weight vectors per type;
  clause (iii) and its two-sided window; the two sharpness bounds on the
  extreme weights stated with (iii);
- that the upper halves of (i) and (ii) are not identities: some words
  have their largest (smallest) rotation away from every min-cut
  (max-cut);
- the extreme weights at the near-critical types (306, 485) and
  (665, 1054) of (2, 3), which show the window of (iii) is nearly
  attained;
- clause (iv) on every word with letters >= 1, K <= 6 (K <= 4) and
  K log2 3 < A <= 2K + 3: the points V_r/D, run through T, close up after
  A steps with the stated odd elements and halving counts, they repeat
  exactly when the word is a power of a shorter word, the least element
  is min_r V_r/D, and the two displayed bounds hold; the product of
  3 + 1/x_r is 2^A; every word of support one with A <= 2K has deficit
  depth 1, while deeper support-one words occur for A > 2K;
- the steps of clause (v) for every type with 2 <= K <= 24 (K <= 12) and
  3^K < 2^A <= 2^(3K): no rotation of a support-one word d 1_m of l, of
  any depth d that leaves the letters positive, has numerator divisible
  by D, and depth d >= 2 occurs only for A > 2K; on coprime types no
  rotation of the lower mechanical word has numerator divisible by D,
  and two of its cuts differ by one monomial; on noncoprime types the
  lower mechanical word is a g-th power and the block factor P has the
  properties the proof uses;
- the controls: positive integer cycles of 3x - 1 and 5x + 1 with odd
  start below 200 satisfy (ii) and (iii) with their own bases, and the
  cycles {5, 7} of 3x - 1 and {1, 3} of 5x + 1 have support 0 and 1, so
  the conclusion of (v) fails for those maps;
- the comparison with L2983 for the word whose only deficit is one unit
  at the position m with m A = 1 mod K: the bound of L2983 with K bins at
  the max-cut is below the first bound of (iv) at (5, 8), (41, 65) and
  (306, 485) and above N_L/D at (8, 13), with the digits the card quotes;
- the comparison of (v) with the bound of L15011 (a), the largest odd
  integer at most N_L/D, on every type with 2 <= K < 400 (K < 100) and
  K log2 3 < A < 2K: the number of types at which (v) is smaller, with
  delta < 1/4 and in all, that these include every type with
  delta < 0.147, that the absolute gap of (v) is below 0.81 when
  delta >= 1/4, that D never divides N_L, and the values the card quotes;
- the type (8, 13) witness: the gap word (2, 2, 1, 2, 1, 2, 1, 2) has
  N_U = 26815, largest rotation value 29407 and a single unit of excess.

Logarithms enter only through ln(alpha). The program encloses it between
two rationals by the atanh series with a certified tail, and every
comparison with kappa_- or kappa_+ uses the end of the enclosure that
makes the check harder. Powers alpha^delta are the exact rationals
alpha^A / beta^K. Clause (v) itself concerns cycles that are not known
to exist; the program checks the steps of its proof, not instances.
"""

from __future__ import annotations

import random
from fractions import Fraction
from itertools import product
from math import gcd

from tools import Checker, evidence_parser

BASES: tuple[tuple[Fraction, Fraction], ...] = (
    (Fraction(2), Fraction(3)),
    (Fraction(3), Fraction(2)),
    (Fraction(2), Fraction(1, 3)),
    (Fraction(2), Fraction(5)),
    (Fraction(11, 10), Fraction(5)),
    (Fraction(5, 4), Fraction(3)),
    (Fraction(3, 2), Fraction(7, 3)),
    (Fraction(7), Fraction(50)),
)
WORDS_CHECKED = {True: 2920, False: 132152}
# types with K log2 3 < A < 2K, those where (v) is below the odd floor, and
# the same two counts for delta < 1/4
FLOOR_TYPES = {True: (2005, 33, 25, 19), False: (32920, 150, 100, 79)}


def ln_enclosure(x: Fraction, bits: int = 96) -> tuple[Fraction, Fraction]:
    """Return rationals lo <= ln(x) <= hi for rational x >= 1."""

    def series(z: Fraction) -> tuple[Fraction, Fraction]:
        # ln z = 2 atanh(y), y = (z - 1)/(z + 1) <= 1/3 for 1 <= z < 2
        y = (z - 1) / (z + 1)
        y2 = y * y
        total = Fraction(0)
        term = y
        n = 0
        while True:
            total += term / (2 * n + 1)
            n += 1
            term *= y2
            tail = 2 * term / ((2 * n + 1) * (1 - y2))
            if tail < Fraction(1, 2**bits):
                break
        scale = 2**bits
        lo = 2 * total
        hi = 2 * total + tail
        lo = Fraction((lo.numerator * scale) // lo.denominator, scale)
        hi = Fraction(-((-hi.numerator * scale) // hi.denominator), scale)
        return (lo, hi)

    m = 0
    while x >= 2:
        x /= 2
        m += 1
    two_lo, two_hi = series(Fraction(2))
    rest_lo, rest_hi = series(x)
    return (m * two_lo + rest_lo, m * two_hi + rest_hi)


def upper(n: int, A: int, K: int) -> int:
    """Return U_n = ceil(n A / K)."""
    return -((-n * A) // K)


def lower(n: int, A: int, K: int) -> int:
    """Return L_n = floor(n A / K)."""
    return (n * A) // K


def prefixes(word: list[int]) -> list[int]:
    """Return E_0, ..., E_K of a word."""
    path = [0]
    for e in word:
        path.append(path[-1] + e)
    return path


def rotation_path(path: list[int], A: int, K: int, r: int) -> list[int]:
    """Return P^r_j = E_(r+j) - E_r for 0 <= j < K."""
    out = []
    for j in range(K):
        q, m = divmod(r + j, K)
        out.append(path[m] + q * A - path[r])
    return out


class Type:
    """Weights and constants of one type (K, A) for bases alpha, beta and weights c."""

    def __init__(self, alpha: Fraction, c: list[Fraction], K: int, A: int) -> None:
        """Precompute N_U, N_L and the weights pi^+, pi^-."""
        self.alpha, self.c, self.K, self.A = alpha, c, K, A
        self.U = [upper(j, A, K) for j in range(K)]
        self.L = [lower(j, A, K) for j in range(K)]
        self.powers: dict[int, Fraction] = {}
        self.NU = sum(c[j] * self.power(self.U[j]) for j in range(K))
        self.NL = sum(c[j] * self.power(self.L[j]) for j in range(K))
        self.pip = [c[j] * self.power(self.U[j]) / self.NU for j in range(K)]
        self.pim = [c[j] * self.power(self.L[j]) / self.NL for j in range(K)]

    def power(self, n: int) -> Fraction:
        """Return alpha^n with a cache."""
        if n not in self.powers:
            self.powers[n] = self.alpha**n
        return self.powers[n]

    def values(
        self, word: list[int]
    ) -> tuple[list[int], list[list[int]], list[Fraction]]:
        """Return the path, the rotation paths and the rotation values."""
        path = prefixes(word)
        paths = [rotation_path(path, self.A, self.K, r) for r in range(self.K)]
        vals = [sum(self.c[j] * self.power(p[j]) for j in range(self.K)) for p in paths]
        return (path, paths, vals)


def cuts(path: list[int], A: int, K: int) -> tuple[list[int], list[int]]:
    """Return the min-cuts and max-cuts, from K H_n = K E_n - n A."""
    h = [K * path[n] - n * A for n in range(K)]
    return (
        [r for r in range(K) if h[r] == min(h)],
        [r for r in range(K) if h[r] == max(h)],
    )


def profiles(typ: Type, word: list[int]) -> dict:
    """Return rho^+, rho^-, the middle sums and the Theta values at every cut."""
    path, paths, vals = typ.values(word)
    mins, maxs = cuts(path, typ.A, typ.K)
    K = typ.K
    out = {
        'rp': max(vals) / typ.NU - 1,
        'rm': 1 - min(vals) / typ.NL,
        'plus': [],
        'minus': [],
        'nonneg': True,
        'argmax_at_cut': any(vals[r] == max(vals) for r in mins),
        'argmin_at_cut': any(vals[r] == min(vals) for r in maxs),
    }
    for r in mins:
        t = [paths[r][j] - typ.U[j] for j in range(K)]
        out['nonneg'] &= min(t) >= 0 and t[0] == 0
        theta = sum(typ.power(x) - 1 for x in t)
        mid = sum(typ.pip[j] * (typ.power(t[j]) - 1) for j in range(K))
        out['plus'].append((theta, mid, sorted(t)))
    for r in maxs:
        s = [typ.L[j] - paths[r][j] for j in range(K)]
        out['nonneg'] &= min(s) >= 0 and s[0] == 0
        theta = sum(1 - 1 / typ.power(x) for x in s)
        mid = sum(typ.pim[j] * (1 - 1 / typ.power(s[j])) for j in range(K))
        out['minus'].append((theta, mid, sum(1 for x in s if x >= 1)))
    return out


def box_words(K: int, A: int) -> list[list[int]]:
    """Return every word of type (K, A) with letters within 2 of A/K."""
    lo, hi = A // K - 2, -((-A) // K) + 2
    words = []
    for head in product(range(lo, hi + 1), repeat=K - 1):
        last = A - sum(head)
        if lo <= last <= hi:
            words.append([*list(head), last])
    return words


def root_lower(alpha: Fraction, k: int, bits: int = 40) -> Fraction:
    """Return a dyadic r >= 1 with r^k <= alpha, within 2^-bits of alpha^(1/k)."""
    lo, hi = Fraction(1), Fraction(alpha)
    for _ in range(bits):
        mid = (lo + hi) / 2
        mid = Fraction(int(mid * 2**bits), 2**bits)
        if mid**k <= alpha:
            lo = mid
        else:
            hi = mid
    return lo


def window(
    alpha: Fraction, beta: Fraction, K: int, A: int, ln: tuple[Fraction, Fraction]
) -> dict:
    """Return rational bounds for kappa_-, kappa_+ and for the sharpness envelopes."""
    ratio = alpha**A / beta**K
    lift = ratio if ratio >= 1 else 1 / ratio
    lo, hi = ln
    g = gcd(K, A) if A != 0 else K
    k = K // g
    root_lo = root_lower(alpha, k)
    return {
        'km_hi': hi / (lift * (alpha - 1) * K),
        'kp_lo': alpha * lift * lo / ((alpha - 1) * K),
        'min_env_lo': root_lo * lift**2 * lo / (alpha - 1),
        'max_env_hi': alpha * hi / (lift**2 * (alpha - 1) * root_lo),
    }


def check_words(chk: Checker, kmax: int, quick: bool) -> None:
    """Check clauses (i)-(iii) and cut independence on every word of the box."""
    rng = random.Random(20261224)
    fails = dict.fromkeys(
        ('lemma', 'cut', 'i', 'ii', 'iii', 'win', 'env', 'iw', 'iiw'), 0
    )
    count = 0
    off_plus = off_minus = 0
    for alpha, beta in BASES:
        ln = ln_enclosure(alpha)
        for K in range(1, kmax + 1):
            for A in range(-K, 3 * K + 1):
                geo = Type(alpha, [beta ** (K - 1 - j) for j in range(K)], K, A)
                rand = [
                    Type(
                        alpha,
                        [
                            Fraction(rng.randint(1, 50), rng.randint(1, 50))
                            for _ in range(K)
                        ],
                        K,
                        A,
                    )
                    for _ in range(2)
                ]
                bound = window(alpha, beta, K, A, ln)
                weights = geo.pip + geo.pim
                if not all(bound['km_hi'] <= p <= bound['kp_lo'] for p in weights):
                    fails['iii'] += 1
                for pis in (geo.pip, geo.pim):
                    if not (
                        K * min(pis) <= bound['min_env_lo']
                        and K * max(pis) >= bound['max_env_hi']
                    ):
                        fails['env'] += 1
                for word in box_words(K, A):
                    count += 1
                    prof = profiles(geo, word)
                    fails['lemma'] += not prof['nonneg']
                    if (
                        len({x[0] for x in prof['plus']}) != 1
                        or len({tuple(x[2]) for x in prof['plus']}) != 1
                    ):
                        fails['cut'] += 1
                    if (
                        len({x[0] for x in prof['minus']}) != 1
                        or len({x[2] for x in prof['minus']}) != 1
                    ):
                        fails['cut'] += 1
                    off_plus += not prof['argmax_at_cut']
                    off_minus += not prof['argmin_at_cut']
                    for theta, mid, _ in prof['plus']:
                        if not (
                            min(geo.pip) * theta
                            <= mid
                            <= prof['rp']
                            <= max(geo.pip) * theta
                        ):
                            fails['i'] += 1
                        if not (
                            bound['km_hi'] * theta
                            <= prof['rp']
                            <= bound['kp_lo'] * theta
                        ):
                            fails['win'] += 1
                    for theta, mid, _ in prof['minus']:
                        if not (
                            min(geo.pim) * theta
                            <= mid
                            <= prof['rm']
                            <= max(geo.pim) * theta
                        ):
                            fails['ii'] += 1
                        if not (
                            bound['km_hi'] * theta
                            <= prof['rm']
                            <= bound['kp_lo'] * theta
                        ):
                            fails['win'] += 1
                    for typ in rand:
                        other = profiles(typ, word)
                        for theta, mid, _ in other['plus']:
                            if not (
                                min(typ.pip) * theta
                                <= mid
                                <= other['rp']
                                <= max(typ.pip) * theta
                            ):
                                fails['iw'] += 1
                        for theta, mid, _ in other['minus']:
                            if not (
                                min(typ.pim) * theta
                                <= mid
                                <= other['rm']
                                <= max(typ.pim) * theta
                            ):
                                fails['iiw'] += 1
    chk.check(
        f'{count} words checked, the count fixed by the grid',
        count == WORDS_CHECKED[quick],
    )
    chk.check(
        'profiles are nonnegative and vanish at the cut',
        fails['lemma'] == 0,
        str(fails['lemma']),
    )
    chk.check(
        'Theta^+, Theta^-, the support and the sorted excess do not depend on the cut',
        fails['cut'] == 0,
    )
    chk.check('clause (i), geometric weights', fails['i'] == 0, str(fails['i']))
    chk.check('clause (ii), geometric weights', fails['ii'] == 0, str(fails['ii']))
    chk.check('clause (i), random positive weights', fails['iw'] == 0, str(fails['iw']))
    chk.check(
        'clause (ii), random positive weights', fails['iiw'] == 0, str(fails['iiw'])
    )
    chk.check(
        'clause (iii): every weight in [kappa_-, kappa_+]',
        fails['iii'] == 0,
        str(fails['iii']),
    )
    chk.check(
        'clause (iii): kappa_- Theta <= rho <= kappa_+ Theta',
        fails['win'] == 0,
        str(fails['win']),
    )
    chk.check(
        'sharpness envelopes of the extreme weights',
        fails['env'] == 0,
        str(fails['env']),
    )
    chk.check('some largest rotation lies away from every min-cut', off_plus > 0)
    chk.check('some smallest rotation lies away from every max-cut', off_minus > 0)
    print(
        f'  largest rotation off the min-cuts: {off_plus};'
        f' smallest off the max-cuts: {off_minus}'
    )


def check_near_critical(chk: Checker) -> None:
    """Check that the extreme weights nearly attain the window at two (2, 3) types."""
    alpha, beta = Fraction(2), Fraction(3)
    lo, hi = ln_enclosure(alpha)
    for K, A in ((306, 485), (665, 1054)):
        typ = Type(alpha, [beta ** (K - 1 - j) for j in range(K)], K, A)
        for name, pis in (('pi^+', typ.pip), ('pi^-', typ.pim)):
            small = K * min(pis) / lo
            large = K * max(pis) / hi
            chk.check(
                f'({K}, {A}): K min {name} < 1.002 ln 2 and K max {name} > 1.99 ln 2',
                small < Fraction(1002, 1000) and large > Fraction(199, 100),
            )
            print(
                f'    K min {name}/ln 2 = {float(small):.6f},'
                f' K max {name}/ln 2 = {float(large):.6f}'
            )


def run_t(x: Fraction, steps: int) -> list[Fraction]:
    """Return x, T(x), ..., the first steps values of the shortcut map on Z_(2)."""
    out = [x]
    for _ in range(steps - 1):
        x = (3 * x + 1) / 2 if x.numerator % 2 else x / 2
        out.append(x)
    return out


def check_cycles(chk: Checker, kmax: int) -> None:
    """Check clause (iv) on every positive-letter word of the small (2, 3) types."""
    hi = ln_enclosure(Fraction(2))[1]
    count = deep = 0
    fails = dict.fromkeys(
        ('orbit', 'repeat', 'least', 'theta', 'sigma', 'product', 'depth'), 0
    )
    for K in range(1, kmax + 1):
        for A in range(K, 2 * K + 4):
            D = 2**A - 3**K
            if D <= 0:
                continue
            typ = Type(
                Fraction(2), [Fraction(3) ** (K - 1 - j) for j in range(K)], K, A
            )
            shrink = Fraction(3**K, 2**A)  # 2^(-delta)
            for head in product(range(1, A + 1), repeat=K - 1):
                last = A - sum(head)
                if last < 1:
                    continue
                word = [*list(head), last]
                count += 1
                _, _, vals = typ.values(word)
                points = [v / D for v in vals]
                orbit = run_t(points[0], A + 1)
                odd = [x for x in orbit[:A] if x.numerator % 2]
                gaps = [i for i, x in enumerate(orbit[:A]) if x.numerator % 2]
                halvings = [b - a for a, b in zip(gaps, [*gaps[1:], A])]
                if orbit[A] != points[0] or odd != points or halvings != word:
                    fails['orbit'] += 1
                is_power = any(
                    K % n == 0 and word == word[:n] * (K // n) for n in range(1, K)
                )
                fails['repeat'] += (len(set(points)) < K) != is_power
                if min(orbit[:A]) != min(vals) / D:
                    fails['least'] += 1
                prof = profiles(typ, word)
                theta, _, sigma = prof['minus'][0]
                x_min = min(vals) / D
                first = typ.NL / D * (1 - shrink * hi * theta / K)
                second = typ.NL / D * (1 - shrink * hi * sigma / (2 * K))
                fails['theta'] += not x_min <= first
                fails['sigma'] += not first <= second
                closure = Fraction(1)
                for x in points:
                    closure *= 3 + 1 / x
                fails['product'] += closure != 2**A
                if sigma == 1:
                    path = prefixes(word)
                    r = cuts(path, A, K)[1][0]
                    p = rotation_path(path, A, K, r)
                    depth = max(typ.L[j] - p[j] for j in range(K))
                    fails['depth'] += A <= 2 * K and depth != 1
                    deep += depth >= 2
    chk.check(
        f'clause (iv): {count} words give T-cycles with the stated odd points',
        fails['orbit'] == 0,
    )
    chk.check(
        'clause (iv): the points repeat exactly when the word is a power',
        fails['repeat'] == 0,
    )
    chk.check('clause (iv): the least element is min_r V_r/D', fails['least'] == 0)
    chk.check(
        'clause (iv): the Theta^- bound', fails['theta'] == 0, str(fails['theta'])
    )
    chk.check(
        'clause (iv): the support bound', fails['sigma'] == 0, str(fails['sigma'])
    )
    chk.check('clause (v): the product of 3 + 1/x_r is 2^A', fails['product'] == 0)
    chk.check(
        'clause (v): support one with A <= 2K has depth 1',
        fails['depth'] == 0,
        str(fails['depth']),
    )
    chk.check('support one of depth >= 2 occurs for A > 2K', deep > 0, str(deep))
    print(f'  support-one words of depth >= 2 (all with A > 2K): {deep}')


def numerators(word: list[int]) -> list[int]:
    """Return the (2, 3) rotation numerators of a word."""
    K, A = len(word), sum(word)
    path = prefixes(word)
    return [
        sum(3 ** (K - 1 - j) * 2 ** p[j] for j in range(K))
        for p in (rotation_path(path, A, K, r) for r in range(K))
    ]


def check_integer_steps(chk: Checker, kmax: int) -> None:
    """Check the finite steps of clause (v)."""
    fails = dict.fromkeys(('mech', 'mono', 'block', 'one', 'diff', 'shape', 'deep'), 0)
    types = coprime = support_one = deep = 0
    for K in range(2, kmax + 1):
        for A in range(K, 3 * K + 1):
            D = 2**A - 3**K
            if D <= 0:
                continue
            types += 1
            L = [lower(j, A, K) for j in range(K + 1)]
            word = [L[j + 1] - L[j] for j in range(K)]
            nums = numerators(word)
            g = gcd(K, A)
            if g == 1:
                coprime += 1
                fails['mech'] += any(n % D == 0 for n in nums)
                # rotation r of the lower word has path floor(j theta + phi_r)
                phase = {(r * A) % K: r for r in range(K)}
                j = next(j for j in range(1, K) if (j * A) % K == 1)
                diff = nums[phase[K - 1]] - nums[phase[K - 2]]
                fails['mono'] += diff != 3 ** (K - 1 - j) * 2 ** (upper(j, A, K) - 1)
            else:
                k, a = K // g, A // g
                P, rem = divmod(D, 2**a - 3**k)
                ok = rem == 0 and P > 1 and gcd(P, 6) == 1 and nums[0] % P == 0
                ok &= word == word[:k] * g
                fails['block'] += not ok
            for m in range(1, K):
                for d in range(1, word[m - 1]):
                    support_one += 1
                    deep += d >= 2
                    fails['deep'] += d >= 2 and A <= 2 * K
                    v = list(word)
                    v[m - 1] -= d
                    v[m] += d
                    path = prefixes(v)
                    h = [K * path[n] - n * A for n in range(K)]
                    s = [L[n] - path[n] for n in range(K)]
                    fails['shape'] += not (
                        h[0] == max(h) and s == [d * (n == m) for n in range(K)]
                    )
                    vnums = numerators(v)
                    fails['one'] += any(n % D == 0 for n in vnums)
                    if g > 1 and d == 1:
                        mono = 3 ** (K - 1 - m) * 2 ** (L[m] - 1)
                        fails['diff'] += nums[0] - vnums[0] != mono
    print(
        f'  {types} types, {coprime} coprime, {support_one} support-one words,'
        f' {deep} of depth >= 2'
    )
    chk.check(
        'coprime types: no rotation of the lower mechanical word is integral',
        fails['mech'] == 0,
    )
    chk.check(
        'coprime types: two cuts of the mechanical word differ by one monomial',
        fails['mono'] == 0,
    )
    chk.check(
        'noncoprime types: P > 1, prime to 6, divides N(l); l is a g-th power',
        fails['block'] == 0,
    )
    chk.check(
        'a carry d 1_m of l has path L - d 1_m with max-cut 0', fails['shape'] == 0
    )
    chk.check('a carry of depth d >= 2 occurs only for A > 2K', fails['deep'] == 0)
    chk.check(
        'no rotation of a support-one word of any depth is integral', fails['one'] == 0
    )
    chk.check(
        'noncoprime types: N(l) - N(v) is the stated monomial for depth 1',
        fails['diff'] == 0,
    )


def odd_cycles(m: int, sign: int, bound: int) -> list[list[int]]:
    """Return the positive integer cycles of x -> (m x + sign)/2^e.

    Only cycles through an odd start below bound are found.
    """
    found: dict[int, list[int]] = {}
    for start in range(1, bound, 2):
        seen: list[int] = []
        x = start
        while x not in seen and x < 10**9 and len(seen) < 500:
            seen.append(x)
            y = m * x + sign
            while y % 2 == 0:
                y //= 2
            x = y
        if x in seen:
            cyc = seen[seen.index(x) :]
            found.setdefault(min(cyc), cyc)
    return list(found.values())


def check_controls(chk: Checker) -> None:
    """Check (ii), (iii) and the clause (iv) bound on 3x - 1 and 5x + 1 cycles."""
    sigmas: dict[tuple[int, int, int], int] = {}
    fails = 0
    for m, sign in ((3, -1), (5, 1)):
        alpha, beta = Fraction(2), Fraction(m)
        ln = ln_enclosure(alpha)
        for cyc in odd_cycles(m, sign, 200):
            word = []
            for x in cyc:
                y, e = m * x + sign, 0
                while y % 2 == 0:
                    y, e = y // 2, e + 1
                word.append(e)
            K, A = len(word), sum(word)
            D = 2**A - m**K
            typ = Type(alpha, [beta ** (K - 1 - j) for j in range(K)], K, A)
            _, _, vals = typ.values(word)
            ok = [sign * v / D for v in vals] == [Fraction(x) for x in cyc]
            prof = profiles(typ, word)
            bound = window(alpha, beta, K, A, ln)
            theta, mid, sigma = prof['minus'][0]
            ok &= min(typ.pim) * theta <= mid <= prof['rm'] <= max(typ.pim) * theta
            ok &= bound['km_hi'] * theta <= prof['rm'] <= bound['kp_lo'] * theta
            ok &= Fraction(min(cyc)) <= typ.NL / abs(D) * (1 - bound['km_hi'] * theta)
            fails += not ok
            sigmas[(m, sign, min(cyc))] = sigma
            print(
                f'    {m}x{sign:+d} cycle at {min(cyc)}: word {word}, support {sigma}'
            )
    chk.check('controls satisfy (ii), (iii) and the (iv) bound', fails == 0)
    chk.check('3x - 1 cycle {5, 7} has support 0', sigmas.get((3, -1, 5)) == 0)
    chk.check('5x + 1 cycle {1, 3} has support 1', sigmas.get((5, 1, 1)) == 1)


def check_depth_mass(chk: Checker) -> None:
    """Compare the bound of L2983 at a max-cut with the first bound of (iv)."""
    ln_lo, ln_hi = ln_enclosure(Fraction(2))
    # leading four decimals of the two bounds in units of N_L/D
    quoted = {
        (5, 8): (9167, 9342),
        (8, 13): (10481, 9653),
        (41, 65): (9893, 9916),
        (306, 485): (9982, 9988),
    }
    for (K, A), digits in quoted.items():
        L = [lower(j, A, K) for j in range(K + 1)]
        m = next(j for j in range(1, K) if (j * A) % K == 1)
        path = [L[j] - (j == m) for j in range(K + 1)]
        word = [path[j + 1] - path[j] for j in range(K)]
        NL = sum(3 ** (K - 1 - j) * 2 ** L[j] for j in range(K))
        value = numerators(word)[0]
        root_lo = root_lower(Fraction(2), K)
        root_hi = root_lo + Fraction(1, 2**40)
        ok = min(word) >= 1 and root_lo**K <= 2 < root_hi**K
        # 2^(-r/K) = 2^((K - r)/K) / 2, r = t A mod K
        mass = [
            Fraction(2**A, 3)
            * sum(
                root ** (K - (t * A) % K) / 2 / 2 ** (L[t] - path[t]) if t else 1
                for t in range(K)
            )
            / NL
            for root in (root_lo, root_hi)
        ]
        shrink = Fraction(3**K, 2**A)  # 2^(-delta), and Theta^- = 1/2
        first = [1 - shrink * ln / (2 * K) for ln in (ln_hi, ln_lo)]
        ok &= Fraction(value, NL) < mass[0]
        ok &= mass[0] > 1 if (K, A) == (8, 13) else mass[1] < first[0]
        ok &= [int(10**4 * x) for x in mass] == [digits[0]] * 2
        ok &= [int(10**4 * x) for x in first] == [digits[1]] * 2
        chk.check(f'({K}, {A}): L2983 at the max-cut against the bound of (iv)', ok)


def check_odd_floor(chk: Checker, kmax: int, quick: bool) -> None:
    """Compare the bound of (v) with the largest odd integer at most N_L/D."""
    ln_lo, ln_hi = ln_enclosure(Fraction(2))
    # odd floor and 10^4 times the bound of (v), rounded down
    quoted = {
        (5, 8): (23, 213094),
        (8, 13): (7, 82739),
        (10, 16): (23, 230059),
        (41, 65): (867, 8526467),
        (306, 485): (72057, 718950068),
    }
    types = better = small = small_better = 0
    decided = integral = gap_ok = digits_ok = True
    near: tuple[int, int] | None = None
    for K in range(2, kmax):
        for A in range(K, 2 * K):
            D = 2**A - 3**K
            if D <= 0:
                continue
            types += 1
            NL = sum(3 ** (K - 1 - j) << lower(j, A, K) for j in range(K))
            integral &= NL % D != 0
            floor = NL // D
            floor -= floor % 2 == 0
            # (N_L/D)(1 - 2^(-delta) ln 2/K) = num/den at each end of ln 2
            ends = []
            for ln in (ln_lo, ln_hi):
                scale = 2**A * K * ln.denominator
                ends.append((NL * (scale - 3**K * ln.numerator), D * scale))
            below = [num < floor * den for num, den in ends]
            decided &= below[0] == below[1]
            better += below[0]
            if 2 ** (4 * A) < 2 * 3 ** (4 * K):
                small += 1
                small_better += below[0]
            else:
                # (N_L/D) 2^(-delta) ln 2/K < 81/100
                gap_ok &= 100 * NL * 3**K * ln_hi < 81 * D * 2**A * K
            # the least 2^A/3^K = 2^delta among the types where (v) is not smaller
            if not below[0] and (
                near is None or 2**A * 3 ** near[0] < 2 ** near[1] * 3**K
            ):
                near = (K, A)
            if (K, A) in quoted:
                digits = [10**4 * num // den for num, den in ends]
                digits_ok &= (floor, digits) == (
                    quoted[(K, A)][0],
                    [quoted[(K, A)][1]] * 2,
                )
    chk.check(
        f'(v) is below the odd floor of N_L/D at {better} of {types} types',
        decided and (types, better, small, small_better) == FLOOR_TYPES[quick],
        str((types, better, small, small_better)),
    )
    print(f'  of the {small} types with delta < 1/4, at {small_better}')
    chk.check('the absolute gap of (v) is below 0.81 when delta >= 1/4', gap_ok)
    chk.check('D does not divide N_L at any of these types', integral)
    chk.check(
        '(v) is below the odd floor whenever delta < 0.147',
        near is not None and 2 ** (1000 * near[1]) > 2**147 * 3 ** (1000 * near[0]),
        str(near),
    )
    chk.check('(v) against the odd floor: the quoted values', digits_ok)


def check_witness(chk: Checker) -> None:
    """Check the type (8, 13) witness."""
    word = [2, 2, 1, 2, 1, 2, 1, 2]
    typ = Type(Fraction(2), [Fraction(3) ** (7 - j) for j in range(8)], 8, 13)
    _, _, vals = typ.values(word)
    prof = profiles(typ, word)
    theta, mid, excess = prof['plus'][0]
    ok = typ.NU == 26815 and max(vals) == 29407 and excess == [0] * 7 + [1]
    ok &= theta == 1 and mid == prof['rp'] == Fraction(2592, 26815)
    chk.check('type (8, 13) witness: N_U = 26815, maximum 29407 = N_U + 2592', ok)


def main() -> int:
    """Run every check."""
    args = evidence_parser(__doc__ or 'Check the two-sided stability law.').parse_args()
    chk = Checker()
    quick = bool(args.quick)
    check_words(chk, 3 if quick else 5, quick)
    check_near_critical(chk)
    check_cycles(chk, 4 if quick else 6)
    check_integer_steps(chk, 12 if quick else 24)
    check_controls(chk)
    check_depth_mass(chk)
    check_odd_floor(chk, 100 if quick else 400, quick)
    check_witness(chk)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
