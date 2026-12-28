"""Check the record cut, inverse alternatives, and entropy margin for L16105.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16105_local_law_at_a_moving_entrance/evidence/main.py
from the repository root. Python integers, fractions, and tools. Compare
entrances by 32 through 64R with R=512, or by 16 at R=256 with --quick.
Test inverse branches at depths 8 through 16 (quick 10). A few seconds.
Finite checks only, without the residue, image, or asymptotic estimates.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Return one shortcut step."""
    return (3 * x + 1 if x % 2 else x) // 2


def check_cuts(check: Checker, limit: int, height: int) -> tuple[int, int]:
    """Compare the two extremum dates and verify affine bounds on each hit."""
    arrivals = 0
    nonempty = 0
    for start in range(height + 1, 64 * height + 1):
        path = [start]
        counts = [0]
        while path[-1] > height and len(path) <= limit:
            counts.append(counts[-1] + path[-1] % 2)
            path.append(step(path[-1]))
        if path[-1] > height:
            continue
        arrivals += 1
        y = path[-1]
        # Maximize 16 D with a=1/16 by comparing powers.
        cut = 0
        for i in range(1, len(path) - 1):
            if 1 << (15 * (i - cut)) > 3 ** (16 * (counts[i] - counts[cut])):
                cut = i
        r = len(path) - cut - 2
        nonempty += r > 0
        q = counts[-1] - counts[cut]
        z = path[cut]
        check.check(
            f'cut {start}',
            path[-2] == 2 * y
            and all(v > z for v in path[:cut])
            and 0 <= 3 * ((2 * y << r) - 3**q * z) <= 2 * r << r,
        )
        # Independently minimize the reversed word from the penultimate site.
        odds = best = minimum = 0
        for i, v in enumerate(reversed(path[:-2]), 1):
            odds += v % 2
            if 1 << (15 * (i - minimum)) < 3 ** (16 * (odds - best)):
                minimum, best = i, odds
        check.check(f'reversal {start}', (minimum, best) == (r, q))
    check.check('both types of cut', 0 < nonempty < arrivals)
    return arrivals, nonempty


def alternatives(y: int, length: int) -> list[tuple[int, int]] | None:
    """Collect side branches of an admissible inverse path."""
    v = y
    power = 1
    branches = []
    for i in range(1, length + 1):
        if 3 * power * 4 <= 1 << i:
            if v % 3 != 2:
                return None
            power *= 3
            branches.append((2 * v, i))
            v = (2 * v - 1) // 3
        else:
            v *= 2
    return branches


def check_roots(check: Checker, length: int) -> int:
    """Check the root class and replay all selected alternatives."""
    height = 128 << length
    modulus = 1
    while modulus * 12 <= 1 << length:
        modulus *= 3
    legal = [y for y in range(1, modulus + 1) if alternatives(y, length) is not None]
    check.check(f'one root class {length}', len(legal) == 1)
    if len(legal) != 1:
        return 0
    count = 0
    for y in range(height - (height - legal[0]) % modulus, 3 * height // 4, -modulus):
        branches = alternatives(y, length)
        check.check(f'lift {y}', branches is not None)
        if branches is None:
            continue
        sites = {z for z, _ in branches}
        check.check(f'branch count {y}', 3 ** len(sites) == modulus)
        for z, i in branches:
            count += 1
            x = z
            valid = z % 3 != 0 and z <= 24 * height
            for j in range(i):
                valid &= x > height and (j == 0 or x not in sites)
                x = step(x)
            check.check(f'first entry {y} {i}', valid and x == y)
    check.check(f'nonempty {length}', count > 0)
    return count


def logarithm(x: int | Fraction) -> tuple[Fraction, Fraction]:
    """Enclose the natural logarithm using the odd series."""
    u = Fraction(x - 1, x + 1)
    value = sum(2 * u**i / i for i in range(1, 62, 2))
    error = 2 * abs(u) ** 63 / (1 - u * u)
    return value - error, value + error


def main() -> int:
    """Check the entropy margin and run both finite path tests."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    low, _ = logarithm(2)
    p = Fraction(630929, 1000000)
    check.check('lower count fraction', Fraction(1, 2) < p < low / logarithm(3)[1])
    entropy = p * logarithm(1 / p)[1] + (1 - p) * logarithm(1 / (1 - p))[1]
    check.check('entropy upper bound', entropy < Fraction(94999, 100000) * low)
    counts = check_cuts(check, 16, 256) if args.quick else check_cuts(check, 32, 512)
    branches = sum(check_roots(check, i) for i in range(8, 11 if args.quick else 17))
    print('Arrivals, nonempty suffixes, and alternative paths', *counts, branches)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
