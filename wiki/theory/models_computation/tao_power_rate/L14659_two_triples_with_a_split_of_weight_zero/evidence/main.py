"""Check the two triples whose middle map is never isolated, exactly.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14659_two_triples_with_a_split_of_weight_zero/evidence/main.py
Allow one minute. With --quick the ranges are smaller and the run takes a
few seconds.

The triples are v, 3v+1, 9v+4 and v, 3v+2, 9v+8. All arithmetic uses Python
integers. The program checks:

- for every integer v in a symmetric range, that 3v+1 coalesces at date 1
  with v if v is odd and with 9v+4 if v is even, and that for v != -1 the
  first coalescence of any pair among v, 3v+2, 9v+8 is at date
  nu_2(v+1)+2 and joins 3v+2 to one of the others;
- that the three paths of the second triple from v = -1 stay at -1 with
  counts t, t+1, t+2;
- for every residue modulo 2^m and every date j <= m, that no partition
  isolates the middle map, that the first triple has three classes at date
  0 only, and that the second has three classes at exactly two residues
  modulo 2^j for j >= 1;
- that the sum of the absolute count gap of the outer pair over all
  residues is twice that of the lower pair at every date j <= m, the
  finite form of L(2,4) = 2L(1,1) and L(2,8) = 2L(1,2);
- that v, v+1 | 3v+1, 3v+4 is crossed at date 1 for every parity of v;
- for all triples of maps (a, I) containing (0, 0), with a <= 3 and |I|
  bounded, that every split of the three maps is cut out by a point of Z[1/3]
  in the sense of L14658, so has positive weight, except the split isolating
  the middle map when the triple is F, 3F+1, 9F+4 or F, 3F+2, 9F+8.

The last item is finite evidence for an open question, not a proof of it.
"""

from __future__ import annotations

from itertools import combinations

from tools import Checker, evidence_parser

Map = tuple[int, int]
Point = tuple[int, int]

PHI: tuple[Map, ...] = ((0, 0), (1, 1), (2, 4))
PSI: tuple[Map, ...] = ((0, 0), (1, 2), (2, 8))


def step(x: int) -> int:
    """Apply the shortcut map to any integer."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def paths(family: tuple[Map, ...], v: int, n: int) -> list[list[tuple[int, int]]]:
    """Return the sites and adjusted counts of the maps at dates 0..n."""
    out = []
    for a, i in family:
        x, c = 3**a * v + i, a
        track = [(x, c)]
        for _ in range(n):
            c += x % 2
            x = step(x)
            track.append((x, c))
        out.append(track)
    return out


def valuation(x: int) -> int:
    """Return the 2-adic valuation of a nonzero integer."""
    return (x & -x).bit_length() - 1


def check_integers(chk: Checker, bound: int) -> None:
    """Coalescence dates for every integer v with |v| <= bound."""
    first = True
    second = True
    for v in range(-bound, bound + 1):
        track = paths(PHI, v, 1)
        partner = 0 if v % 2 else 2
        first = first and track[1][1] == track[partner][1]
        if v == -1:
            continue
        date = valuation(v + 1) + 2
        x, y, z = paths(PSI, v, date)
        apart = all(len({x[t], y[t], z[t]}) == 3 for t in range(date))
        second = (
            second and apart and x[date] != z[date] and y[date] in (x[date], z[date])
        )
    chk.check(
        f'3v+1 joins v or 9v+4 at date 1 by the parity of v, |v| <= {bound}', first
    )
    chk.check(
        f'3v+2 is in the first pair to join, at date nu_2(v+1)+2, |v| <= {bound}',
        second,
    )
    fixed = paths(PSI, -1, 50) == [[(-1, t + q) for t in range(51)] for q in range(3)]
    chk.check('from v = -1 the three paths stay at -1 with counts t, t+1, t+2', fixed)


def check_residues(chk: Checker, m: int) -> None:
    """Partitions and gap sums over all residues modulo 2^m."""
    for name, triple in (('v, 3v+1, 9v+4', PHI), ('v, 3v+2, 9v+8', PSI)):
        middle = [0] * (m + 1)
        three = [0] * (m + 1)
        outer = [0] * (m + 1)
        lower = [0] * (m + 1)
        for u in range(2**m):
            for date, (x, y, z) in enumerate(zip(*paths(triple, u, m), strict=True)):
                middle[date] += x == z and x != y
                three[date] += x != y and y != z and x != z
                outer[date] += abs(z[1] - x[1])
                lower[date] += abs(y[1] - x[1])
        chk.check(
            f'{name}: the middle map is never isolated at dates <= {m}', not any(middle)
        )
        expected = [2**m] + [
            0 if triple == PHI else 2 ** (m - j + 1) for j in range(1, m + 1)
        ]
        chk.check(
            f'{name}: the residues with three classes are as stated', three == expected
        )
        chk.check(
            f'{name}: the outer gap sum is twice the lower one at dates <= {m}',
            all(o == 2 * w for o, w in zip(outer, lower, strict=True)),
        )


def check_four(chk: Checker) -> None:
    """The split v, v+1 | 3v+1, 3v+4 is crossed at date 1."""
    family = ((0, 0), (0, 1), (1, 1), (1, 4))
    ok = True
    for v in (0, 1):
        ends = [track[1] for track in paths(family, v, 1)]
        ok = ok and (ends[0] == ends[2] or ends[1] == ends[3])
    chk.check('v, v+1 | 3v+1, 3v+4 is crossed at date 1', ok)


def in_basin(num: int, e: int) -> bool:
    """Decide whether num/3^e reaches 0 under T."""
    while e > 0 and num % 3 == 0:
        num //= 3
        e -= 1
    while e > 0:
        if num % 2:
            e -= 1
            num = (num + 3**e) // 2
        else:
            num //= 2
    return num == 0


def basin_points(top: int) -> list[Point]:
    """Return -sum 2^(t_r)/3^r as (numerator, e) for all dates below top."""
    points = []
    for size in range(1, top + 1):
        for dates in combinations(range(top), size):
            num = -sum(2**d * 3 ** (size - 1 - r) for r, d in enumerate(dates))
            points.append((num, size))
    return points


def splits_by_points(
    family: tuple[Map, ...], points: list[Point], wanted: int
) -> set[int]:
    """Return splits cut out by preimages of basin points, up to a wanted number."""
    full = (1 << len(family)) - 1
    found: set[int] = set()
    for x, e in points:
        for a, i in family:
            # u = (x/3^e - i)/3^a is sent by (a, i) to x/3^e
            num, exp = x - i * 3**e, e + a
            mask = 0
            for q, (b, k) in enumerate(family):
                site = num + k * 3 ** (exp - b)
                mask |= in_basin(site, exp - b) << q
            if mask not in (0, full):
                found.add(mask if mask & 1 else full ^ mask)
                if len(found) == wanted:
                    return found
    return found


def check_triples(chk: Checker, radius: int, top: int) -> None:
    """Every split of a triple in range is positive, except the two known shapes."""
    points = [p for p in basin_points(top) if p[1] >= 3]
    pool = [
        (a, i) for a in range(4) for i in range(-radius, radius + 1) if (a, i) != (0, 0)
    ]
    count = 0
    short = []
    for pair in combinations(pool, 2):
        family = ((0, 0), *pair)
        count += 1
        found = splits_by_points(family, points, 3)
        if len(found) < 3:
            short.append((family, sorted({0b001, 0b011, 0b101} - found)))
    print(f'  triples searched: {count}; missing splits: {short}')
    # the split 0b101 | 0b010 isolates the middle map of each triple
    chk.check(
        'only the two shapes have a split without a point',
        short == expected_short(pool),
    )


def expected_short(pool: list[Map]) -> list[tuple[tuple[Map, ...], list[int]]]:
    """List the triples F, 3F+c, 9F+4c (c = 1, 2) containing (0, 0), in search order."""
    out = []
    for pair in combinations(pool, 2):
        family = ((0, 0), *pair)
        for c in (1, 2):
            for a, i in family:
                middle = (a + 1, 3 * i + c)
                outer = (a + 2, 9 * i + 4 * c)
                if middle in family and outer in family:
                    mask = 0b111 ^ (1 << family.index(middle))
                    out.append((family, [mask if mask & 1 else 0b111 ^ mask]))
    return out


def main() -> int:
    """Run every check."""
    args = evidence_parser(__doc__ or 'Check the two triples.').parse_args()
    chk = Checker()
    check_integers(chk, 2**12 if args.quick else 2**16)
    check_residues(chk, 10 if args.quick else 15)
    check_four(chk)
    check_triples(chk, 8 if args.quick else 120, 11)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
