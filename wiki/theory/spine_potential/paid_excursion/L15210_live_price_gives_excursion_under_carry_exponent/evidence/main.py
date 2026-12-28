"""Check the constants, the carry bounds and both constructions of L15210.

L15210 says: (a) on a system of halving steps and steps x -> (a x + b)/2,
a source price of exponent A at live times before the first repeat, with
a carry bound K Y^delta on distinct segments and (A + 1) delta < 1,
bounds every orbit by a power of its start; (b) at (A + 1) delta >= 1
there is a walk of prescribed 3x+1 steps with both hypotheses and an
unbounded orbit; (c) the integer maps satisfy the carry bound with
delta = b_1 phi(a)/(2 a^2), b_1 the part of b prime to a.

The program checks, with integers, fractions and integer intervals only:

- the numerical constants of the proof of (b);
- the return time of the hover to a short arc, against the bound of
  Lemma 1, over a finite range of arcs;
- finitely many phases of the walk of (b) from a small start, at five
  pairs (A, delta), with the shrink factors chosen by the program;
- the harmonic sum of Lemma 2 and the carry bound of (c) on orbits of
  thirteen maps, five of them with a common factor of a and b;
- (a) itself on finite forward-invariant sets of integer orbits, with
  the price constant measured on the set, and a control in which the
  exponent A in place of A + 1 fails.

The price for all integers is open, so no instance of (c)'s last
sentences is tested, and the infinite walk of (b) rests on the proof.
Run from the repository root; the full run takes about half a minute of
processor time and the quick run a few seconds.
"""

from __future__ import annotations

import itertools
from fractions import Fraction
from math import gcd

from tools import Checker, evidence_parser

P = 256
ONE = 1 << P


def exp_bounds(x: Fraction) -> tuple[Fraction, Fraction]:
    """Bound exp(x) for 0 <= x <= 5, rounded outward to 2^-80."""
    term = total = Fraction(1)
    for i in range(1, 60):
        term *= x / i
        total += term
    # the omitted terms are at most a geometric series of ratio x/60
    upper = total + term * x / 60 / (1 - x / 60)
    scale = 1 << 80
    return Fraction(int(total * scale), scale), Fraction(int(upper * scale) + 1, scale)


def ln_bounds(x: Fraction) -> tuple[Fraction, Fraction]:
    """Bound ln x for x >= 1 by a positive series and a geometric tail."""
    y = (x - 1) / (x + 1)
    partial = 2 * sum((y**k / k for k in range(1, 121, 2)), Fraction(0))
    return partial, partial + 2 * y**121 / (121 * (1 - y * y))


def phi(a: int) -> int:
    """Return Euler's function of a."""
    return sum(1 for r in range(1, a + 1) if gcd(r, a) == 1)


def g_constant(a: int) -> Fraction:
    """Return g_a = phi(a)/(2a) + max over r of N(r) - phi(a) r/(2a)."""
    f = Fraction(phi(a), 2 * a)
    odd = [r for r in range(1, 2 * a, 2) if gcd(r, a) == 1]
    return f + max(i + 1 - f * r for i, r in enumerate(odd))


def carry_constants(a: int, b: int) -> tuple[Fraction, Fraction, int, int]:
    """Return (lower bound of K, delta, b_1, J) of clause (c) for b > 0."""
    part, count = b, 0
    while gcd(a, part) > 1:
        g = gcd(a, part)
        q = next(d for d in range(2, g + 1) if g % d == 0)
        part //= q
        count += 1
    delta = Fraction(part * phi(a), 2 * a * a)
    k_exp = exp_bounds(Fraction(part, a) * (g_constant(a) + Fraction(1, 3)))[0]
    return (1 + Fraction(b, a)) ** count * k_exp, delta, part, count


def check_constants(checker: Checker) -> None:
    """Check the numbers used in the proof of (b)."""
    checker.check('(32/31)^20 <= 2', Fraction(32, 31) ** 20 <= 2)
    checker.check('log_3 2 > 1/2', 2**2 > 3)
    checker.check('ln 3 < 10/9', ln_bounds(Fraction(3))[1] < Fraction(10, 9))
    checker.check(
        '10/9 + 1/64 < 8/7', Fraction(10, 9) + Fraction(1, 64) < Fraction(8, 7)
    )
    checker.check('(8/7)^143 < 8^10', Fraction(8, 7) ** 143 < 8**10)
    checker.check('721 * 8 <= 2^13', 721 * 8 <= 2**13)
    # Q^(1 - 143/200) >= 2^13 at Q = 2^120
    checker.check('120 * 57/200 >= 13', Fraction(120 * 57, 200) >= 13)
    growth = exp_bounds(Fraction(2, 3))[1] * 2 * (1 + Fraction(2, 3 * 2**120))
    checker.check('2 (1 + 2/(3 Q)) exp(2/3) < 4', growth < 4)
    checker.check('exp(2/Q) < 2 at Q = 2^120', exp_bounds(Fraction(2, 2**120))[1] < 2)
    checker.check('K(3,1) = exp(4/9)', g_constant(3) == 1)
    checker.check(
        'K(5,1) = exp(23/75)', (g_constant(5) + Fraction(1, 3)) / 5 == Fraction(23, 75)
    )


def check_rotation(checker: Checker, sizes: list[int], steps: int) -> None:
    """Compare the longest wait of the hover for an arc with Lemma 1."""
    ln2, ln3 = ln_bounds(Fraction(2)), ln_bounds(Fraction(3))
    lo, hi = ln2[0] / ln3[1], ln2[1] / ln3[0]
    approx_ok = wait_ok = True
    for size in sizes:
        eps = Fraction(1, size)
        # M = ceil(1/eta) with eta = -log_3(1 - eps): least M with
        # (1 - eps)^M <= 1/3
        m = 1
        while (1 - eps) ** m > Fraction(1, 3):
            m += 1
        best = None
        for q in range(1, m + 1):
            p = round(q * lo)
            beta = max(q * lo - p, p - q * hi)
            if best is None or beta < best[0]:
                best = (beta, q, p)
        beta, q, p = best
        if not (0 < beta <= Fraction(1, m + 1) and 1 <= p <= q):
            approx_ok = False
        # beta > 1/(720 q^(133/10)), as a tenth power
        if not (720 * beta) ** 10 * q**133 > 1:
            approx_ok = False
        # the hover on [1, 3): waits for the arc (2(1 - eps), 2)
        lam_lo = lam_hi = ONE
        last, longest = 0, 0
        edge = 2 * (1 - eps)
        for t in range(steps):
            inside = lam_lo > edge * ONE and lam_hi < 2 * ONE
            outside = lam_hi <= edge * ONE or lam_lo >= 2 * ONE
            if inside == outside:
                raise ArithmeticError('interval does not decide the arc')
            if inside:
                longest, last = max(longest, t - last), t
            if lam_hi < 2 * ONE:
                lam_lo, lam_hi = lam_lo * 3 // 2, -(-lam_hi * 3 // 2)
            else:
                lam_lo, lam_hi = lam_lo // 2, -(-lam_hi // 2)
        longest = max(longest, steps - last)
        if not longest <= m * (1 / beta + 1):
            wait_ok = False
    checker.check('Lemma 1: a multiple of log_3 2 near an integer', approx_ok)
    checker.check('Lemma 1: the hover meets each arc in time', wait_ok)


class Walk:
    """Finitely many phases of the walk of clause (b), in intervals."""

    def __init__(self: Walk, price: Fraction, start: int, phases: int) -> None:
        """Build the phases with peak exponent price from x_0 = start."""
        self.price = price
        self.lam = [(ONE, ONE)]
        self.x = [(start * ONE, start * ONE)]
        self.cuts = [0]
        self.peaks: list[int] = []
        for k in range(phases):
            d = self.cuts[-1]
            level = self.lam[d]
            q_lo, q_hi = self.ratio(d)
            for _ in range(self.odd_run(q_lo, q_hi)):
                self.step(1)
            self.peaks.append(len(self.x) - 1)
            while not self.below(level):
                self.step(0)
            eps = Fraction(1, 8) * Fraction(3, 4) ** k
            while True:
                full = self.ratio(len(self.x) - 1)[0] >= 2 * q_hi
                low = self.below(level)
                near = self.lam[-1][0] > 2 * (1 - eps) * level[1]
                if full and low and near:
                    break
                self.step(1 if low else 0)
            self.step(0)
            self.cuts.append(len(self.x) - 1)

    def odd_run(self: Walk, q_lo: int, q_hi: int) -> int:
        """Return the largest R with (3/2)^R <= Q^price."""
        num, den = self.price.numerator, self.price.denominator
        lower, upper = Fraction(q_lo, ONE) ** num, Fraction(q_hi, ONE) ** num
        r = 0
        while Fraction(3, 2) ** ((r + 1) * den) <= lower:
            r += 1
        if Fraction(3, 2) ** ((r + 1) * den) <= upper:
            raise ArithmeticError('interval does not decide the run')
        return r

    def below(self: Walk, level: tuple[int, int]) -> bool:
        """Decide lambda < 2 * level."""
        lam = self.lam[-1]
        if lam[1] < 2 * level[0]:
            return True
        if lam[0] >= 2 * level[1]:
            return False
        if lam == level:
            return True
        raise ArithmeticError('interval does not decide the level')

    def step(self: Walk, letter: int) -> None:
        """Append one prescribed step."""
        (lam_lo, lam_hi), (x_lo, x_hi) = self.lam[-1], self.x[-1]
        if letter:
            self.lam.append((lam_lo * 3 // 2, -(-lam_hi * 3 // 2)))
            self.x.append(((3 * x_lo + ONE) // 2, -(-(3 * x_hi + ONE) // 2)))
        else:
            self.lam.append((lam_lo // 2, -(-lam_hi // 2)))
            self.x.append((x_lo // 2, -(-x_hi // 2)))

    def ratio(self: Walk, t: int) -> tuple[int, int]:
        """Enclose Q_t = x_t/lambda_t."""
        (lam_lo, lam_hi), (x_lo, x_hi) = self.lam[t], self.x[t]
        return x_lo * ONE // lam_hi, -(-x_hi * ONE // lam_lo)


def check_walk(checker: Checker, price: Fraction, delta: Fraction, phases: int) -> None:
    """Check the phase facts of (b) and every segment and live window."""
    walk = Walk(price, 64, phases)
    cuts, lam, x = walk.cuts, walk.lam, walk.x
    size = len(x)
    ratios = [walk.ratio(t) for t in range(size)]
    num, den = price.numerator, price.denominator
    name = f'walk A={price}, delta={delta}'

    grow = [
        2 * ratios[c][1] <= ratios[d][0] and ratios[d][1] <= 4 * ratios[c][0]
        for c, d in itertools.pairwise(cuts)
    ]
    checker.check(f'{name}: 2 Q_k <= Q_(k+1) <= 4 Q_k', all(grow))
    levels = [lam[c] for c in cuts]
    fall = all(low[1] < high[0] for high, low in itertools.pairwise(levels))
    checker.check(f'{name}: 1/2 <= l_(k+1) < l_k', fall and 2 * levels[-1][0] >= ONE)

    live_ok = peak_ok = value_ok = True
    for k in range(phases):
        first, end = cuts[k], cuts[k + 1]
        top = max(pair[1] for pair in lam[first:end])
        for j in range(first, end):
            # lambda stays at or above l_k, so z_j dips by time d_(k+1)
            if j > first and not lam[j][0] >= levels[k][1]:
                live_ok = False
            # live price of z_j <= top/lambda_j <= 3 * 2^A * x_j^A
            left = Fraction(top, lam[j][0]) ** den
            if not left <= 3**den * 2**num * Fraction(x[j][0], ONE) ** num:
                live_ok = False
            if not (x[j][0] >= ONE and 2 * x[j][0] >= ratios[first][1]):
                value_ok = False
        peak = walk.peaks[k]
        if not (3 * Fraction(x[peak][0], ratios[first][1])) ** den >= (
            Fraction(ratios[first][1], ONE) ** num
        ):
            peak_ok = False
    checker.check(f'{name}: live windows close and price 3*2^A', live_ok)
    checker.check(f'{name}: x >= max(1, Q_k/2) in phase k', value_ok)
    checker.check(f'{name}: peak at least Q_k^(A+1)/3', peak_ok)

    # carry of a segment from phase j to phase k: at most Q_(k+1)/Q_j;
    # if j <= k - 2 the segment contains the peak of phase k - 1
    dn, dd = delta.numerator, delta.denominator
    mono = all(p[0] <= q[1] for p, q in itertools.pairwise(ratios))
    seg_ok = mono
    for k in range(phases):
        for j in range(k + 1):
            carry = Fraction(ratios[cuts[k + 1]][1], ratios[cuts[j]][0])
            high = Fraction(x[walk.peaks[k - 1]][0], ONE) if j <= k - 2 else 1
            if not carry**dd <= 16**dd * Fraction(high) ** dn:
                seg_ok = False
    checker.check(f'{name}: carry <= 16 Y^delta on every segment', seg_ok)
    if price == 0:
        flat = (
            max(pair[1] for pair in lam) < 3 * ONE
            and 2 * min(pair[0] for pair in lam) >= ONE
        )
        checker.check(f'{name}: 1/2 <= lambda < 3 at all times', flat)
    print(f'{name}: {size - 1} steps, last Q about {ratios[-1][0] // ONE}')


def orbit(a: int, b: int, n: int, cap: int, length: int) -> tuple[list[int], bool]:
    """Return the distinct prefix from n and whether it closes in a repeat."""
    xs, seen, x = [n], {n}, n
    while len(xs) < length:
        x = (a * x + b) // 2 if x & 1 else x // 2
        if x in seen:
            return xs, True
        if x > cap:
            return xs, False
        xs.append(x)
        seen.add(x)
    return xs, False


def check_harmonic(checker: Checker, limit: int) -> None:
    """Check Lemma 2's reciprocal sum at every odd integer prime to a."""
    good = True
    for a in (3, 5, 7, 9, 15, 21):
        f, g = Fraction(phi(a), 2 * a), g_constant(a)
        # reciprocals rounded up, logarithm from below at each doubling
        total, power = 0, 1
        log2_lo = ln_bounds(Fraction(2))[0]
        log_lo = Fraction(0)
        for m in range(1, limit + 1, 2):
            if m >= 2 * power:
                power *= 2
                log_lo += log2_lo
            if gcd(m, a) == 1:
                total += -(-ONE // m)
                # ln m >= log(power) + 1 - power/m
                low = log_lo + 1 - Fraction(power, m)
                if not Fraction(total, ONE) <= g + f * low:
                    good = False
    checker.check('Lemma 2: reciprocal sum <= g_a + phi(a)/(2a) ln X', good)


def check_carry(checker: Checker, starts: int) -> None:
    """Check clause (c)'s carry bound on every distinct prefix."""
    maps = [
        (3, 1), (3, 5), (3, 7), (5, 1), (5, 11), (7, 1), (9, 1), (15, 7),
        (3, 3), (3, 9), (3, 45), (9, 3), (15, 45),
    ]  # fmt: skip
    ok = share_ok = True
    for a, b in maps:
        k_lo, delta, part, count = carry_constants(a, b)
        scale = b // part
        num, den = delta.numerator, delta.denominator
        # K^den from below, scaled to match carry^den at 64 bits
        k_pow = int(k_lo**den * 2 ** (64 * den))
        for n in range(1, starts + 1):
            xs, _ = orbit(a, b, n, 10**40, 600)
            carry, high, odd = 1 << 64, 1, 0
            for x in xs:
                high = max(high, x)
                if odd >= count and x % scale:
                    share_ok = False
                if odd > count and gcd(x // scale, a) > 1:
                    share_ok = False
                # the carry over the steps before x, x included in high
                if not carry**den <= k_pow * high**num:
                    ok = False
                if x & 1:
                    carry = -(-carry * (a * x + b) // (a * x))
                    odd += 1
    checker.check('(c): b/b_1 divides after J odd steps, then prime to a', share_ok)
    checker.check('(c): carry <= K Y^delta on distinct prefixes', ok)


def check_transfer(
    checker: Checker,
    a: int,
    b: int,
    prices: list[Fraction],
    controls: list[Fraction],
    starts: int,
) -> None:
    """Check (a) on the closed set of orbits that reach a cycle."""
    if b > 0:
        k_lo, delta, _, _ = carry_constants(a, b)
    else:
        k_lo, delta = Fraction(1), Fraction(0)
    prefixes: dict[int, list[int]] = {}
    for n in range(1, starts + 1):
        xs, closed = orbit(a, b, n, 10**30, 3000)
        if closed:
            for x in xs:
                if x not in prefixes:
                    prefixes[x] = orbit(a, b, x, 10**30, 3000)[0]
    name = f'{a}x{b:+d}'
    # the largest live coefficient before the first repeat, per state
    live: dict[int, Fraction] = {}
    for z, xs in prefixes.items():
        up, down, best = 1, 1, (1, 1)
        for x in xs[:-1]:
            up, down = (up * a, down * 2) if x & 1 else (up, down * 2)
            if up < down:
                break
            if up * best[1] > best[0] * down:
                best = (up, down)
        live[z] = Fraction(*best)
    # the split at the last minimum: the rest of the prefix is live
    split_ok = True
    for n in range(1, starts + 1):
        if n not in prefixes:
            continue
        xs = prefixes[n]
        up, down, low_at, low = 1, 1, 0, (1, 1)
        for v, x in enumerate(xs):
            if up * low[1] <= low[0] * down:
                low_at, low = v, (up, down)
            # lambda_v = lambda_s * lambda_(v-s)(x_s) <= live maximum of x_s
            top = live[xs[low_at]]
            if low[0] > low[1] or up * low[1] * top.denominator > (
                top.numerator * down * low[0]
            ):
                split_ok = False
            up, down = (up * a, down * 2) if x & 1 else (up, down * 2)
    checker.check(f'(a) {name}: split at the last minimum', split_ok)
    for price in prices:
        num, den = price.numerator, price.denominator
        up, down = 1, 1
        for z, v in live.items():
            above, below = v.numerator**den, v.denominator**den * (z + 1) ** num
            if above * down > up * below:
                up, down = above, below
        c_pow = Fraction(up, down)
        e = 1 - (price + 1) * delta
        # Y^e <= C K^(A+1) n (n+1)^A, raised to the power w
        w = den * delta.denominator * e.denominator
        ye, ka, wa, wd = (int(v) for v in (e * w, (price + 1) * w, price * w, w // den))
        const = c_pow**wd * k_lo**ka
        above, below = const.numerator, const.denominator
        good = control = True
        for n, xs in prefixes.items():
            left, right = max(xs) ** ye * below, above * (n + 1) ** wa
            if not left <= right * n**w:
                good = False
            # control: one power of the start fewer
            if not left <= right:
                control = False
        checker.check(f'(a) {name}, A={price}: Y^e <= C K^(A+1) n (n+1)^A', good)
        if price in controls:
            checker.check(
                f'(a) {name}, A={price}: control, exponent A fails', not control
            )


def main() -> int:
    """Run the checks and return the exit code."""
    args = evidence_parser('Check the claim L15210.').parse_args()
    checker = Checker()
    half, third = Fraction(1, 2), Fraction(1, 3)

    check_constants(checker)
    check_rotation(
        checker,
        [8, 16, 32] if args.quick else [8, 16, 32, 64, 128, 256],
        5000 if args.quick else 60000,
    )
    phases = 5 if args.quick else 7
    for price, delta in (
        (Fraction(1), half),
        (Fraction(2), third),
        (half, Fraction(2, 3)),
        (Fraction(8), Fraction(1, 9)),
        (Fraction(0), Fraction(1)),
    ):
        check_walk(checker, price, delta, phases)
    check_harmonic(checker, 2000 if args.quick else 20000)
    check_carry(checker, 60 if args.quick else 500)
    starts = 60 if args.quick else 600
    one, low = Fraction(1), Fraction(3, 5)
    for a, b, prices, controls in (
        (3, 1, [low, one, Fraction(4)], [low, one]),
        (5, 1, [one, Fraction(8)], [one]),
        (3, 5, [half], []),
        (3, 3, [one], []),
        (3, -1, [half, one], [half, one]),
    ):
        check_transfer(checker, a, b, prices, controls, starts)

    # the minus-one map: at 5 every time is live, and laps grow by 9/8,
    # so only the price before the first repeat can hold there
    xs, closed = orbit(3, -1, 5, 100, 100)
    checker.check('3x-1: cycle 5, 7, 10', closed and xs == [5, 7, 10])
    checker.check(
        '3x-1: lambda = 3/2, 9/4, 9/8 on a lap',
        [Fraction(3, 2), Fraction(9, 4), Fraction(9, 8)]
        == [Fraction(3 ** sum(y & 1 for y in xs[:u]), 2**u) for u in (1, 2, 3)],
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
