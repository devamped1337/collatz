"""Check the finite-date identities behind the invariant walls.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14684_invariant_walls_for_the_coalescence_metric/evidence/main.py
With --quick the dates are smaller.

An element (c, r) of the group is the map x -> 3^c x + r with c an integer
and r in Z[1/3]. All arithmetic is exact, with rational numbers. For a
finite family S of maps and each residue u modulo 2^m the program forms
the classes of S at date m: two maps are in one class if their paths from
u agree in site and adjusted odd count. It checks:

- two maps in different classes are separated by exactly two classes, so
  half the number of separating classes, summed over u, is the failure
  count of the pair;
- translation: the classes of S at eta(u) are those of S eta at u, moved
  back by eta, and u -> eta(u) permutes the residues modulo 2^m;
- the number of residues at which a given subset of S is the trace of a
  class is unchanged when S is replaced by S eta;
- the cocycle relation at the classes, and that the sum of b(eta)^2 over
  the classes is twice the failure count of the identity and eta.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import combinations

from tools import Checker, evidence_parser

Element = tuple[int, Fraction]
Partition = frozenset[frozenset[Element]]

THREE = Fraction(3)
IDENTITY: Element = (0, Fraction(0))
FAMILY: tuple[Element, ...] = (
    IDENTITY,
    (0, Fraction(1)),
    (1, Fraction(0)),
    (0, Fraction(1, 3)),
    (-1, Fraction(2)),
    (2, Fraction(-5, 9)),
    (1, Fraction(-1)),
)
SHIFTS: tuple[Element, ...] = (
    (1, Fraction(0)),
    (-1, Fraction(1)),
    (0, Fraction(-2, 9)),
    (2, Fraction(5, 3)),
)


def parity(x: Fraction) -> int:
    """Return the 2-adic parity of an element of Z[1/3]."""
    return x.numerator % 2


def compose(g: Element, h: Element) -> Element:
    """Return g after h."""
    return (g[0] + h[0], THREE ** g[0] * h[1] + g[1])


def inverse(g: Element) -> Element:
    """Return the inverse map."""
    return (-g[0], -g[1] / THREE ** g[0])


def label(g: Element, u: Fraction, m: int) -> Element:
    """Return the adjusted odd count and the site of g at date m."""
    x = THREE ** g[0] * u + g[1]
    count = g[0]
    for _ in range(m):
        if parity(x):
            count += 1
            x = (3 * x + 1) / 2
        else:
            x = x / 2
    return (count, x)


def classes(family: tuple[Element, ...], u: Fraction, m: int) -> Partition:
    """Return the partition of the family at date m."""
    groups: dict[Element, set[Element]] = {}
    for g in family:
        groups.setdefault(label(g, u, m), set()).add(g)
    return frozenset(frozenset(group) for group in groups.values())


def residue(x: Fraction, m: int) -> int:
    """Reduce an element of Z[1/3] modulo 2^m."""
    return x.numerator * pow(x.denominator, -1, 2**m) % 2**m


def check_cuts(chk: Checker, m: int) -> None:
    """Check that half the separating classes count the failures of a pair."""
    exact = True
    separated = 0
    for u in range(2**m):
        partition = classes(FAMILY, Fraction(u), m)
        for x, y in combinations(FAMILY, 2):
            cutting = sum(1 for part in partition if (x in part) != (y in part))
            differ = label(x, Fraction(u), m) != label(y, Fraction(u), m)
            separated += differ
            exact = exact and cutting == 2 * differ
    chk.check('separated pairs are cut by exactly two classes', exact)
    total = 2**m * len(FAMILY) * (len(FAMILY) - 1) // 2
    chk.check('some pairs agree and some do not', 0 < separated < total)


def check_translation(chk: Checker, m: int) -> None:
    """Check the translation identity and the invariance of trace counts."""
    identity, permuted, invariant = True, True, True
    base = Counter(
        part for u in range(2**m) for part in classes(FAMILY, Fraction(u), m)
    )
    for eta in SHIFTS:
        moved = tuple(compose(g, eta) for g in FAMILY)
        back = {compose(g, eta): g for g in FAMILY}
        images = set()
        counts: Counter[frozenset[Element]] = Counter()
        for u in range(2**m):
            image = THREE ** eta[0] * u + eta[1]
            images.add(residue(image, m))
            here = frozenset(
                frozenset(back[g] for g in part)
                for part in classes(moved, Fraction(u), m)
            )
            identity = identity and here == classes(FAMILY, image, m)
            identity = identity and here == classes(
                FAMILY, Fraction(residue(image, m)), m
            )
            counts.update(here)
        permuted = permuted and len(images) == 2**m
        invariant = invariant and counts == base
    chk.check('classes at eta(u) are the translated classes at u', identity)
    chk.check('each translation permutes the residues', permuted)
    chk.check('trace counts are invariant under right translation', invariant)


def cocycle(eta: Element, part: frozenset[Element]) -> int:
    """Evaluate b(eta) at a cut given by its members in a finite family."""
    return (inverse(eta) in part) - (IDENTITY in part)


def check_cocycle(chk: Checker, m: int) -> None:
    """Check the cocycle relation and the norm identity at finite dates."""
    relation, norms = True, True
    for eta in SHIFTS:
        for zeta in SHIFTS:
            product = compose(eta, zeta)
            points = (IDENTITY, inverse(eta), inverse(product))
            for u in range(2**m):
                for part in classes(points, Fraction(u), m):
                    moved = frozenset(compose(g, eta) for g in part)
                    relation = relation and cocycle(product, part) == cocycle(
                        eta, part
                    ) + cocycle(zeta, moved)
        square = 0
        failed = 0
        for u in range(2**m):
            point = Fraction(u)
            for part in classes((IDENTITY, inverse(eta)), point, m):
                square += cocycle(eta, part) ** 2
            failed += label(IDENTITY, point, m) != label(eta, point, m)
        norms = norms and square == 2 * failed
    chk.check('b(eta zeta) = b(eta) + pi(eta) b(zeta) at every class', relation)
    chk.check('the squared norm of b(eta) counts the failures of id, eta', norms)


def main() -> int:
    """Run every finite check."""
    args = evidence_parser(__doc__ or 'Check the finite walls.').parse_args()
    chk = Checker()
    m = 6 if args.quick else 9
    check_cuts(chk, m)
    check_translation(chk, m)
    check_cocycle(chk, m)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
