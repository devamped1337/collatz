"""Check the repetition inequalities for parity words of signed rationals.

Run this file from the repository root with uv run --no-sync python; the
evidence page prints the full command. Allow up to about three minutes on a
loaded machine. With --quick the run takes a few seconds.

A rational x = r/q with q >= 1 odd is followed through its numerators
n_t = q T^t(x), which satisfy n_{t+1} = n_t/2 for even n_t and
(3 n_t + q)/2 for odd n_t. For 3x - 1 the odd step is (3 n_t - q)/2 and
for 5x + 1 it is (5 n_t + q)/2. Every check uses Python integers and
fractions. With a = 3 or 5 the multiplier, the program checks:

- the constants: 1.7095 < 1/(log2 3 - 1) < 1.7096 and
  0.7564 < 1/(log2 5 - 1) < 0.7565, by comparing integer powers;
- the growth bound 2^t ((a-2)|n_t| + q) <= a^t ((a-2)|r| + q) at every
  date of seeded random signed orbits of the three maps;
- clause (a): for every start s < S and shift 1 <= v < S, with L the
  agreement length of w_{s+i} = w_{s+v+i}, cut off at the end of the
  computed prefix, that 2^L divides n_{s+v} - n_s, and that either
  n_{s+v} = n_s and the word has period v from s on, or
  (a-2) 2^(L+s+v) < 2 a^(s+v) ((a-2)|r| + q), which at a = 3 is the
  inequality of the claim;
- clause (b) in the finite form the proof uses: at each length m the
  first repeated factor of length m starts its second copy at s' <= p(m),
  and either n_s = n_s' or the same inequality holds with L = m and
  s + v = s';
- growth and both clauses for small rationals that follow long prefixes
  of mechanical words, found by reducing the lattice of followers, at
  seven irrational slopes and three intercepts, for floor and ceiling
  words. The check also counts the followers that fall under the
  alternative n_s = n_s' and requires some, which shows that the
  alternative is used;
- that every computed mechanical prefix has at most m + 1 factors of
  each length m, with exact floors of irrational numbers;
- controls: the stammer of 1^inf at x = -1 breaks the inequality, as the
  alternative allows; the cycle of 3x - 1 through 5 is under the
  alternative; n_1 - n_0 = 2^21 exactly at x = 2^22 - 1, so the
  divisibility exponent cannot be raised; at x = 1/(2^22 - 1) the
  inequality fails with |r| + 1 in place of |r| + q; growth is an
  equality on the all-odd stretch of 2^30 - 1, so the base 3/2 cannot be
  lowered.

Not checked: the infinite statements. Clause (c) and the irrationality of
the mechanical seeds are limits that no finite run reaches; the proof
derives them from (b). Aperiodicity of the words is not tested, nor
whether the leading 1 of the inequality is needed.
"""

from __future__ import annotations

import random
from fractions import Fraction
from math import isqrt

from tools import Checker, evidence_parser

# quadratic slopes (sign, D, e, g) meaning (sign sqrt(D) - e)/g, all in (0, 1)
QUADRATIC: tuple[tuple[int, int, int, int], ...] = (
    (1, 5, 1, 2),
    (1, 2, 1, 1),
    (1, 3, 1, 1),
    (1, 17, 1, 4),
    (-1, 2, -2, 1),
    (1, 82, 0, 10),
)
# (name, multiplier a, shift d) of the maps (a x + d)/2 on odd x
MAPS: tuple[tuple[str, int, int], ...] = (
    ('3x+1', 3, 1),
    ('3x-1', 3, -1),
    ('5x+1', 5, 1),
)
INTERCEPTS: tuple[Fraction, ...] = (Fraction(0), Fraction(1, 3), Fraction(5, 7))


def step(n: int, q: int, d: int = 1, a: int = 3) -> int:
    """Apply the numerator map of a x + d at denominator q."""
    return n // 2 if n % 2 == 0 else (a * n + d * q) // 2


def orbit(r: int, q: int, steps: int, d: int = 1, a: int = 3) -> list[int]:
    """Return the numerators n_0, ..., n_steps."""
    ns = [r]
    for _ in range(steps):
        ns.append(step(ns[-1], q, d, a))
    return ns


def bound_holds(length: int, span: int, r: int, q: int, a: int = 3) -> bool:
    """Decide length < 1 + (log2 a - 1) span + log2(|r| + q/(a - 2)) exactly."""
    c = a - 2
    return c * 2 ** (length + span) < 2 * a**span * (c * abs(r) + q)


def floor_quadratic(t: int, slope: tuple[int, int, int, int], rho: Fraction) -> int:
    """Return floor(t alpha + rho) exactly for a quadratic slope alpha."""
    sign, disc, e, g = slope
    if t == 0:
        return rho.numerator // rho.denominator
    a, b = rho.numerator, rho.denominator
    # t alpha + rho = (sign X + Y)/Z with X = sqrt(b^2 t^2 D) irrational
    root = isqrt(b * b * t * t * disc)
    y, z = -b * t * e + g * a, g * b
    head = root if sign > 0 else -root - 1
    return (head + y) // z


def floor_log32(t: int, rho: Fraction) -> int:
    """Return floor(t log_3 2 + rho) exactly."""
    a, b = rho.numerator, rho.denominator
    k = (t * 63093) // 100000 + a // b - 2
    # largest k with 3^(b k - a) <= 2^(b t)
    while Fraction(3) ** (b * (k + 1) - a) <= Fraction(2) ** (b * t):
        k += 1
    return k


def mechanical(kind: str, slope: object, rho: Fraction, length: int) -> list[int]:
    """Return a lower ('floor') or upper ('ceil') mechanical prefix."""

    def fl(t: int) -> int:
        if slope == 'log32':
            return floor_log32(t, rho)
        return floor_quadratic(t, slope, rho)  # type: ignore[arg-type]

    def value(t: int) -> int:
        if kind == 'floor':
            return fl(t)
        # t alpha + rho is irrational for t >= 1, so its ceiling is floor + 1
        if t == 0:
            return -((-rho.numerator) // rho.denominator)
        return fl(t) + 1

    vals = [value(t) for t in range(length + 1)]
    return [vals[t + 1] - vals[t] for t in range(length)]


def residue(word: list[int]) -> int:
    """Return the residue modulo 2^N of the 2-adic points with this prefix."""
    m = 2 ** len(word)
    ones, carry = 0, 0
    for j, bit in enumerate(word):
        if bit:
            carry = 3 * carry + 2**j
            ones += 1
    # 2^N x_N = 3^ones x + carry, so the prefix holds iff 2^N | 3^ones x + carry
    return (-carry * pow(3, -ones, m)) % m


def followers(word: list[int], spread: int) -> set[tuple[int, int]]:
    """Return small (r, q), q odd positive, with r/q following the word."""
    c, m = residue(word), 2 ** len(word)
    a, b = [c, 1], [m, 0]

    def norm(u: list[int]) -> int:
        return u[0] * u[0] + u[1] * u[1]

    # Gauss reduction of the lattice r = q c (mod 2^N)
    while True:
        if norm(a) > norm(b):
            a, b = b, a
        mu = round(Fraction(a[0] * b[0] + a[1] * b[1], norm(a)))
        if mu == 0:
            break
        b = [b[0] - mu * a[0], b[1] - mu * a[1]]
    out = set()
    for i in range(-spread, spread + 1):
        for j in range(-spread, spread + 1):
            r, q = i * a[0] + j * b[0], i * a[1] + j * b[1]
            if q < 0:
                r, q = -r, -q
            if q % 2 == 1:
                out.add((r, q))
    return out


def first_repeat(word: list[int], m: int) -> tuple[int, int] | None:
    """Return (s, s') for the first repeated length-m factor, if any."""
    seen: dict[tuple[int, ...], int] = {}
    for t in range(len(word) - m + 1):
        u = tuple(word[t : t + m])
        if u in seen:
            return seen[u], t
        seen[u] = t
    return None


def check_constants(chk: Checker) -> None:
    """Bracket 1/(log2 3 - 1) and 1/(log2 5 - 1) by integer powers."""
    # 1/1.7096 < log2 3 - 1 < 1/1.7095
    chk.check('1/(log2 3 - 1) > 1.7095', 3**17095 < 2 ** (17095 + 10000))
    chk.check('1/(log2 3 - 1) < 1.7096', 3**17096 > 2 ** (17096 + 10000))
    chk.check('1/(log2 5 - 1) > 0.7564', 5**7564 < 2 ** (7564 + 10000))
    chk.check('1/(log2 5 - 1) < 0.7565', 5**7565 > 2 ** (7565 + 10000))


def check_orbit(
    r: int, q: int, ns: list[int], span: int, a: int = 3
) -> tuple[bool, bool, bool, int]:
    """Check growth, clause (a) and clause (b) on one computed orbit."""
    word = [n % 2 for n in ns]
    top = len(ns) - 1
    c = a - 2
    growth = all(
        2**t * (c * abs(ns[t]) + q) <= a**t * (c * abs(r) + q) for t in range(top + 1)
    )
    ok_a, ok_b, alternatives = True, True, 0
    for s in range(span):
        for v in range(1, span):
            length = 0
            while s + v + length < top and word[s + length] == word[s + v + length]:
                length += 1
            if ns[s + v] == ns[s]:
                # the alternative: the word has period v from s on
                alternatives += 1
                if any(word[t + v] != word[t] for t in range(s, top - v)):
                    ok_a = False
                continue
            if (ns[s + v] - ns[s]) % 2**length:
                ok_a = False
            if not bound_holds(length, s + v, r, q, a):
                ok_a = False
    for m in range(1, top // 2):
        hit = first_repeat(word[:top], m)
        if hit is None:
            continue
        s, s2 = hit
        # positions 0..s'-1 carry s' distinct factors, so s' <= p(m)
        if len({tuple(word[t : t + m]) for t in range(s2)}) != s2:
            ok_b = False
        if ns[s] == ns[s2]:
            alternatives += 1
        elif not bound_holds(m, s2, r, q, a):
            ok_b = False
    return growth, ok_a, ok_b, alternatives


def check_random(chk: Checker, quick: bool, tag: str, a: int, d: int) -> None:
    """Run growth and clauses (a), (b) on seeded random signed rationals."""
    rng = random.Random(20261224 + 10 * (a - 3) + d)
    trials = 40 if quick else 400
    denominators = (1, 3, 5, 7, 9, 11, 15, 25, 27, 81, 243, 1001)
    growth = ok_a = ok_b = True
    for _ in range(trials):
        q = rng.choice(denominators)
        r = rng.choice((-1, 1)) * rng.randint(0, 2 ** rng.randint(1, 80))
        ns = orbit(r, q, 160, d, a)
        g, pa, pb, _ = check_orbit(r, q, ns, 20, a)
        growth, ok_a, ok_b = growth and g, ok_a and pa, ok_b and pb
    chk.check(f'{tag}: growth bound on {trials} random orbits', growth)
    chk.check(f'{tag}: clause (a) on {trials} random orbits', ok_a)
    chk.check(f'{tag}: clause (b) finite form on {trials} random orbits', ok_b)


def check_mechanical(chk: Checker, quick: bool) -> None:
    """Check complexity m + 1 and both clauses on followers of mechanical prefixes."""
    slopes: list[object] = ['log32', *QUADRATIC]
    lengths = (24, 48) if quick else (24, 48, 72, 96, 128, 160)
    spread = 3 if quick else 5
    complexity = follows = growth = ok_a = ok_b = True
    cases = alternatives = 0
    for slope in slopes:
        for rho in INTERCEPTS:
            for kind in ('floor', 'ceil'):
                for n in lengths:
                    word = mechanical(kind, slope, rho, n)
                    for m in range(1, n // 2):
                        factors = {tuple(word[t : t + m]) for t in range(n - m + 1)}
                        if len(factors) > m + 1:
                            complexity = False
                    for r, q in followers(word, spread):
                        ns = orbit(r, q, n)
                        if [x % 2 for x in ns[:n]] != word:
                            follows = False
                            continue
                        cases += 1
                        ns = orbit(r, q, n + 40)
                        g, pa, pb, alt = check_orbit(r, q, ns, 12)
                        growth, ok_a, ok_b = growth and g, ok_a and pa, ok_b and pb
                        alternatives += alt
    chk.check('mechanical prefixes have at most m + 1 factors of length m', complexity)
    chk.check('every lattice follower follows its prefix', follows)
    chk.check(f'growth bound on {cases} followers of mechanical prefixes', growth)
    chk.check(f'clause (a) on {cases} followers of mechanical prefixes', ok_a)
    chk.check(
        f'clause (b) finite form on {cases} followers of mechanical prefixes', ok_b
    )
    chk.check(
        f'the alternative n_s = n_(s+v) occurs ({alternatives} times)',
        alternatives > 0,
    )


def check_controls(chk: Checker) -> None:
    """Test witnesses for the alternative, the base, the exponent and the height."""
    # x = -1 has word 1^inf: L = 3 at s = 0, v = 1 breaks the inequality
    ns = orbit(-1, 1, 10)
    chk.check('x = -1 is fixed with word 1^inf', set(ns) == {-1})
    chk.check('x = -1 breaks the inequality at L = 3', not bound_holds(3, 1, -1, 1))
    # 3x - 1 cycle through 5 falls under the alternative
    cyc = orbit(5, 1, 3, -1)
    chk.check('3x - 1 returns to 5 after three steps', cyc[3] == 5)
    # x = 2^22 - 1: the first difference is exactly 2^21 with L = 21
    ns = orbit(2**22 - 1, 1, 30)
    word = [n % 2 for n in ns]
    length = 0
    while word[length] == word[1 + length]:
        length += 1
    chk.check('x = 2^22 - 1 has L = 21 at s = 0, v = 1', length == 21)
    chk.check('n_1 - n_0 = 2^21 there', ns[1] - ns[0] == 2**21)
    # x = 1/(2^22 - 1): the first difference is again 2^21 with L = 21, and the
    # inequality needs the denominator in |r| + q
    q = 2**22 - 1
    ns = orbit(1, q, 30)
    word = [n % 2 for n in ns]
    chk.check(
        'x = 1/(2^22 - 1) has L = 21 at s = 0, v = 1',
        word[:21] == word[1:22] and word[21] != word[22],
    )
    chk.check('the inequality holds there with |r| + q', bound_holds(21, 1, 1, q))
    chk.check(
        'it fails there with |r| + 1 in place of |r| + q',
        not bound_holds(21, 1, 1, 1),
    )
    # growth equality on the all-odd stretch of 2^k - 1
    k = 30
    ns = orbit(2**k - 1, 1, k)
    chk.check(
        'growth is an equality on the odd stretch of 2^30 - 1',
        all(2**t * (ns[t] + 1) == 3**t * 2**k for t in range(k)),
    )


def main() -> int:
    """Run every check."""
    args = evidence_parser(__doc__ or 'Check the repetition inequalities.').parse_args()
    chk = Checker()
    check_constants(chk)
    for tag, a, d in MAPS:
        check_random(chk, args.quick, tag, a, d)
    check_mechanical(chk, args.quick)
    check_controls(chk)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
