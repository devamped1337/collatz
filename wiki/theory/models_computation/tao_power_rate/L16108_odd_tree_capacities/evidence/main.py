"""Check strict paths, first crossings, expanded caps, and unit splitting.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16108_odd_tree_capacities/evidence/main.py
Use integers, fractions, and tools. Allow a few seconds. The finite
trees do not verify the growth estimates or the infinite constructions.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction

from tools import Checker, evidence_parser


def strict_path(x: int) -> list[int]:
    """Read a shortcut trajectory through the last possible strict date."""
    path = [x]
    bound = x**128
    while x != 1 and (1 << len(path)) < bound:
        x = (3 * x + 1 if x % 2 else x) // 2
        path.append(x)
    if x != 1:
        return []
    path.reverse()
    if any(y**128 <= 1 << i for i, y in enumerate(path[1:], 1)):
        return []
    return path


def check_paths(bits: int, check: Checker) -> tuple[int, int]:
    """Compare both stops on strict paths in a complete octave."""
    size = 1 << bits
    paths = []
    cuts = Counter()
    full = Counter()
    depth = Counter()
    crossing = 1 << (bits // 2)
    n = bits // 4
    for x in range(size + 1, 2 * size, 2):
        if x % 3 == 0:
            continue
        path = strict_path(x)
        odds = [y for y in path if y % 2]
        if len(odds) <= n:
            continue
        check.check(f'distinct {x}', len(path) == len(set(path)))
        stop = next(i for i, y in enumerate(path) if y % 2 and y >= crossing)
        cut = path[: stop + 1]
        full.update(cut)
        cuts[cut[-1]] += 1
        depth.update(odds[: n + 1])
        paths.append(cut)
    expected = {9: (170, 6), 13: (2728, 39)}
    check.check(
        'strict paths and crossing sites', (len(paths), len(cuts)) == expected[bits]
    )
    check.check('depth rows', sum(depth.values()) == len(paths) * (n + 1))
    for path in paths:
        check.check(f'one crossing {path[-1]}', sum(y in cuts for y in path) == 1)
    check.check('cut mass', sum(cuts.values()) == full[1])
    for y in full:
        if y in cuts:
            continue
        previous = full[2 * y]
        if y % 3 == 2 and y != 2:
            previous += full[(2 * y - 1) // 3]
        check.check(f'expanded conservation {y}', previous == full[y])

    # Use H(j)=j. The tail from m is (m+1)/2^(m-1).
    scale = min(Fraction(y.bit_length(), y * mass) for y, mass in full.items() if y % 2)
    evens = 0
    for y, mass in full.items():
        if y % 2 == 0:
            evens += 1
            b = y.bit_length()
            m = max(1, b - 1)
            cap = Fraction((m + 1) << (b + 1), (1 << (m - 1)) * y)
            check.check(f'expanded envelope {y}', mass * scale <= cap)
    check.check('inserted even sites', evens > 0)
    return len(paths), len(cuts)


def gaps(y: int) -> list[int]:
    """Read the unit children by actual divisibility."""
    return [g for g in range(2, 14) if (y << g) % 9 in (4, 7)]


def check_splitting(length: int, check: Checker) -> int:
    """Check all six residue cases and all branches of the chosen tree."""
    shares = (49, 32, 14, 9)
    for y in (1, 2, 4, 5, 7, 8):
        for g, maximum, share in zip(gaps(y), (5, 7, 11, 13), shares, strict=True):
            check.check(f'gap {y}, {g}', g <= maximum)
            check.check(f'share {y}, {g}', share**10 * 2 ** (3 * g) < 100**10 * 3**3)
    start = 5
    layer = {start: 1}
    for step in range(1, length + 1):
        children = {}
        total = sum(shares) ** step
        for y, mass in layer.items():
            for g, share in zip(gaps(y), shares, strict=True):
                x = ((y << g) - 1) // 3
                check.check(
                    f'edge {x}', x % 2 == 1 and x % 3 != 0 and 3 * x + 1 == y << g
                )
                check.check(f'growth {x}', 5 * y <= 4 * x < (1 << 14) * y)
                children[x] = mass * share
                check.check(
                    f'path {x}', children[x] ** 10 * x**3 <= total**10 * start**3
                )
        check.check(f'sites {step}', len(children) == 4**step)
        check.check(f'split {step}', sum(children.values()) == total)
        layer = children
    return len(layer)


def main() -> int:
    """Run the two finite problems with the requested coverage."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    bits = 9 if args.quick else 13
    paths, crossings = check_paths(bits, check)
    ends = check_splitting(4 if args.quick else 6, check)
    print(
        'Octave index, strict paths, crossings, split ends',
        bits,
        paths,
        crossings,
        ends,
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
