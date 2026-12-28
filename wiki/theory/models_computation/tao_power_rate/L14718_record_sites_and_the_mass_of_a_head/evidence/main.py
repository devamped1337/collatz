"""Test the finite facts behind the record sites of a head.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14718_record_sites_and_the_mass_of_a_head/evidence/main.py
It takes about half a minute with exact integer arithmetic and needs no data
files. Use --quick for smaller ranges. The checks cover the integer
inequalities behind the constants, the complete list of the record sites of
a target, the size and class facts for these sites, the covering of the
strict visitors by record cells, the multiplicity of the strict visits to
record sites, the labels of both signs, the gates behind a negative label,
the scaling by a common factor, and the predecessors of a head. They do not
test the record estimate taken from the proof of L15324, the count taken
from L15327, any limit, or any density. The counted proportions printed at
the end are observations.
"""

from __future__ import annotations

from fractions import Fraction
from math import comb

from tools import Checker, evidence_parser


LEVEL = 128  # the stop level is M = 128 |q|
WIDTH = 144  # 128 + C_a < 144 at the tilt a = 1/32
TILT = 16  # sites are compared through 2^(t/16)
SLOPE = 32  # multipliers are compared through 2^(i/32)
FULL_PAIRS = (
    (5, 1),
    (5, 7),
    (-5, 1),
    (7, 1),
    (7, 5),
    (-7, 1),
    (-7, 5),
    (11, 1),
    (-11, 1),
    (-11, -1),
    (13, 5),
    (-13, 1),
    (-17, -1),
)
QUICK_PAIRS = ((5, 1), (5, 7), (-5, 1), (7, 5), (-7, 5), (-11, -1), (-17, -1))
CAP = 10**6  # no orbit of the tests is longer than this before it repeats


def step(q: int, x: int) -> int:
    """Apply T_q once on the integers."""
    return x // 2 if x % 2 == 0 else (3 * x + q) // 2


def records(q: int, x: int) -> list[tuple[int, int]]:
    """Return the pairs (t, T_q^t x) at which 2^(t/16) |T_q^t x| is a strict record low."""
    found = [(0, x)]
    t0, u0 = 0, abs(x)
    t, u = 0, x
    # a site has absolute value >= 1, so no record follows once 2^(t - t0) >= u0^16
    while 2 ** (t + 1 - t0) < u0**TILT:
        t += 1
        u = step(q, u)
        if abs(u) < u0 and 2 ** (t - t0) * abs(u) ** TILT < u0**TILT:
            found.append((t, u))
            t0, u0 = t, abs(u)
    return found


def arrival(q: int, x: int, eta: int) -> int | None:
    """Return the time at which x reaches eta strictly, or None."""
    for t, u in records(q, x):
        if u == eta:
            return t
    return None


def walk(q: int, x: int) -> list[int]:
    """Return the sites of the orbit of x up to the first repeat."""
    seen = set()
    sites = []
    while x not in seen:
        if len(sites) > CAP:
            raise RuntimeError(f'orbit of T_{q} too long')
        seen.add(x)
        sites.append(x)
        x = step(q, x)
    return sites


def exceeds(i: int, j: int) -> bool:
    """Test 2^i 3^(-j) > 2^(i/32) in integers."""
    return 2 ** ((SLOPE - 1) * i) > 3 ** (SLOPE * j)


def horizon(q: int, eta: int) -> int:
    """Return the least h with 2^(h/32) |eta| >= 144 |q|."""
    h = 0
    while 2**h * abs(eta) ** SLOPE < (WIDTH * abs(q)) ** SLOPE:
        h += 1
    return h


def needed(length: int) -> list[int]:
    """Return for each i <= length the least j with 2^i 3^(-j) <= 2^(i/32)."""
    need = []
    j = 0
    for i in range(length + 1):
        while exceeds(i, j):
            j += 1
        need.append(j)
    return need


def slow_stop(q: int, z: int, need: list[int]) -> tuple[int, int] | None:
    """Return (h, v) when R_i(z) <= 2^(i/32) up to the first site v <= M."""
    m = LEVEL * abs(q)
    last = len(need) - 1
    i, j, u = 0, 0, z
    while u > m:
        if i == last:
            return None
        if u % 2:
            j += 1
            u = (3 * u + q) // 2
        else:
            u //= 2
        i += 1
        if j < need[i]:
            return None
    return i, u


def record_sites(q: int, eta: int) -> list[int]:
    """Return every z > 64 |q| that reaches eta strictly and is slow to its stop."""
    size = abs(q)
    m = LEVEL * size
    need = needed(horizon(q, eta))
    found = [z for z in range(m // 2 + 1, m + 1) if arrival(q, z, eta) is not None]
    # above M the first two sites of a member are odd, so z = 3 (2 - q)
    # modulo 4, and a member is below 144^2 q^2 / |eta|
    first = m + 1
    while (first - 3 * (2 - q)) % 4:
        first += 1
    for z in range(first, WIDTH * WIDTH * size * size // abs(eta) + 1, 4):
        if slow_stop(q, z, need) is not None and arrival(q, z, eta) is not None:
            found.append(z)
    return found


def record_site(q: int, x: int) -> tuple[int, int, int]:
    """Return (tau, J_tau, z) at the first maximum of D up to the stop of x."""
    m = LEVEL * abs(q)
    i, j, u = 0, 0, x
    best = (0, 0, x)
    while u > m:
        if u % 2:
            j += 1
        u = step(q, u)
        i += 1
        # D_i > D_tau  <=>  2^(i - tau) 3^(-(j - J_tau)) > 2^((i - tau)/32)
        if exceeds(i - best[0], j - best[1]):
            best = (i, j, u)
    return best


def check_constants(checker: Checker) -> None:
    """Evaluate the integer inequalities of Section 2 of the proof."""
    checker.check(
        'The integer inequalities behind the constants hold',
        2 * 48**32 > 49**32
        and 2 * 383**32 > 384**32
        and 2 * 191**32 > 192**32
        and 2**155 > 3**96
        and WIDTH**4 < 2**29
        and 25000 < 29 * 864
        and needed(2) == [0, 1, 2],
    )
    # R_i <= 2^(i/32) forces at least 3/5 of the first i steps to be odd
    need = needed(4000)
    checker.check(
        'A multiplier below 2^(i/32) needs at least 3i/5 odd steps',
        all(5 * need[i] >= 3 * i for i in range(4001)),
    )
    # the words of length b with at least 3b/5 ones number at most 29^(b/5)
    checker.check(
        'At most 29^(b/5) words of length b have 3b/5 ones or more',
        all(
            sum(comb(b, k) for k in range((3 * b + 4) // 5, b + 1)) ** 5 <= 29**b
            for b in range(1, 301)
        ),
    )


def check_record_sites(
    checker: Checker, quick: bool
) -> dict[tuple[int, int], list[int]]:
    """List the record sites of each target and test their size and classes."""
    pairs = QUICK_PAIRS if quick else FULL_PAIRS
    table = {}
    sizes = True
    levels = True
    classes = True
    total = 0
    for q, eta in pairs:
        size = abs(q)
        m = LEVEL * size
        need = needed(horizon(q, eta))
        sites = record_sites(q, eta)
        table[(q, eta)] = sites
        total += len(sites)
        for z in sites:
            t = arrival(q, z, eta)
            h, _ = slow_stop(q, z, need)
            # the stop comes before the arrival, and z < 144 |q| 2^(h/32)
            sizes &= h <= t and z**SLOPE < (WIDTH * size) ** SLOPE * 2**h
            sizes &= 2**t * abs(eta) ** TILT < z**TILT
            sizes &= z * abs(eta) < WIDTH * WIDTH * size * size
            # the class of z is 2^t 3^(-J) eta
            odd = 0
            u = z
            b = (z // size).bit_length() - 1
            early = 0
            for i in range(t):
                if u % 2:
                    odd += 1
                    if i < b:
                        early += 1
                u = step(q, u)
            classes &= u == eta and (3**odd * z - 2**t * eta) % size == 0
            if z >= 2 * m:
                # from 256 |q| on the first b steps come before the stop
                levels &= h >= b and 5 * early >= 3 * b
    checker.check(
        f'Each record site is below 144 |q| 2^(h/32) and 144^2 q^2/|eta| ({total} sites)',
        sizes,
    )
    checker.check(
        'A record site in [2^b |q|, 2^(b+1) |q|), b >= 8, has h >= b and 3b/5 odd early steps',
        levels,
    )
    checker.check('The class of a record site is 2^t 3^(-J) eta modulo |q|', classes)
    empty = [pair for pair in pairs if not any(z % 3 for z in table[pair])]
    print(f'    targets with no record site prime to 3: {empty}')
    return table


def check_covering(
    checker: Checker, quick: bool, table: dict[tuple[int, int], list[int]]
) -> None:
    """Test the covering by record cells and the multiplicity of the visits."""
    top = 2**12 if quick else 2**14
    cover = True
    width = True
    many = True
    later = True
    closed = True
    worst = 0
    starts = 0
    lines = []
    for (q, eta), sites in table.items():
        size = abs(q)
        m = LEVEL * size
        members = set(sites)
        count = 0
        for x in range(1, top + 1):
            rec = records(q, x)
            if all(u != eta for _, u in rec):
                continue
            count += 1
            n = arrival(q, x, eta)
            # the record sites that x reaches strictly, in the order of the visits
            hits = [u for t, u in rec if t <= n and u in members]
            worst = max(worst, len(hits))
            many &= len(hits) <= 3
            later &= all(u < m for u in hits[1:])
            if x <= 512:
                # every site of a strict visitor before the target is one
                u = x
                for i in range(n):
                    closed &= arrival(q, u, eta) == n - i
                    u = step(q, u)
            if x > m:
                starts += 1
                tau, odd, z = record_site(q, x)
                cover &= z in members
                # the cell of z has width |q| C_a R, so x >= R z / 2
                width &= 2 * 3**odd * x >= 2**tau * z
        prime = [z for z in sites if z % 3]
        if prime and not quick:
            total = sum(Fraction(1, z) for z in prime)
            lines.append((q, eta, len(prime), float(count / (top * total))))
    checker.check(
        f'Each strict visitor above M lies in the cell of a listed record site ({starts} starts)',
        cover,
    )
    checker.check('A start in the cell of z with multiplier R is at least Rz/2', width)
    checker.check(
        f'A start reaches strictly at most three record sites (most found: {worst})', many
    )
    sharp = True
    for q, x, expected in ((-1, 127, [127, 95, 71]), (1, 89, [89, 67])):
        members = set(record_sites(q, 1))
        hits = [u for _, u in records(q, x) if u in members and u % 3]
        sharp &= arrival(q, x, 1) is not None and hits == expected
    checker.check('The two examples at target 1 attain the bounds of Lemma 6.1', sharp)
    checker.check('Every record site after the first lies below M', later)
    checker.check('Each site of a strict visitor reaches the target strictly', closed)
    for q, eta, number, ratio in lines:
        print(
            f'    q={q}, target {eta}: {number} record sites prime to 3,'
            f' counted proportion / sum of 1/z = {ratio:.3f}'
        )
    if lines:
        # an observation on the tested range, not a consequence of the theorem
        checker.check(
            'In the tested range the counted proportion is 1 to 4 times the sum of 1/z',
            all(1 <= ratio <= 4 for _, _, _, ratio in lines),
        )


def check_labels(checker: Checker, quick: bool) -> None:
    """Test the labels of both signs, their classes and the gates."""
    top = 2**11 if quick else 2**13
    offsets = (5, -5, 7, -7, 11, -11, 13, -13, -17, -23, 25, -35)
    fixed = True
    ones = True
    visitors = True
    classes = True
    small = True
    gates = True
    thin = True
    negative = {}
    for q in offsets:
        size = abs(q)
        # 1 and -1 are fixed by the label at every offset
        ones &= len(records(q, 1)) == 1 and len(records(q, -1)) == 1
        seen = {}
        for x in range(1, top + 1):
            rec = records(q, x)
            t, label = rec[-1]
            if label not in seen:
                seen[label] = len(records(q, label)) == 1
            fixed &= seen[label]
            # every strict record site of x has the label of x
            for _, u in rec:
                if u not in seen:
                    seen[u] = len(records(q, u)) == 1
                visitors &= seen[u] == (u == label)
            odd = 0
            u = x
            gate = None
            for _ in range(t):
                if u % 2:
                    odd += 1
                if u > 0 and step(q, u) < 0:
                    gate = u
                u = step(q, u)
            classes &= (2**t * label - 3**odd * x) % size == 0
            if label < 0:
                w = -label
                # the gate is above 2^(1/16) w, and 3 gate < |q|
                small &= q < 0 and 2 * (3 * w) ** TILT < size**TILT
                gates &= gate is not None and gate % 2 == 1 and 3 * gate < size
                gates &= arrival(q, gate, label) is not None
                negative.setdefault((q, label), []).append((x, gate))
    for (q, label), found in negative.items():
        size = abs(q)
        good = [
            m
            for m in range(1, (size + 2) // 3, 2)
            if m % 3 and 3 * m < size and arrival(q, m, label) is not None
        ]
        if not good:
            # only gates divisible by 3 lead to this label
            thin &= all(g % 3 == 0 and x % g == 0 for x, g in found)
            thin &= all((x // g) & (x // g - 1) == 0 for x, g in found)
    checker.check('The label of a start is fixed by the label', fixed)
    checker.check('1 and -1 are fixed by the label at every tested offset', ones)
    checker.check(
        'A strict record site of x is fixed by the label only at the label', visitors
    )
    checker.check(
        'The class of the label is 2^(-t) 3^J times the class of the start', classes
    )
    checker.check(
        'A negative label -w of a positive start has q < 0 and 2^(1/16) 3w < |q|', small
    )
    checker.check(
        'Its last positive site is a gate that reaches the label strictly', gates
    )
    checker.check('With no such gate prime to 3 the starts are 2^j times a gate', thin)
    # below 17 the only possible gate prime to 3 is 1, with no strict visit at positive time
    least = arrival(-17, 5, -1) == 1 and len(records(-17, -1)) == 1
    for q in (-1, -5, -7, -11, -13):
        for m in range(1, (abs(q) + 2) // 3, 2):
            if m % 3 and 3 * m < abs(q):
                least &= all(u > 0 for _, u in records(q, m))
    checker.check(
        'No gate prime to 3 reaches a negative site strictly for |q| < 17; 5 reaches -1 at q = -17',
        least,
    )
    print(f'    negative labels of positive starts up to {top}: {sorted(negative)}')


def check_scaling(checker: Checker, quick: bool) -> None:
    """Test Z_q(g eta) = g Z_(q/g)(eta) on a truncated range."""
    height = 2**9 if quick else 2**11
    same = True
    for q, g, eta in ((35, 5, 1), (-35, 7, 1), (55, 11, 1), (-25, 5, -1), (35, 7, 11)):
        r = q // g
        need = needed(horizon(r, eta))
        big = set()
        for z in range(LEVEL * abs(q) // 2 + 1, height * abs(q) + 1):
            if slow_stop(q, z, need) is not None and arrival(q, z, g * eta) is not None:
                big.add(z)
        little = set()
        for z in range(LEVEL * abs(r) // 2 + 1, height * abs(r) + 1):
            if slow_stop(r, z, need) is not None and arrival(r, z, eta) is not None:
                little.add(z)
        same &= horizon(q, g * eta) == horizon(r, eta)
        same &= big == {g * z for z in little}
    checker.check(
        'The record sites of g eta under T_q are g times those of eta under T_(q/g)',
        same,
    )


def check_predecessors(checker: Checker, quick: bool) -> None:
    """Test that a start reaches a head exactly when its label does."""
    top = 2**10 if quick else 2**12
    same = True
    for q, y in (
        (5, 1),
        (-5, 1),
        (7, 1),
        (-7, 1),
        (-11, 1),
        (13, 1),
        (-17, 1),
        (5, 19),
    ):
        if len(records(q, y)) != 1 or y % 3 == 0:
            same = False
        for x in range(1, top + 1):
            label = records(q, x)[-1][1]
            same &= (y in walk(q, x)) == (label > 0 and y in walk(q, label))
    checker.check('A start reaches a head y exactly when its label reaches y', same)


def main() -> int:
    """Run the finite tests."""
    args = evidence_parser('Check the finite facts behind L14718.').parse_args()
    checker = Checker()
    check_constants(checker)
    table = check_record_sites(checker, args.quick)
    check_covering(checker, args.quick, table)
    check_labels(checker, args.quick)
    check_scaling(checker, args.quick)
    check_predecessors(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
