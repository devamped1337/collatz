"""Test the finite steps behind the rate for the label law of every offset.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14719_rate_of_the_label_law_for_every_offset/evidence/main.py
It takes under a minute and needs no data files. Use --quick for smaller
ranges. The checks cover the integer inequalities behind the constants, the
elementary facts on steps, parity words and offsets, the label, the starts
with few odd steps in an octave above the offset, the image of the odd
branch, and each exact step of the averaging over one step at small heights.
All of these use exact integer or rational arithmetic. One check evaluates
the series D(h) in floating point with a wide margin. The checks do not test
the residue estimate taken from L15322, the renewal estimate taken from the
proof of L14159, any limit, or any rate. The tables printed at the end are
observations.
"""

from __future__ import annotations

import random
from collections import Counter
from decimal import Decimal, getcontext
from fractions import Fraction
from math import ceil, exp, isqrt, pi, sqrt

from tools import Checker, evidence_parser


TILT = 16  # sites are compared through 2^(t/16)
OFFSETS = (1, -1, 5, -5, 7, -7, 11, -11, 13, -17, 23, -23, 35, -35)
SMALL_OFFSETS = (1, -1, 5, -5, 7, -11, -17, 23)
LARGE_OFFSETS = (1, -1, 5, -7, 23, -35, 1001, -12347)
CAP = 10**6  # no orbit of the tests is longer than this before it repeats


def step(q: int, x: int) -> int:
    """Apply T_q once on the integers, with T_q(0) = 0."""
    return x // 2 if x % 2 == 0 else (3 * x + q) // 2


def is_fixed(q: int, x: int) -> bool:
    """Test 2^(s/16) |T_q^s x| >= |x| for every s >= 1, in integers."""
    top = abs(x) ** TILT
    u, s = x, 0
    # a site has absolute value >= 1, so nothing remains once 2^s >= |x|^16
    while 2**s < top:
        s += 1
        u = step(q, u)
        if 2**s * abs(u) ** TILT < top:
            return False
    return True


def label_by_definition(q: int, x: int) -> int:
    """Return the site at the earliest minimum of 2^(t/16) |T_q^t x|."""
    top = abs(x) ** TILT
    best, site = top, x
    u, s = x, 0
    while 2**s < top:
        s += 1
        u = step(q, u)
        value = 2**s * abs(u) ** TILT
        if value < best:
            best, site = value, u
    return site


class Labels:
    """Labels and fixed points of one offset, with a memo."""

    def __init__(self: Labels, q: int) -> None:
        """Bind the offset."""
        self.q = q
        self._label: dict[int, int] = {}
        self._fixed: dict[int, bool] = {}

    def fixed(self: Labels, x: int) -> bool:
        """Return whether x is a fixed point of the label."""
        if x not in self._fixed:
            self._fixed[x] = is_fixed(self.q, x)
        return self._fixed[x]

    def label(self: Labels, x: int) -> int:
        """Return the label of x by stepping to the first fixed point."""
        path = []
        while x not in self._label:
            if self.fixed(x):
                self._label[x] = x
                break
            path.append(x)
            x = step(self.q, x)
        value = self._label[x]
        for y in path:
            self._label[y] = value
        return value

    def law(self: Labels, starts: range | list[int]) -> Counter[int]:
        """Count the labels of the given starts."""
        return Counter(self.label(x) for x in starts)

    def fixed_count(self: Labels, bound: int) -> int:
        """Count the fixed points x with 1 <= |x| <= bound."""
        return sum(self.fixed(x) + self.fixed(-x) for x in range(1, bound + 1))


def distance(
    first: Counter[int], size1: int, second: Counter[int], size2: int
) -> Fraction:
    """Return the first norm of the difference of two normalized counts."""
    keys = set(first) | set(second)
    return sum(
        (abs(Fraction(first[k], size1) - Fraction(second[k], size2)) for k in keys),
        Fraction(0),
    )


def lift(q: int, word: list[int]) -> int:
    """Return the residue modulo 2^n whose first n parities are the word."""
    r, u, odd = 0, 0, 0
    for j, bit in enumerate(word):
        # adding 2^j to the start adds 3^odd to the site at step j
        if u % 2 != bit:
            r += 2**j
            u += 3**odd
        odd += bit
        u = step(q, u)
    return r


def cycle_of(q: int, x: int, memo: dict[int, int]) -> int:
    """Return the least member of the cycle that the orbit of x enters."""
    path = []
    seen = set()
    while x not in memo and x not in seen:
        if len(path) > CAP:
            raise RuntimeError(f'orbit of T_{q} too long')
        seen.add(x)
        path.append(x)
        x = step(q, x)
    if x in memo:
        value = memo[x]
    else:
        value = min(path[path.index(x) :])
    for y in path:
        memo[y] = value
    return value


def first_site(q: int, x: int, targets: frozenset[int]) -> int | None:
    """Return the first site of the orbit of x in the targets, or None."""
    seen = set()
    while x not in seen:
        if x in targets:
            return x
        if len(seen) > CAP:
            raise RuntimeError(f'orbit of T_{q} too long')
        seen.add(x)
        x = step(q, x)
    return None


def check_constants(checker: Checker) -> None:
    """Test the integer inequalities of Section 1 of the proof."""
    checker.check(
        '(7/6) (3/4)^(57/100) < 1, as 7^100 3^57 < 6^100 4^57',
        7**100 * 3**57 < 6**100 * 4**57,
    )
    checker.check(
        '(57/100) log_2 3 < 15/16, as 3^76 < 2^125',
        3**76 < 2**125,
    )
    # 5 * 2^(kappa n) <= 2^n is 5^1600 3^(912 n) <= 2^(1500 n)
    holds = [5**1600 * 3 ** (912 * n) <= 2 ** (1500 * n) for n in (68, 69)]
    checker.check(
        '5 * 2^(kappa n) <= 2^n holds from n = 69 on and fails at n = 68',
        holds == [False, True] and 3**912 < 2**1500,
    )


def check_steps(checker: Checker, quick: bool) -> None:
    """Test the facts 1.1 to 1.3 on steps, parity words and offsets."""
    rng = random.Random(14719)
    bound = 2**9 if quick else 2**11
    good = True
    for q in OFFSETS:
        size = abs(q)
        parents: dict[int, set[int]] = {}
        for x in [*range(-bound, 0), *range(1, bound + 1)]:
            y = step(q, x)
            good &= y != 0
            good &= abs(y) + size <= 2 * (abs(x) + size)
            parents.setdefault(y, set()).add(x)
        for y, found in parents.items():
            allowed = {2 * y}
            if (2 * y - q) % 3 == 0:
                allowed.add((2 * y - q) // 3)
            good &= found <= allowed
    checker.check(
        'No step reaches 0, |Tx| + Q <= 2 (|x| + Q), and a site has at most '
        'the parents 2z and (2z - q)/3',
        good,
    )
    good = True
    for q in OFFSETS:
        for n in range(1, 8 if quick else 11):
            for base in (0, -(2 ** (n - 1)), rng.randrange(-(10**6), 10**6)):
                words = set()
                for x in range(base, base + 2**n):
                    word = []
                    u = x
                    for _ in range(n):
                        word.append(u % 2)
                        u = step(q, u)
                    words.add(tuple(word))
                good &= len(words) == 2**n
    checker.check(
        'Among 2^n consecutive integers the first n parities take every word once',
        good,
    )
    good = True
    for q in OFFSETS:
        starts = [rng.randrange(1, 10**9) * rng.choice((1, -1)) for _ in range(40)]
        for x in [*starts, 1, -1, 3, -3, 27, -27]:
            u, odd = x, 0
            for n in range(1, 41 if quick else 81):
                odd += u % 2
                u = step(q, u)
                # T^n x = 3^J 2^(-n) x + q U with 0 <= U <= (3/2)^J - 1
                rest = 2**n * u - 3**odd * x
                good &= rest % q == 0
                offset = rest // q
                good &= 0 <= offset <= 3**odd * 2 ** (n - odd) - 2**n
    checker.check(
        'T^n x = 3^J 2^(-n) x + q U with 0 <= U <= (3/2)^J - 1',
        good,
    )


def check_labels(checker: Checker, quick: bool) -> dict[int, Labels]:
    """Test the facts of Section 2 on the label and return the memos."""
    bound = 2**10 if quick else 2**12
    tables = {q: Labels(q) for q in OFFSETS}
    points = True
    steps = True
    same = True
    shares = []
    for q, table in tables.items():
        fixed = 0
        for x in [*range(-bound, 0), *range(1, bound + 1)]:
            value = table.label(x)
            points &= table.fixed(value) and value % 2 == 1
            if table.fixed(x):
                fixed += x > 0
                points &= value == x
            else:
                steps &= table.label(step(q, x)) == value
            if abs(x) <= bound // 8:
                same &= label_by_definition(q, x) == value
        shares.append((q, fixed))
    checker.check('Every label is an odd fixed point of the label', points)
    checker.check('Off the fixed points the label of Tx is the label of x', steps)
    checker.check(
        'Stepping to the first fixed point gives the earliest tilted minimum',
        same,
    )
    print(f'  observed: fixed points of the label in [1, {bound}], by offset:')
    print('   ', ', '.join(f'{q}: {n}' for q, n in shares))
    return tables


def check_few_odd_steps(checker: Checker, quick: bool) -> None:
    """Test the octave step of Lemma 2.3 on starts with prescribed parity words."""
    rng = random.Random(1909)
    trials = 4 if quick else 12
    words_ok = True
    sizes = True
    moved = True
    cases = 0
    for q in LARGE_OFFSETS:
        size = abs(q)
        e = (size - 1).bit_length()
        for n in (69, 70, 96, 150):
            top = (57 * n - 1) // 100  # the largest J with J < 57 n / 100
            words = []
            for _ in range(trials):
                ones = set(rng.sample(range(n), top))
                words.append([int(i in ones) for i in range(n)])
                words.append([rng.randrange(2) for _ in range(n)])
            for word in words:
                if 100 * sum(word) >= 57 * n:
                    continue
                r = lift(q, word)
                ks = {2**e, 2 ** (e + 1) - 1, rng.randrange(2**e, 2 ** (e + 1))}
                ks |= {-k - 1 for k in ks}
                for k in ks:
                    x = r + 2**n * k
                    if not 2 ** (n + e) <= abs(x) < 2 ** (n + e + 1):
                        continue
                    cases += 1
                    u, odd = x, 0
                    seen = []
                    for _ in range(n):
                        seen.append(u % 2)
                        odd += u % 2
                        u = step(q, u)
                    words_ok &= seen == word
                    sizes &= abs(u) < 5 * size * 3**odd
                    moved &= 2**n * abs(u) ** TILT < abs(x) ** TILT
                    moved &= not is_fixed(q, x)
    checker.check(
        'The lifted residue has the prescribed parity word',
        words_ok and cases > 0,
    )
    checker.check(
        'With J < 57n/100 and 2^(n+e) <= |x| < 2^(n+e+1): |T^n x| < 5 Q 3^J',
        sizes,
    )
    checker.check(
        'Such a start with n >= 69 has 2^(n/16) |T^n x| < |x| and is not fixed',
        moved,
    )
    print(f'  observed: {cases} starts with prescribed parity words were tested')


def check_odd_branch(checker: Checker, quick: bool) -> None:
    """Test Step 3 of Proposition 3.1: the image of the odd starts."""
    good = True
    close = True
    for q in OFFSETS:
        size = abs(q)
        for t in range(1, 6 if quick else 9):
            for factor in (Fraction(1), Fraction(4, 3), Fraction(17, 10)):
                real = size * 2**t * factor
                n = real.numerator // real.denominator
                n2 = (3 * real / 2).numerator // (3 * real / 2).denominator
                m = (n + 1) // 2
                a = ((q - 3) // 2) % 3
                good &= a == (2 * q) % 3
                images = {step(q, x) for x in range(1, n + 1, 2)}
                low, high = (q + 3) // 2, 3 * m + (q - 3) // 2
                good &= images == {y for y in range(low, high + 1) if y % 3 == a}
                good &= 0 not in images and len(images) == m
                target = {y for y in range(1, n2 + 1) if y % 3 == a}
                close &= 2 * abs(3 * m - n2) < 5
                close &= 3 * len(images ^ target) <= size + 12
                close &= abs(3 * len(target) - n2) <= 2
    checker.check(
        'The odd starts up to N map one to one onto a class modulo 3 in an interval',
        good,
    )
    checker.check(
        "The image differs from the class in [1, N'] in at most Q/3 + 4 members",
        close,
    )


def check_averaging(checker: Checker, quick: bool, tables: dict[int, Labels]) -> None:
    """Test the exact steps of Proposition 3.1 for the label at small heights."""
    first = True
    parity = True
    branch = True
    delay = True
    chain = True
    rows: dict[int, list[Fraction]] = {}
    laws: dict[tuple[int, int], tuple[Counter[int], int]] = {}
    for q in SMALL_OFFSETS:
        table = tables[q]
        size = abs(q)
        for t in range(2, 6 if quick else 9):
            for factor in (Fraction(1), Fraction(4, 3)):
                real = size * 2**t * factor
                n = real.numerator // real.denominator
                n1 = (real / 2).numerator // (real / 2).denominator
                n2 = (3 * real / 2).numerator // (3 * real / 2).denominator
                d = isqrt(t)
                a = (2 * q) % 3
                # Step 1: the label of x and of Tx
                alpha = table.law(range(1, n + 1))
                beta = table.law([step(q, x) for x in range(1, n + 1)])
                e1 = distance(alpha, n, beta, n)
                fixed = sum(table.fixed(x) for x in range(1, n + 1))
                first &= e1 <= Fraction(2 * fixed, n)
                # Step 2: the two parities
                lower = table.law(range(1, n1 + 1))
                images = [step(q, x) for x in range(1, n + 1, 2)]
                odd = table.law(images)
                parity &= n // 2 == n1 and beta == lower + odd
                keys = set(lower) | set(odd) | set(beta)
                e2 = sum(
                    (
                        abs(
                            Fraction(beta[k], n)
                            - Fraction(lower[k], 2 * n1)
                            - Fraction(odd[k], 2 * len(images))
                        )
                        for k in keys
                    ),
                    Fraction(0),
                )
                parity &= e2 <= Fraction(1, n)
                # Step 3: the odd branch against the class in [1, N']
                target = [y for y in range(1, n2 + 1) if y % 3 == a]
                classed = table.law(target)
                e3 = distance(odd, len(images), classed, len(target))
                moved = len(set(images) ^ set(target))
                branch &= e3 <= Fraction(2 * moved, len(target))
                # Step 4: the delay of d steps
                full = table.law(range(1, n2 + 1))
                late = Counter()
                late_classed = Counter()
                bad = 0
                bad_classed = 0
                for y in range(1, n2 + 1):
                    u = y
                    hit = False
                    for _ in range(d):
                        hit |= table.fixed(u)
                        u = step(q, u)
                    value = table.label(u)
                    delay &= hit or value == table.label(y)
                    late[value] += 1
                    bad += hit
                    if y % 3 == a:
                        late_classed[value] += 1
                        bad_classed += hit
                count = sum(
                    2**i * table.fixed_count(2 ** (i + 1) * n2) for i in range(d)
                )
                delay &= bad <= count
                e4 = distance(classed, len(target), late_classed, len(target))
                e4 += distance(full, n2, late, n2)
                delay &= e4 <= Fraction(2 * bad_classed, len(target)) + Fraction(
                    2 * bad, n2
                )
                # Step 5 is the residue estimate; its left side is observed
                e5 = distance(late_classed, len(target), late, n2)
                # the whole defect against the sum of the five steps
                keys = set(alpha) | set(lower) | set(full)
                defect = sum(
                    (
                        abs(
                            Fraction(alpha[k], n)
                            - Fraction(lower[k], 2 * n1)
                            - Fraction(full[k], 2 * n2)
                        )
                        for k in keys
                    ),
                    Fraction(0),
                )
                chain &= defect <= e1 + e2 + (e3 + e4 + e5) / 2
                if factor == 1:
                    rows.setdefault(t, []).append(defect)
                    rows.setdefault(-t, []).append(e5)
                    laws[q, t] = (alpha, n)
    checker.check('Step 1: the first step costs at most 2 #(E in [1, N]) / N', first)
    checker.check(
        'Step 2: the even starts give the law one unit lower, up to 1/N', parity
    )
    checker.check('Step 3: the odd branch costs at most twice the moved share', branch)
    checker.check(
        'Step 4: a delay changes the label only through a fixed site, and the '
        'count of such starts is as in the proof',
        delay,
    )
    checker.check('The defect is at most the sum of the five steps', chain)
    print('  observed at X = Q 2^t, largest value over the offsets tested, in first')
    print('  norm: the defect of one step, the residue term of Step 5, and the')
    print('  difference of the label laws at X and 2X:')
    print('    t   defect   residue   X against 2X')
    for t in sorted(k for k in rows if k > 0):
        moves = [
            distance(*laws[q, t], *laws[q, t + 1])
            for q in SMALL_OFFSETS
            if (q, t + 1) in laws
        ]
        last = f'{float(max(moves)):.4f}' if moves else '   -'
        print(
            f'    {t}   {float(max(rows[t])):.4f}   {float(max(rows[-t])):.4f}    {last}'
        )


def check_sets(checker: Checker, quick: bool, tables: dict[int, Labels]) -> None:
    """Test that invariant sets and first sites have the defects used in Section 6."""
    bound = 2**9 if quick else 2**11
    sets = True
    sites = True
    for q in (5, -5, 7, -7, -11, 13, -17, -23):
        table = tables[q]
        memo: dict[int, int] = {}
        targets = frozenset({1, 5, -7, 19, -1, 64})
        for x in range(1, bound + 1):
            sets &= cycle_of(q, x, memo) == cycle_of(q, table.label(x), memo)
            if x not in targets:
                sites &= first_site(q, x, targets) == first_site(q, step(q, x), targets)
            for y in (1, -1, 5):
                if x != y:
                    sites &= (first_site(q, x, frozenset({y})) == y) == (
                        first_site(q, step(q, x), frozenset({y})) == y
                    )
    checker.check('A start and its label enter the same cycle', sets)
    checker.check(
        'Off the targets the first site in a finite set is unchanged by one step',
        sites,
    )


def check_series(checker: Checker, quick: bool) -> None:
    """Evaluate the series D(h) and test its elementary lower bound."""
    getcontext().prec = 60
    theta = Decimal(3).ln() / Decimal(2).ln()
    gamma = 1 - float(theta) / 2
    a = pi**2 / (2 * gamma**3)
    terms = 8000 if quick else 70000
    top = 16 if quick else 20
    deltas = []
    for k in range(1, terms + 1):
        value = k * theta
        deltas.append(float(value - value.to_integral_value()))
    near = True
    lower = True
    rows = []
    for j in range(top + 1):
        h = 2.0**j
        cells = ceil(sqrt(a * h))
        # some k <= ceil(sqrt(a h)) has ||k theta|| <= (a h)^(-1/2)
        near &= cells <= terms
        near &= any(abs(deltas[k - 1]) <= 1 / sqrt(a * h) for k in range(1, cells + 1))
        first = next(
            k for k in range(1, terms + 1) if abs(deltas[k - 1]) <= 1 / sqrt(a * h)
        )
        blocks = (terms + 1) // first
        partial = sum(
            exp(-2 * a * h * deltas[k - 1] ** 2) / k**2
            for k in range(1, blocks * first)
        )
        # a block of `first` indices carries at most 2 sum_l exp(-2 l^2) < 2.28
        near &= blocks >= 2
        tail = 2.28 / (first**2 * max(blocks - 1, 1))
        low, high = sqrt(partial), sqrt(partial + tail)
        lower &= low >= 0.99 * exp(-1) / cells
        rows.append((j, first, low, high))
    checker.check(
        'Some k <= ceil(sqrt(a h)) has ||k theta|| <= (a h)^(-1/2), h = 2^0..2^top',
        near,
    )
    checker.check(
        'D(h) >= 1 / (e ceil(sqrt(a h))) on the same grid, from a partial sum',
        lower,
    )
    print('  observed: D(h) between a partial sum and the partial sum plus its tail,')
    print('  with k(h) the least k having ||k theta|| <= (a h)^(-1/2):')
    print('    log_2 h   k(h)    lower      upper      upper * h^(1/2)')
    for j, first, low, high in rows:
        print(
            f'    {j:>3}     {first:>6}   {low:.6f}   {high:.6f}   '
            f'{high * sqrt(2.0**j):>8.3f}'
        )
    scaled = [(low * sqrt(2.0**j), high * sqrt(2.0**j)) for j, _, low, high in rows]
    print(
        f'  observed: D(h) h^(1/2) lies between {min(v for v, _ in scaled):.3f} '
        f'and {max(v for _, v in scaled):.3f} on this grid'
    )


def main() -> int:
    """Run the finite tests."""
    args = evidence_parser('Check the finite facts behind L14719.').parse_args()
    checker = Checker()
    check_constants(checker)
    check_steps(checker, args.quick)
    tables = check_labels(checker, args.quick)
    check_few_odd_steps(checker, args.quick)
    check_odd_branch(checker, args.quick)
    check_averaging(checker, args.quick, tables)
    check_sets(checker, args.quick, tables)
    check_series(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
