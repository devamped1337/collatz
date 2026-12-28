"""Check the fixed-point anchor barrier on its stated instances.

The command, its running time and the ranges tested are given on the
evidence page beside this file.

All arithmetic is exact (Python integers and fractions). For each
listed map the program decides the hypotheses (F1) to (F4) at integer
anchors, walks every inverse word legal at the shadows of the anchor
within declared bounds and tests clause (i), follows the forward orbits
of all small integers and tests clause (ii) at every start below a
bound, replays the catalogue clause (iii) at sample starts, and replays
the four examples of clause (viii) and the sharpness example. Controls
outside the hypotheses must fail. The option --quick shrinks the ranges.
"""

from __future__ import annotations

from collections.abc import Iterator
from fractions import Fraction
from math import ceil, gcd

from tools import Checker, evidence_parser

# a branch (name, r, s, b, c) acts on the class r mod p^b as
# x -> (q^s x + c) / p^b; its inverse letter is y -> (p^b y - c) / q^s
Branch = tuple[str, int, int, int, int]
INFINITY = 10**6


class System:
    """A native system over coprime bases p and q with a marked branch."""

    def __init__(
        self, name: str, p: int, q: int, branches: list[Branch], star: str
    ) -> None:
        """Store the branches and check the native congruences."""
        self.name, self.p, self.q, self.branches = name, p, q, branches
        self.star = next(t for t in branches if t[0] == star)
        if gcd(p, q) != 1 or any((q**s * r + c) % p**b for _, r, s, b, c in branches):
            raise ValueError(name)

    def branch(self, x: int) -> Branch:
        """Return the branch whose class holds the integer x."""
        found = [t for t in self.branches if (x - t[1]) % self.p ** t[3] == 0]
        if len(found) != 1:
            raise ValueError((self.name, x))
        return found[0]

    def step(self, x: int) -> tuple[Branch, int]:
        """Apply the map once to an integer."""
        t = self.branch(x)
        return t, (self.q ** t[2] * x + t[4]) // self.p ** t[3]

    def undo(self, t: Branch, y: Fraction) -> Fraction:
        """Apply an inverse letter."""
        return (self.p ** t[3] * y - t[4]) / Fraction(self.q ** t[2])

    def redo(self, t: Branch, x: Fraction) -> Fraction:
        """Apply a branch as an affine map."""
        return (self.q ** t[2] * x + t[4]) / Fraction(self.p ** t[3])

    def rho(self) -> Fraction:
        """Return the fixed point of the marked branch."""
        _, _, s, b, c = self.star
        return Fraction(-c, self.q**s - self.p**b)

    def slope(self) -> Fraction:
        """Return the slope of the marked branch."""
        return Fraction(self.q ** self.star[2], self.p ** self.star[3])

    def mirror(self) -> System:
        """Return the conjugate x -> -T(-x)."""
        flipped = [(n, -r, s, b, -c) for n, r, s, b, c in self.branches]
        return System(self.name + ' mirrored', self.p, self.q, flipped, self.star[0])


def shortcut(m: int, d: int) -> System:
    """Return x/2 on even x and (mx+d)/2 on odd x."""
    return System(f'T_({m},{d})', 2, m, [('E', 0, 0, 1, 0), ('O', 1, 1, 1, d)], 'O')


def base_family(p: int) -> System:
    """Return ((p+1)x+1)/p on x = -1 mod p and floor(x/p) elsewhere."""
    rest = [(str(r), r, 0, 1, -r) for r in range(p - 1)]
    return System(f'T_[{p}]', p, p + 1, [*rest, ('*', p - 1, 1, 1, 1)], '*')


SECTION = System(
    'S', 2, 3, [('o', 1, 1, 1, 1), ('u', 0, 1, 2, 0), ('p', 2, 0, 2, -2)], 'o'
)
X1 = System(
    'X1', 2, 3, [('e', 0, 0, 2, -80), ('*', 1, 1, 1, 1), ('p', 2, 0, 2, -2)], '*'
)
X2 = System('X2', 2, 3, [('e', 0, 0, 2, 0), ('*', 1, 1, 1, 1), ('w', 2, 2, 2, 14)], '*')
X3 = System(
    'X3', 2, 3, [('e', 0, 1, 1, 4), ('*', 1, 2, 2, 11), ('p', 3, 0, 2, -3)], '*'
)
X4 = shortcut(3, 3)


def order(x: int, q: int) -> int:
    """Return ord_q of an integer, INFINITY at zero."""
    if x == 0:
        return INFINITY
    k = 0
    while x % q == 0:
        x //= q
        k += 1
    return k


def q_integral(x: Fraction, q: int) -> bool:
    """Return whether the reduced denominator is prime to q."""
    return gcd(x.denominator, q) == 1


def hypotheses(sys: System, a: int) -> tuple[bool, ...]:
    """Decide (F1) to (F4) at the integer anchor a > rho exactly."""
    rho, (_, _, s, b, _) = sys.rho(), sys.star
    p, q = sys.p, sys.q
    if not (a > rho and q**s > p**b and b >= 1):
        raise ValueError((sys.name, a))
    f1 = all(sys.undo(t, rho) <= rho for t in sys.branches)
    # two affine maps compare on a half-line by the left end and the slope
    y0 = sys.redo(sys.star, Fraction(a))
    f2 = all(
        sys.undo(t, y0) >= sys.undo(sys.star, y0)
        and Fraction(p ** t[3], q ** t[2]) >= Fraction(p**b, q**s)
        for t in sys.branches
    )
    f3 = all(t[3] >= b for t in sys.branches)
    # an increasing letter is below a only on integers y < f_r(a)
    f4 = True
    for t in sys.branches:
        y = a
        while sys.undo(t, Fraction(y)) < a:
            f4 &= sys.undo(t, Fraction(y)).denominator != 1
            y += 1
    return f1, f2, f3, f4


def anchor_words(
    sys: System, a: int, depth: int, length: int, divisions: int
) -> Iterator[tuple[Fraction, Fraction, Fraction]]:
    """Yield (delta, F(a), F(rho)) for every word legal at a shadow of a."""
    rho, lam = sys.rho(), sys.slope()
    for j in range(depth + 1):
        y0 = Fraction(a)
        for _ in range(j):
            y0 = sys.redo(sys.star, y0)
        stack = [(y0, Fraction(1), 0, 0)]
        while stack:
            y, mu, used, spent = stack.pop()
            delta = mu * lam**j
            yield delta, y, y + delta * (rho - a)
            if used == length:
                continue
            for t in sys.branches:
                if spent + t[2] <= divisions:
                    z = sys.undo(t, y)
                    if q_integral(z, sys.q):
                        ratio = Fraction(sys.p ** t[3], sys.q ** t[2])
                        stack.append((z, mu * ratio, used + 1, spent + t[2]))


def clause_i(
    sys: System, a: int, bounds: tuple[int, int, int], mirror: bool = False
) -> tuple[int, int]:
    """Return the number of words tested and of failures of clause (i).

    The mirror form asks F(rho) >= rho and F(a) <= a instead.
    """
    tested = failed = 0
    for delta, fa, frho in anchor_words(sys, a, *bounds):
        tested += 1
        if mirror:
            good = frho >= sys.rho() and fa <= a and delta >= 1
        else:
            good = frho <= sys.rho() and fa >= a and delta >= 1
        if delta == 1:
            good &= fa == a
        failed += not good
    return tested, failed


def contracts(sys: System, word: str, a: int) -> bool:
    """Return whether a word is integral at a with slope below one."""
    y, mu = Fraction(a), Fraction(1)
    for name in word:
        t = next(t for t in sys.branches if t[0] == name)
        y, mu = sys.undo(t, y), mu * Fraction(sys.p ** t[3], sys.q ** t[2])
        if y.denominator != 1:
            return False
    return mu < 1


def visits(
    sys: System, low: int, high: int, cap: int, steps: int
) -> dict[int, list[tuple[int, int]]]:
    """Index the first visit of each value by the orbits of low..high-1."""
    index: dict[int, list[tuple[int, int]]] = {}
    for h in range(low, high):
        x, spent, seen = h, 0, set()
        for _ in range(steps):
            if x in seen or spent > cap:
                break
            seen.add(x)
            index.setdefault(x, []).append((h, spent))
            t, x = sys.step(x)
            spent += t[2]
    return index


def clause_ii(
    sys: System, a: int, top: int, mirror: bool, ecap: int
) -> tuple[int, int, int, int]:
    """Test clause (ii) or its mirror at every start up to top.

    Return (cases, violations, starts with a smaller ancestor past the
    budget, failures of the cylinder congruence).
    """
    rho, (_, _, s, b, c) = sys.rho(), sys.star
    p, q = sys.p, sys.q
    jmax = 7
    index = visits(sys, -40, top + 1, s * jmax + ecap, 400)
    cases = bad = beyond = congruence = 0
    first = a if not mirror else ceil(rho)
    for n in range(first, top + 1):
        e = min(order(n - a, q), ecap)
        x, j = n, 0
        while True:
            on_cylinder = ((q**s - p**b) * n + c) % p ** (b * j) == 0
            budget = s * j + e
            smaller = [k for h, k in index.get(x, []) if h < n]
            cases += 1
            bad += any(k <= budget for k in smaller)
            beyond += bool(smaller)
            t, nxt = sys.step(x)
            congruence += not on_cylinder
            if t != sys.star:
                # off the cylinder of the next length
                congruence += ((q**s - p**b) * n + c) % p ** (b * (j + 1)) == 0
                break
            if j == jmax:
                break
            x, j = nxt, j + 1
    return cases, bad, beyond, congruence


def catalogue(
    sys: System, a: int, depth: int, divisions: int, length: int, top: int
) -> tuple[int, int, int]:
    """Replay clause (iii): every bounded word pays no start of the class."""
    _, _, s, b, c = sys.star
    p, q = sys.p, sys.q
    modulus = p ** (b * depth) * q**divisions
    starts = [
        n
        for n in range(a, top)
        if ((q**s - p**b) * n + c) % p ** (b * depth) == 0
        and (n - a) % q**divisions == 0
    ]
    paid = 0
    for n in starts:
        x = n
        for _ in range(depth + 1):
            stack = [(Fraction(x), 0, 0)]
            while stack:
                y, used, spent = stack.pop()
                paid += y < n
                if used == length:
                    continue
                for t in sys.branches:
                    z = sys.undo(t, y)
                    if spent + t[2] <= divisions and z.denominator == 1:
                        stack.append((z, used + 1, spent + t[2]))
            x = sys.step(x)[1]
    return modulus, len(starts), paid


def predicted(m: int, d: int) -> list[int]:
    """Return the anchors the statement gives for T_(m,d), d > 0."""
    return [a for a, ok in ((0, d < m), (1, d <= m), (3, (m, d) == (3, 1))) if ok]


def main() -> int:
    """Run every check."""
    args = evidence_parser(__doc__ or 'Check the barrier.').parse_args()
    check = Checker()
    quick = args.quick

    # hypotheses: T_(m,d) and the base-p family, against the statement
    grid = range(3, 13, 2) if quick else range(3, 23, 2)
    mismatch = [
        (m, d)
        for m in grid
        for d in range(1, 3 * m, 2)
        if [a for a in range(40) if all(hypotheses(shortcut(m, d), a))]
        != predicted(m, d)
    ]
    check.check(
        '(v) T_(m,d): (F1)-(F4) hold at a in [0,40) exactly as listed',
        not mismatch,
        str(mismatch),
    )
    family_ok = True
    for p in range(2, 6 if quick else 8):
        listed = sorted(k * p + i for k in range(p) for i in range(k, p))
        found = [a for a in range(80) if all(hypotheses(base_family(p), a))]
        family_ok &= found == listed
    check.check(
        '(vii) T_[p]: (F1)-(F4) hold at a in [0,80) exactly for k<=i', family_ok
    )
    check.check(
        '(vi) S: (F1)-(F4) hold at a in [0,40) exactly for 0,1,3',
        [a for a in range(40) if all(hypotheses(SECTION, a))] == [0, 1, 3],
    )
    minus = shortcut(3, -1).mirror()
    check.check(
        '(v) 3x-1 mirrored is 3x+1, so (F1)-(F4) hold at 0,1,3',
        [a for a in range(40) if all(hypotheses(minus, a))] == [0, 1, 3]
        and minus.rho() == -1,
    )

    # clause (i) at the anchors and failures at the controls
    small, large, deep = (4, 8, 6) if quick else (6, 12, 9)
    strong = [
        (shortcut(3, 1), (0, 1, 3), False),
        (shortcut(5, 1), (0, 1), False),
        (shortcut(5, 3), (0, 1), False),
        (shortcut(3, 3), (1,), False),
        (shortcut(3, -1), (0, -1, -3), True),
        (SECTION, (0, 1, 3), False),
        (base_family(3), (0, 1, 2, 4, 5, 8), False),
    ]
    # the mirror form (iv) is tested on 3x-1 itself
    for sys, anchors, mirror in strong:
        for a in anchors:
            bounds = (small, large if len(sys.branches) == 2 else 7, deep)
            tested, failed = clause_i(sys, a, bounds, mirror)
            sides = 'F(rho) >= rho, F(a) <= a' if mirror else 'F(rho) <= rho, F(a) >= a'
            label = '(iv)' if mirror else '(i)'
            check.check(
                f'{label} {sys.name} at a={a}: {tested} legal words, '
                f'slope >= 1, {sides}',
                failed == 0 and tested > 0,
                f'{failed} failures',
            )
    for sys, a in (
        (shortcut(3, 1), 2),
        (shortcut(5, 1), 2),
        (SECTION, 2),
        (base_family(3), 3),
        (shortcut(3, 3), 0),
    ):
        tested, failed = clause_i(sys, a, (small, 10, deep))
        check.check(f'(i) control {sys.name} at a={a} has a failing word', failed > 0)
    t31 = shortcut(3, 1)
    slopes = [delta for delta, _, _ in anchor_words(t31, 7, small, large, deep)]
    check.check(
        f'3x+1 at a=7: only (F4) fails, yet all {len(slopes)} legal words '
        'have slope >= 1',
        hypotheses(t31, 7) == (True, True, True, False) and min(slopes) == 1,
    )
    named = [(t31, 'O', 2, 3), (t31, 'EOO', 4, 9)]
    for m in range(3, 11, 2):
        for d in range(m + 2, 3 * m, 2):
            first = next(a for a in range(m) if (2 * a - d) % m == 0)
            named.append((shortcut(m, d), 'O', first, m))
    lowered = all(
        contracts(sys, word, a)
        for sys, word, first, modulus in named
        for a in range(first, 200, modulus)
    )
    check.check('the contracting words named on the card are legal at a', lowered)

    # clause (ii) on all starts below a bound, and controls
    top = 300 if quick else 1500
    for sys, anchors, mirror in [
        (shortcut(3, 1), (0, 1, 3), False),
        (shortcut(5, 1), (0, 1), False),
        (shortcut(5, 3), (0, 1), False),
        (shortcut(3, 3), (1,), False),
        (SECTION, (0, 1, 3), False),
        (base_family(3), (0, 1, 2, 4, 5, 8), False),
        (shortcut(3, -1), (0, -1, -3), True),
    ]:
        for a in anchors:
            cases, bad, beyond, congruence = clause_ii(sys, a, top, mirror, 12)
            check.check(
                f'(ii) {sys.name} at a={a}: {cases} cases (n,j), none '
                f'within budget; {beyond} have a smaller h past it',
                bad == 0 and congruence == 0 and beyond > 0,
                f'{bad} violations',
            )
    for sys, a in (
        (shortcut(3, 1), 2),
        (shortcut(5, 1), 2),
        (SECTION, 2),
        (shortcut(3, 3), 0),
    ):
        cases, bad, _, _ = clause_ii(sys, a, top, False, 12)
        check.check(f'(ii) control {sys.name} at a={a} has violations', bad > 0)

    # clause (iii) at the classes of the statement
    for sys, a, depth, divisions in (
        (shortcut(3, 1), 3, 4, 3),
        (shortcut(3, 1), 0, 3, 2),
        (shortcut(5, 1), 1, 3, 2),
        (SECTION, 3, 2, 2),
    ):
        reach = 4000 if quick else 40000
        modulus, starts, paid = catalogue(sys, a, depth, divisions, 22, reach)
        check.check(
            f'(iii) {sys.name} at a={a}, J={depth}, R={divisions}: '
            f'{starts} starts of one class mod {modulus}, all words '
            'through length 22 pay none',
            starts > 0 and paid == 0,
        )

    # clause (viii): each hypothesis is needed
    witnesses = [
        (X1, 1, 81, 79, 0),
        (X2, 2, 3, 2, 2),
        (X3, 3, 9, 5, 1),
        (X4, 4, 3, 1, 0),
    ]
    for sys, broken, n, h, j in witnesses:
        held = hypotheses(sys, 0)
        y = n
        for _ in range(j):
            t, y = sys.step(y)
            if t != sys.star:
                y = None
                break
        x, spent, steps = h, 0, 0
        while x != y and steps < 20:
            t, x = sys.step(x)
            spent += t[2]
            steps += 1
        budget = sys.star[2] * j + order(n, sys.q)
        contracting = any(
            delta < 1 or (delta == 1 and fa < 0)
            for delta, fa, _ in anchor_words(sys, 0, 3, 8, 8)
        )
        check.check(
            f'(viii) {sys.name} breaks only (F{broken}); h={h} reaches '
            f'T^{j}({n}) with {spent} <= {budget} divisions',
            [i + 1 for i in range(4) if not held[i]] == [broken]
            and x == y
            and spent <= budget
            and h < n
            and contracting,
        )

    # sharpness at a=0, e=0 for 3x+1, and the printed start 111
    sharp = True
    for n in range(2, 3000):
        if n % 3 == 2:
            h = (2 * n - 1) // 3
            sharp &= 0 < h < n and t31.step(h) == (t31.star, n)
    check.check('sharpness: h=(2n-1)/3 < n reaches n with one odd step at e=0', sharp)
    y, path = 111, [111]
    for _ in range(4):
        y = t31.step(y)[1]
        path.append(y)
    check.check(
        'example: 111 -> 167 -> 251 -> 377 -> 566, ord_3(108)=3, ord_3(111)=1',
        path == [111, 167, 251, 377, 566] and order(108, 3) == 3 and order(111, 3) == 1,
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
