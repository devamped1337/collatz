"""Check the finite-date forms of the coalescence metric on the affine group.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14682_coalescence_metric_on_the_affine_group/evidence/main.py
With --quick the dates and families are smaller.

An element (c, r) of the group is the map x -> 3^c x + r with c an integer
and r in Z[1/3]. All arithmetic is exact, with rational numbers. The parity
of p / 3^n is the parity of p. The checks are:

- the stopped tree of every state in a grid is finite and its weights have
  sum one; at each state at most one successor keeps the denominator;
- for elements that include negative degrees and intercepts outside Z, the
  failure counts from complete enumeration of u modulo 2^m equal those of
  the quotient state computed from the one-step relations;
- the triangle inequality and the negative-type inequality for the failure
  counts, and right invariance under elements outside the monoid;
- agreement at a date does not depend on the lift of u;
- the finite sum over the stopped tree reproduces the failure probability
  and the mean gap at a date past the clearing date;
- the mean gap does not decrease and is at least the degree, and at degree
  zero it is at least one once the first differing digit has been read.
"""

from __future__ import annotations

from fractions import Fraction
from functools import cache
from itertools import combinations, permutations

from tools import Checker, evidence_parser

Element = tuple[int, Fraction]

THREE = Fraction(3)
ORIGIN: Element = (0, Fraction(0))
FAMILY: tuple[Element, ...] = (
    ORIGIN,
    (0, Fraction(1)),
    (1, Fraction(0)),
    (0, Fraction(1, 3)),
    (-1, Fraction(2)),
    (2, Fraction(-5, 9)),
    (-2, Fraction(1, 3)),
    (1, Fraction(7, 3)),
)
RIGHT: tuple[Element, ...] = (
    (-1, Fraction(0)),
    (0, Fraction(2, 9)),
    (-2, Fraction(-5, 3)),
    (1, Fraction(4)),
)


def parity(x: Fraction) -> int:
    """Return the 2-adic parity of an element of Z[1/3]."""
    return x.numerator % 2


def step(x: Fraction) -> Fraction:
    """Apply the shortcut map to an element of Z[1/3]."""
    return (3 * x + 1) / 2 if parity(x) else x / 2


def apply(g: Element, x: int) -> Fraction:
    """Evaluate the map g at an integer."""
    return THREE ** g[0] * x + g[1]


def compose(g: Element, h: Element) -> Element:
    """Return g after h."""
    return (g[0] + h[0], THREE ** g[0] * h[1] + g[1])


def inverse(g: Element) -> Element:
    """Return the inverse map."""
    return (-g[0], -g[1] / THREE ** g[0])


def quotient(g: Element, h: Element) -> Element:
    """Return h after the inverse of g, for deg g <= deg h."""
    return compose(h, inverse(g))


def successors(state: Element) -> tuple[Element, Element]:
    """Return the two states that one fair step produces."""
    a, i = state
    if parity(i) == 0:
        return ((a, i / 2), (a, (3 * i + 1 - 3**a) / 2))
    if a >= 1:
        return ((a + 1, (3 * i + 1) / 2), (a - 1, (i - 3 ** (a - 1)) / 2))
    return ((1, (3 * i + 1) / 2), (1, (1 - 3 * i) / 2))


@cache
def failures(state: Element, m: int) -> int:
    """Count the residues modulo 2^m that have not coalesced by date m."""
    if state == ORIGIN:
        return 0
    if m == 0:
        return 1
    first, second = successors(state)
    return failures(first, m - 1) + failures(second, m - 1)


@cache
def gap_sum(state: Element, m: int) -> int:
    """Sum the absolute count gap at date m over the residues modulo 2^m."""
    if state == ORIGIN:
        return 0
    if m == 0:
        return state[0]
    first, second = successors(state)
    return gap_sum(first, m - 1) + gap_sum(second, m - 1)


def direct(g: Element, h: Element, u: int, m: int) -> tuple[int, list[int]]:
    """Follow both paths from u: first agreement date (m + 1 if none), gaps."""
    x, y = apply(g, u), apply(h, u)
    gap = h[0] - g[0]
    gaps = [gap]
    sigma = 0 if gap == 0 and x == y else m + 1
    for j in range(1, m + 1):
        gap += parity(y) - parity(x)
        x, y = step(x), step(y)
        gaps.append(gap)
        if sigma > m and gap == 0 and x == y:
            sigma = j
    return (sigma, gaps)


def leaves(state: Element) -> list[tuple[int, Element]]:
    """Return the depths and states of the first integral successors."""
    found, layer, depth = [], [state], 0
    while layer:
        following: list[Element] = []
        for s in layer:
            if s[1].denominator == 1:
                found.append((depth, s))
            else:
                following.extend(successors(s))
        layer = following
        depth += 1
    return found


def check_trees(chk: Checker, quick: bool) -> None:
    """Check that denominators clear and that the finite sums reproduce dates."""
    top, deepest = (3 if quick else 5), 0
    weights, keep, states = True, True, 0
    for a in range(top):
        for n in range(1, 4):
            for p in range(-40, 41):
                if p % 3 == 0:
                    continue
                state = (a, Fraction(p, 3**n))
                states += 1
                found = leaves(state)
                deepest = max(deepest, max(depth for depth, _ in found))
                weights = weights and sum(
                    Fraction(1, 2**depth) for depth, _ in found
                ) == Fraction(1)
                kept = [s[1].denominator == 3**n for s in successors(state)]
                below = all(3**n % s[1].denominator == 0 for s in successors(state))
                keep = keep and below and sum(kept) <= 1
    chk.check(f'the grid has {162 * top} states', states == 162 * top)
    chk.check('the weights of every stopped tree have sum one', weights)
    chk.check('at most one successor keeps the denominator', keep)
    print(f'  largest clearing date on the grid: {deepest}')
    third = sorted(leaves((0, Fraction(1, 3))))
    chk.check(
        'the leaves of (0, 1/3) are (1, 0) and (1, 1) at depth one',
        third == [(1, (1, Fraction(0))), (1, (1, Fraction(1)))],
    )
    m = 10 if quick else 14
    combined, tested = True, 0
    for a in range(3):
        for p, n in ((1, 1), (-2, 1), (5, 1), (1, 2), (-4, 2), (7, 2)):
            state = (a, Fraction(p, 3**n))
            found = leaves(state)
            if max(depth for depth, _ in found) > m:
                continue
            tested += 1
            combined = combined and failures(state, m) == sum(
                failures(s, m - depth) for depth, s in found
            )
            combined = combined and gap_sum(state, m) == sum(
                gap_sum(s, m - depth) for depth, s in found
            )
    chk.check('some stopped tree was compared', tested >= 6)
    chk.check(f'the finite sums over leaves reproduce date {m}', combined)


def check_family(chk: Checker, m: int) -> None:
    """Compare enumeration with quotient states and test the metric laws."""
    reduced, gaps_match, invariant = True, True, True
    fail: dict[tuple[Element, Element], list[int]] = {}
    sigmas: dict[tuple[Element, Element], list[int]] = {}
    for g, h in combinations(FAMILY, 2):
        low, high = (g, h) if g[0] <= h[0] else (h, g)
        delta = quotient(low, high)
        runs = [direct(low, high, u, m) for u in range(2**m)]
        dates = [sigma for sigma, _ in runs]
        # one residue modulo 2^j stands for 2^(m-j) residues modulo 2^m
        counts = [sum(1 for sigma in dates if sigma > j) for j in range(m + 1)]
        totals = [sum(abs(gaps[j]) for _, gaps in runs) for j in range(m + 1)]
        for j in range(m + 1):
            reduced = reduced and counts[j] == failures(delta, j) * 2 ** (m - j)
            gaps_match = gaps_match and totals[j] == gap_sum(delta, j) * 2 ** (m - j)
        if low[0] == high[0]:
            back = quotient(high, low)
            reduced = reduced and failures(back, m) == failures(delta, m)
        for eta in RIGHT:
            moved = [
                direct(compose(low, eta), compose(high, eta), u, m)[0]
                for u in range(2**m)
            ]
            invariant = invariant and counts == [
                sum(1 for sigma in moved if sigma > j) for j in range(m + 1)
            ]
        for pair in ((g, h), (h, g)):
            fail[pair] = counts
            sigmas[pair] = dates
    chk.check('enumeration and the quotient state give equal failure counts', reduced)
    chk.check('enumeration and the quotient state give equal gap sums', gaps_match)
    chk.check('right composition with elements outside M keeps the counts', invariant)
    pointwise = all(
        sigmas[(x, z)][u] <= max(sigmas[(x, y)][u], sigmas[(y, z)][u])
        for x, y, z in permutations(FAMILY, 3)
        for u in range(2**m)
    )
    chk.check('agreement of two pairs gives agreement of the third', pointwise)
    negative_type = True
    for subset in combinations(FAMILY, 4):
        for minus in combinations(subset, 2):
            weight = {x: (-1 if x in minus else 1) for x in subset}
            for j in range(m + 1):
                total = sum(
                    weight[x] * weight[y] * fail[(x, y)][j]
                    for x, y in combinations(subset, 2)
                )
                negative_type = negative_type and total <= 0
    chk.check('failure counts satisfy the negative-type inequality', negative_type)


def check_lifts(chk: Checker) -> None:
    """Check that agreement through date 7 depends on u modulo 2^7 only."""
    ok = True
    for g, h in (
        (FAMILY[3], FAMILY[4]),
        (FAMILY[5], FAMILY[6]),
        (FAMILY[1], FAMILY[7]),
    ):
        for u in range(2**7):
            base = direct(g, h, u, 7)
            for lift in (1, -1, 4321):
                ok = ok and direct(g, h, u + 2**7 * lift, 7) == base
    chk.check('agreement and gaps through date 7 are functions of u modulo 2^7', ok)


def check_means(chk: Checker, m: int) -> None:
    """Check monotonicity of the mean gap and the lower bounds."""
    monotone, bounded = True, True
    for a in range(4):
        for n in range(3):
            for p in range(-9, 10):
                state = (a, Fraction(p, 3**n))
                if state == ORIGIN:
                    continue
                numerator = state[1].numerator
                valuation = (numerator & -numerator).bit_length() - 1 if p else 0
                for j in range(m):
                    monotone = monotone and 2 * gap_sum(state, j) <= gap_sum(
                        state, j + 1
                    )
                    if a >= 1 or j > valuation:
                        bounded = bounded and gap_sum(state, j) >= max(1, a) * 2**j
    chk.check('the mean gap does not decrease in the date', monotone)
    chk.check('the mean gap meets the degree and first digit bounds', bounded)


def main() -> int:
    """Run every finite check."""
    args = evidence_parser(__doc__ or 'Check the metric on the group.').parse_args()
    chk = Checker()
    check_trees(chk, args.quick)
    check_lifts(chk)
    check_family(chk, 6 if args.quick else 9)
    check_means(chk, 8 if args.quick else 11)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
