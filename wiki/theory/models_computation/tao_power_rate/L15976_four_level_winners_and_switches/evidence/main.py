"""Check four-level increments, residues and finite minima using exact arithmetic.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15976_four_level_winners_and_switches/evidence/main.py
from the repository root with Python and the shared tools. The full scan
through 12500000 may take several minutes. Use --quick for a scan through
10000 and checks of the recorded witnesses. No test establishes permanence.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


POTENTIALS = {
    (-6,): (0, Fraction(32768, 243)),
    (-4,): (4, Fraction(8192, 243)),
    (-3,): (6, Fraction(128, 27)),
    (-3, 2): (7, Fraction(4, 3)),
    (-2,): (8, Fraction(256, 27)),
    (-2, 4): (13, Fraction(16, 9)),
    (-1,): (10, Fraction(8, 9)),
    (1,): (14, Fraction(4, 3)),
    (1, 2): (15, Fraction(1)),
    (2,): (5, Fraction(2048, 81)),
    (2, 2): (15, Fraction(1)),
    (2, 4): (10, Fraction(128, 27)),
    (3,): (13, Fraction(16, 9)),
    (3, 2): (14, Fraction(4, 3)),
    (4,): (5, Fraction(2048, 81)),
    (4, 2): (14, Fraction(4, 3)),
    (4, 4): (10, Fraction(128, 27)),
}
MARKS = {tuple(map(int, w)) for w in '122 123 124 222 223 224 323 324 423 424 244'.split()}
MARKS.update({(-2, 4, 3), (-2, 4, 4)})
ORIGINAL = [
    (2, 2, 13),
    (3, 3, 25),
    (4, 6, 37),
    (7, 7, 49),
    (8, 40, 109),
    (41, 41, 145),
    (42, 42, 193),
    (43, 44, 685),
    (45, 45, 913),
    (46, 52, 937),
    (53, 53, 1249),
    (54, 54, 6661),
    (55, 55, 8881),
    (56, 65, 9853),
    (66, 68, 11677),
    (69, 72, 36901),
    (73, 73, 49201),
    (74, 95, 60073),
    (96, 96, 90337),
    (97, 99, 107065),
    (100, 109, 118825),
    (110, 115, 333817),
    (116, 116, 570349),
    (117, 117, 760465),
    (118, 118, 1013953),
    (119, 145, 2298025),
    (146, 146, 3064033),
    (147, 147, 4085377),
    (148, 161, 7436965),
    (162, 167, 7532665),
    (168, 173, 12374185),
]
FILTERED = [
    (2, 2, 13),
    (3, 6, 37),
    (7, 7, 49),
    (8, 40, 109),
    (41, 41, 145),
    (42, 44, 685),
    (45, 45, 913),
    (46, 48, 1081),
    (49, 49, 1441),
    (50, 54, 6661),
    (55, 65, 9853),
    (66, 68, 11677),
    (69, 72, 36901),
    (73, 83, 60169),
    (84, 95, 67753),
    (96, 96, 90337),
    (97, 99, 107065),
    (100, 101, 243901),
    (102, 103, 300025),
    (104, 104, 400033),
    (105, 116, 570349),
    (117, 117, 760465),
    (118, 118, 1013953),
    (119, 145, 2298025),
    (146, 146, 4745017),
    (147, 147, 6326689),
    (148, 161, 7436965),
]


def step(x: int) -> tuple[int, int]:
    z = 3 * x + 1
    g = (z & -z).bit_length() - 1
    return z >> g, g


def parent(z: int) -> tuple[int, int]:
    for b in range(1, 5):
        if (z << b) % 9 in (4, 7):
            return ((z << b) - 1) // 3, b
    raise ValueError(z)


def transitions(checker: Checker) -> None:
    allowed = {
        -6: 1234, -4: 123, -3: 123, -2: 34, -1: 1,
        1: 12, 2: 1234, 3: 12, 4: 1234,
    }
    for v in range(1, 6):
        for x, a in product(range(1, 32, 2), range(1, 1 << v, 2)):
            if a % 3 == 0:
                continue
            y = (3 * x << v) + a
            z, gap = step(y)
            if gap > 4 or (gap >= 3 and y % 3 != 1):
                continue
            if str(gap) not in str(allowed[-min(4, v)]):
                raise ArithmeticError((x, v, a, gap))
            if (v, gap) == (3, 2) and step(z)[1] != 1:
                raise ArithmeticError('gap after switched two')
    additive = [[], []]
    ratios = [[], []]
    seen = set()
    for s, (d, b) in POTENTIALS.items():
        for c in allowed:
            if c > 0 and str(c) not in str(allowed[s[-1]]):
                continue
            word = s + (c,)
            if word == (4, 4, 4) or (s == (-3, 2) and c > 1):
                continue
            t = word[-2:] if word[-2:] in POTENTIALS else (c,)
            new_d, new_b = POTENTIALS[t]
            marked = word in MARKS
            if marked:
                seen.add(word)
                if b < 1:
                    raise ArithmeticError('marked ratio')
            additive[marked].append(2 * c - 3 + d - new_d)
            ratios[marked].append(Fraction(2) ** c * new_b / 3 / (1 if marked else b))
    checker.check('all thirteen words', seen == MARKS and len(seen) == 13)
    checker.check('two additive maxima', list(map(max, additive)) == [0, 10])
    checker.check('two ratio maxima', list(map(max, ratios)) == [1, Fraction(2048, 81)])


def selected(q: int) -> bool:
    g = step(q)[1]
    r = q % 27
    return (
        (r in (1, 10, 13, 22) and g in (2, 3, 4))
        or (r in (4, 16, 19, 25) and g in (3, 4))
        or (r == 7 and g == 4)
    )


def fourth(q: int) -> int:
    return (4 * q - 1) // 9 if q % 27 in (16, 25) else parent(parent(q)[0])[0]


def residues(checker: Checker) -> None:
    counts = [0] * 9
    old = 0
    for q in range(1, 865, 12):
        p, b = parent(q)
        _, a = parent(p)
        g = step(q)[1]
        old += g <= 4
        direct = (a, b, g) in MARKS and ((a, b, g) != (2, 4, 4) or p % 36 == 1)
        x, rem = divmod(p - 1, 12)
        switch = not rem and x % 6 in (1, 5) and (-2, b, g) in MARKS
        if direct and switch or (direct or switch) != selected(q):
            raise ArithmeticError(('residue', q))
        if direct and step(fourth(q)) != (p, a) or switch and fourth(q) != x:
            raise ArithmeticError(('fourth source', q))
        counts[q % 27 // 3] += selected(q)
    checker.check('two direct gaps', old == 63)
    checker.check('classes by trit residue', counts == [7, 3, 1, 7, 7, 3, 3, 7, 3])


def reaches(x: int, n: int, h: int, target: int) -> bool:
    for remaining in reversed(range(n)):
        x, g = step(x)
        h -= g
        if h < remaining:
            return False
    return x == target and h == 0


def winners(y: int, depth: int) -> list[tuple[int, int]]:
    """Use the direct parent and every improving negative increment."""
    z, h = y, 0
    rows = [(z, h)]
    for i in range(1, depth + 1):
        best, b = parent(z)
        delta = b
        saving = 1
        for t in range(1, min(h - i, z.bit_length() - 2) + 1):
            prefix = z >> t
            if prefix % 18 not in (3, 15):
                continue
            gain = (z - (prefix << t)) << b
            if gain > saving and reaches(prefix // 3, i, h - t, y):
                best, delta, saving = prefix // 3, -t, gain
        z, h = best, h + delta
        rows.append((z, h))
    return rows


def triple(q: int, depth: int) -> bool:
    y = q
    for _ in range(depth - 1):
        y = step(y)[0]
        if y == 1:
            return False
    rows = winners(y, depth)
    return (rows[-1][0], rows[-2][0], rows[-3][0]) == (parent(q)[0], q, step(q)[0])


def witness(q: int, d: int, extra: bool) -> bool:
    if q <= 1 or q % 12 != 1 or (extra and not selected(q)):
        return False
    if not triple(q, d):
        return False
    path = {q}
    z = q
    for _ in range(d):
        z = step(z)[0]
        path.add(z)
    if len(path) != d + 1:
        return False
    if not extra:
        return True
    x = fourth(q)
    z = x
    for _ in range(d + 1):
        z = step(z)[0]
    return winners(z, d + 1)[-1][0] == x


def scan(stop: int) -> tuple[list, list]:
    """Reject on shallower losses, then test the first unresolved depth."""
    records = ([], [])
    pending = [2, 2]
    for q in range(13, stop + 1, 12):
        if step(q)[1] > 4:
            continue
        filtered = selected(q)
        first = min(pending) if filtered else pending[0]
        if any(not triple(q, i) for i in (4, 8, 16, 32, 64, 128) if i < first):
            continue
        for which in range(1 + filtered):
            start = pending[which]
            while triple(q, pending[which]):
                pending[which] += 1
            if start < pending[which]:
                records[which].append((start, pending[which] - 1, q))
    return records


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    transitions(checker)
    residues(checker)
    checker.check(
        'switches before two fours',
        winners(1153, 7) == [
            (1153, 0), (1537, 2), (8197, 6), (43717, 10),
            (3643, 8), (19429, 12), (103621, 16), (8635, 14),
        ],
    )
    checker.check('finite upper bounds', all(witness(1 + 54 * 4**(d - 1), d, True) for d in range(2, 18)))
    stop = 10_000 if args.quick else 12_500_000
    scanned = scan(stop)
    for which, rows in enumerate((ORIGINAL, FILTERED)):
        checker.check(
            f'records through {stop}, filter {which}',
            scanned[which] == [row for row in rows if row[2] <= stop],
        )
        checker.check(
            f'distinct and fourth-source checks, filter {which}',
            all(witness(q, d, bool(which)) for _, d, q in rows),
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
