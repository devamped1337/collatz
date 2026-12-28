"""Test the finite identities used to carry L15073 over to the maps T_q.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15323_maximal_visit_sums_for_every_offset/evidence/main.py
It takes a few seconds with exact integer and rational arithmetic and needs
no data files. Use --quick for fewer offsets and smaller ranges. The checks
cover the sign facts, the affine and product identities, the odd predecessor
class, the shape of record cells and the inclusion behind their recursion on
small targets, and the cycles named on the card. They do not test the image
bound, the residue estimate or any asymptotic count.
"""

from __future__ import annotations

import random
from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


OFFSETS = (1, -1, 5, -5, 7, -7, 11, -13, 25, -35)
NEGATIVE = (-1, -5, -7, -13, -25, -35)
TILT = 32  # the record test uses a = 1/32


def step(q: int, x: int) -> int:
    """Apply T_q once on the integers."""
    return x // 2 if x % 2 == 0 else (3 * x + q) // 2


def orbit(q: int, x: int, length: int) -> list[int]:
    """Return x, T_q x, ..., T_q^length x."""
    sites = [x]
    for _ in range(length):
        x = step(q, x)
        sites.append(x)
    return sites


def odd_counts(sites: list[int]) -> list[int]:
    """Return J_0, ..., J_n for the sites x_0, ..., x_n."""
    counts = [0]
    for x in sites[:-1]:
        counts.append(counts[-1] + x % 2)
    return counts


def check_signs(checker: Checker, quick: bool) -> None:
    """Test the reflection, nonvanishing and the single crossing for q < 0."""
    span = 600 if quick else 3000
    reflect = all(
        step(q, -x) == -step(-q, x) and (x == 0 or step(q, x) != 0)
        for q in OFFSETS
        for x in range(-span, span + 1)
    )
    checker.check('T_q(-x) = -T_(-q)(x) and no nonzero x maps to 0', reflect)
    crossing = True
    crossed = 0
    for q in NEGATIVE:
        for x in range(1, span + 1):
            sites = orbit(q, x, 300)
            first = next((i for i, w in enumerate(sites) if w < 0), None)
            if first is None:
                continue
            crossed += 1
            crossing &= 2 * abs(sites[first]) < abs(q) and all(w < 0 for w in sites[first:])
            crossing &= 0 < sites[first - 1] and 3 * sites[first - 1] < abs(q)
    checker.check(
        f'Positive orbits cross once, below |q|/2 ({crossed} crossings)', crossing and crossed > 0
    )


def check_identities(checker: Checker, quick: bool) -> None:
    """Test the affine identity in integers and the product identity."""
    rng = random.Random(14713)
    cases = 300 if quick else 3000
    affine = 0
    for _ in range(cases):
        q = rng.choice(OFFSETS + (10**30 + 1, -(10**30 + 1)))
        x = rng.randrange(-(2**70), 2**70)
        sites = orbit(q, x, 80)
        counts = odd_counts(sites)
        ok = True
        for i in range(81):
            total = sum(3 ** (counts[i] - counts[j] - 1) * 2**j for j in range(i) if sites[j] % 2)
            ok &= 2**i * sites[i] == 3 ** counts[i] * x + q * total
        affine += ok
    checker.check(f'Affine identity through 80 steps in {cases} cases', affine == cases)
    products = 0
    bounds = 0
    floor = 50
    for _ in range(cases // 3):
        q = rng.choice(OFFSETS)
        x = rng.randrange(floor, 10**6)
        sites = orbit(q, x, 60)
        counts = odd_counts(sites)
        factor = Fraction(1)
        ok = True
        bound_ok = True
        for i in range(61):
            if sites[i] <= 0:
                break
            ratio = Fraction(2**i, 3 ** counts[i])
            ok &= ratio * sites[i] == x * factor and factor > 0
            if min(sites[: i + 1]) >= floor:
                bound_ok &= ratio <= Fraction(x, floor) * (1 + Fraction(abs(q), 3 * floor)) ** i
            if sites[i] % 2:
                factor *= 1 + Fraction(q, 3 * sites[i])
        products += ok
        bounds += bound_ok
    checker.check('Product identity on positive segments', products == cases // 3)
    checker.check('Growth bound while all sites stay above the floor', bounds == cases // 3)


def check_predecessors(checker: Checker) -> None:
    """Test that y has an odd predecessor exactly on the class 2q mod 3."""
    ok = True
    for q, y in product(OFFSETS, range(-500, 501)):
        near = (2 * y - q) // 3
        has = [w for w in (near - 1, near, near + 1) if w % 2 and step(q, w) == y]
        expected = y % 3 == 2 * q % 3
        ok &= bool(has) == expected
        if expected:
            ok &= has == [(2 * y - q) // 3]
    checker.check('Odd predecessors lie over the class 2q mod 3', ok)


def record(sites: list[int], counts: list[int], t: int) -> bool:
    """Test D_t > D_i for all i < t with a = 1/TILT, in integers."""
    return all(
        2 ** ((TILT - 1) * (t - i)) > 3 ** (TILT * (counts[t] - counts[i])) for i in range(t)
    )


def cells(q: int, z: int, depth: int) -> dict[tuple[int, int], set[int]]:
    """Return the record cells A_z(t, j) for t <= depth, positive starts."""
    found: dict[tuple[int, int], set[int]] = {}
    level = {z}
    for t in range(depth + 1):
        for x in level:
            sites = orbit(q, x, t)
            counts = odd_counts(sites)
            if sites[-1] != z or min(sites) < 1:
                raise ValueError('backward step left the positive segment')
            if record(sites, counts, t):
                found.setdefault((t, counts[t]), set()).add(x)
        following = set()
        for y in level:
            following.add(2 * y)
            w, rem = divmod(2 * y - q, 3)
            if not rem and w >= 1:
                following.add(w)
        level = following
    return found


def check_cells(checker: Checker, quick: bool) -> None:
    """Test the shape of record cells and the inclusion behind the recursion."""
    offsets = (5, -7, 1) if quick else (1, -1, 5, -5, 7, -7, 11, -13)
    targets = range(1, 30) if quick else range(1, 80)
    depth = 10 if quick else 13
    shape = True
    inclusion = True
    members = 0
    for q, z in product(offsets, targets):
        found = cells(q, z, depth)
        for (t, j), xs in found.items():
            size = Fraction(2**t, 3**j)
            shape &= 2 ** ((TILT - 1) * t) > 3 ** (TILT * j) or t == 0
            for x in xs:
                members += 1
                sites = orbit(q, x, t)
                counts = odd_counts(sites)
                offset = sum(Fraction(2**i, 3 ** counts[i]) for i in range(t) if sites[i] % 2)
                shape &= x - size * z == -Fraction(q, 3) * offset
                distance = 3 * abs(3**j * x - 2**t * z)
                shape &= 2 * distance**TILT <= (distance + abs(q) * 2**t) ** TILT
                if t:
                    # the image lies in a cell one date earlier, over the right class
                    image = step(q, x)
                    inclusion &= image in found.get((t - 1, j - x % 2), set())
                    inclusion &= x == 2 * image if x % 2 == 0 else image % 3 == 2 * q % 3
    checker.check(f'Record cell shape on {members} members', shape)
    checker.check('Record cells at date t+1 lie over cells at date t', inclusion)
    witness = cells(5, 7, 12)
    total = sum(len(xs) for xs in witness.values())
    # a forward search over every start up to 2^t z, since x <= Rz for q > 0
    forward = 0
    for t in range(13):
        for x in range(1, 2**t * 7 + 1):
            sites = orbit(5, x, t)
            forward += sites[-1] == 7 and record(sites, odd_counts(sites), t)
    checker.check(
        'Witness: q=5, z=7, dates through 12', total == forward == 119, str((total, forward))
    )


def cycle(q: int, start: int) -> list[int]:
    """Return the cycle of T_q through start, or [] after 1000 steps."""
    sites = [start]
    for _ in range(1000):
        nxt = step(q, sites[-1])
        if nxt == start:
            return sites
        sites.append(nxt)
    return []


def check_cycles(checker: Checker) -> None:
    """Test the cycles quoted on the card."""
    lengths = {
        (-1, 1): 1,
        (-1, 5): 3,
        (-1, 17): 11,
        (5, 1): 3,
        (5, 19): 5,
        (5, 23): 5,
        (1, -1): 1,
        (1, -5): 3,
        (1, -17): 11,
    }
    ok = all(len(cycle(q, s)) == n for (q, s), n in lengths.items())
    ok &= cycle(-1, 5) == [5, 7, 10] and cycle(1, -5) == [-5, -7, -10]
    ok &= 1 not in cycle(-1, 17) + cycle(5, 19) + cycle(5, 23)
    checker.check('Cycles of T_(-1), T_5 and of T on negative integers', ok)


def main() -> int:
    """Run the finite tests."""
    args = evidence_parser('Check the finite identities behind L15323.').parse_args()
    checker = Checker()
    check_signs(checker, args.quick)
    check_identities(checker, args.quick)
    check_predecessors(checker)
    check_cells(checker, args.quick)
    check_cycles(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
