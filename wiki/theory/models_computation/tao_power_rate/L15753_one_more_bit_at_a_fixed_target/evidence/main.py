"""Check finite descent, first arrivals, lifted trees, and target shells.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15753_one_more_bit_at_a_fixed_target/evidence/main.py
from the repository root with Python and the shared tools. Allow a few seconds on an idle machine.
Use --quick for smaller rings. No optimization or asymptotic sign is tested.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Take one shortcut step."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def descent(checker: Checker) -> None:
    """Exclude small sites on every extra cycle."""
    dates = []
    for x in range(2, 65537):
        y = x
        for t in range(1, 136):
            y = step(y)
            if y < x:
                dates.append(t)
                break
        else:
            raise ArithmeticError(f'no descent at {x}')
    checker.check('first drop through 65536', len(dates) == 65535 and max(dates) == 135)


def avoiding_root(z: int, r: int, ell: int) -> int:
    """Continue by the avoidance rule until its suffix repeats."""
    word = []
    y = z
    for _ in range(ell):
        word.append(y % 2)
        y = step(y)
    bits = [*word[:-1], 1 - word[-1]]
    seen = {}
    while True:
        state = tuple(bits[1 - ell :])
        if state in seen:
            period = bits[seen[state] :]
            break
        seen[state] = len(bits)
        bits.append(int([*state, 1] != word))
    bits.extend(period * ((r + 3) // len(period) + 1))
    if any(bits[i : i + ell] == word for i in range(len(bits) - ell + 1)):
        raise ArithmeticError(f'forbidden word at {z}, {ell}')
    if any(sum(bits[i : i + 3]) < 2 for i in range(ell, len(bits) - 2)):
        raise ArithmeticError(f'close zeros at {z}, {ell}')
    modulus = 1 << r
    inverse = pow(3, -1, modulus)
    y = 0
    for bit in reversed(bits[:r]):
        y = ((2 * y - 1) * inverse if bit else 2 * y) % modulus
    root = y
    for bit in bits[:r]:
        if y % 2 != bit:
            raise ArithmeticError(f'wrong lift at {z}, {ell}')
        y = step(y)
    return root


def transfer(g: list[Fraction]) -> list[Fraction]:
    """Evaluate every row with its actual odd coefficient."""
    n = len(g)
    inv = pow(3, -1, n)
    out = []
    for y in range(n):
        p = (2 * y - 1) * inv % n
        even = g[2 * y % n]
        if even or g[p]:
            out.append(even / 2 + Fraction(3 * p + 1, 2 * p) * g[p])
        else:
            out.append(g[p])
    return out


def shell(z: int, r: int, i: int) -> None:
    """Check the propagated support and the change of defect on all rows."""
    n = 1 << r
    start = [Fraction(int((y - z) % (2 << i) == 1 << i)) for y in range(n)]
    f = start
    total = [Fraction(0)] * n
    bound = Fraction(1)
    for d in range(i, 0, -1):
        if any(bool(v) != ((y - z) % (2 << d) == 1 << d) for y, v in enumerate(f)):
            raise ArithmeticError(f'shell support at {z}, {d}')
        total = [a + b for a, b in zip(total, f, strict=True)]
        if z % 2:
            bound *= Fraction(3, 2) + Fraction(1, 2 << d) if z < 1 << d else 2
        else:
            bound /= 2
        f = transfer(f)
        if max(f) > bound:
            raise ArithmeticError(f'shell excess at {z}, {d}')
        z = step(z)
    defect = transfer(total)
    if any(defect[y] - total[y] != f[y] - start[y] for y in range(n)):
        raise ArithmeticError(f'defect at depth {i}')


def path(x: int, z: int) -> list[int] | None:
    """Return the departures before the first hit, or detect a missed cycle."""
    sites = []
    while x != z:
        if x in sites:
            return None
        sites.append(x)
        x = step(x)
    return sites


def compare(z: int, r: int, ell: int) -> tuple[int, int, int, int]:
    """Add early source functions and sum late rows on their entire lifted tree."""
    n = 1 << r
    inv = pow(3, -1, n)
    root = avoiding_root(z, r, ell)
    early = set()
    late = set()
    g = [Fraction(0)] * n
    tree = {z: (root, Fraction(1))}
    for x in range(n // 32 + 1, n // 8 + 1):
        sites = path(x, z)
        if sites is None:
            continue
        if len(sites) <= r - ell:
            early.add(x)
            for t, u in enumerate(sites):
                for v in range(u, n, 1 << (r - t)):
                    g[v] += Fraction(u, x)
            continue
        late.add(x)
        y = root
        w = Fraction(1)
        for j, u in enumerate(reversed(sites), 1):
            y = ((2 * y - 1) * inv if u % 2 else 2 * y) % n
            w *= Fraction(3 if u % 2 else 1, 2)
            old = tree.setdefault(u, (y, w))
            if (y - u) % (1 << min(r, ell - 1 + j)) or old != (y, w):
                raise ArithmeticError(f'incompatible lift at {u}, {y}')
        if y != x:
            raise ArithmeticError(f'lost late source {x}')
    for y, ag in enumerate(transfer(g)):
        if ag + (y in early) - g[y] > 2 * z * int((y - z) % (1 << ell) == 0):
            raise ArithmeticError(f'early transfer at {z}, {ell}, {y}')
    # Only edges before the first visit belong to the tree.
    balance = Counter()
    for u, (y, w) in tree.items():
        balance[y] += w
        for v, a in ((2 * u, 1), ((2 * u - 1) // 3, 3)):
            if v != z and v in tree and step(v) == u and (v % 2 == 1) == (a == 3):
                lift = (2 * y if a == 1 else (2 * y - 1) * inv) % n
                balance[lift] -= w * Fraction(a, 2)
    if any(balance[y] != int(y == root) for y in range(n)):
        raise ArithmeticError(f'uncancelled row at {z}, {ell}')
    return (
        len(early),
        len(late),
        len(tree) - len({y for y, _ in tree.values()}),
        sum(u != z and step(u) in late for u in tree),
    )


def two_octaves(checker: Checker, limit: int) -> None:
    """Compare first-visit counts with two empirical densities at each date."""
    for z in (5, 85):
        full = Counter()
        low = Counter()
        band = Counter()
        for x in range(1, limit + 1):
            sites = path(x, z)
            if sites is not None:
                full[len(sites)] += 1
                if x <= limit // 4:
                    low[len(sites)] += 1
                else:
                    band[len(sites)] += 1
        if not 0 < full.total() < limit or not 0 < low.total() < limit // 4:
            raise ArithmeticError(f'need both visitors and nonvisitors at {z}')
        d = Fraction(full.total(), limit)
        d_low = Fraction(low.total(), limit // 4)
        for h in full:
            a = Fraction(full[h], full.total())
            b = Fraction(low[h], low.total())
            if (4 * d * a - d_low * b) / 3 != Fraction(band[h], 3 * limit // 4):
                raise ArithmeticError(f'cutoff subtraction at {z}, {h}')
        checker.check(f'visitor normalization at {z}', band.total() > 0 and full != low)


def main() -> int:
    """Run exact integer and rational comparisons."""
    args = evidence_parser(__doc__).parse_args()
    r = 8 if args.quick else 10
    checker = Checker()
    descent(checker)
    two_octaves(checker, 1024)
    counts = [0] * 4
    targets = (1, 2, 4, 5, 7, 13, 17, 19, 23, 31)
    shells = 0
    for z in targets:
        for i in range(1, r):
            shell(z, r, i)
            shells += 1
        for ell in range(3, r + 1):
            if z + 1 < 1 << (ell - 1):
                for i, value in enumerate(compare(z, r, ell)):
                    counts[i] += value
    checker.check('all shell depths', shells == (70 if args.quick else 90))
    expected = [71, 561, 174, 475] if args.quick else [120, 3599, 201, 3110]
    checker.check('early, late, coincident, and internal vertices', counts == expected)
    print('early, late, coincident, and internal', counts)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
