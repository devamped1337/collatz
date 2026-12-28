"""Test the cut and pair identities of L15691 by exact integer arithmetic.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15691_paired_incoming_parents/evidence/main.py
from the repository root with Python and the repository tools.
Full mode checks paths from 1 through 192 and sample exponents
1 through 5 in a few seconds. Use --quick for smaller ranges.
Finite identities do not test the asymptotic errors or open sign.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from functools import cache
from math import lcm

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Apply T once."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def path(x: int) -> list[int]:
    """List all sites at their first visit, including the start."""
    sites = []
    seen = set()
    while x not in seen:
        if len(seen) >= 256:
            raise ArithmeticError(f'no repeat through 256 sites from {sites[0]}')
        sites.append(x)
        seen.add(x)
        x = step(x)
    return sites


@cache
def trit_bits(j: int) -> int:
    """Return the bit length of 3^(4096j) for the record comparison."""
    return (3 ** (4096 * j)).bit_length()


def rises(h: int, j: int) -> bool:
    """Is the change of D over h steps with j odds strictly positive?"""
    return 4095 * h >= trit_bits(j)


def cuts(checker: Checker, paths: dict[int, list[int]]) -> None:
    """Verify the record and weak suffix independently on each first visit."""
    count = interior = 0
    for x, sites in paths.items():
        h = j = k = 0
        for n, y in enumerate(sites):
            if rises(n - h, j - k):
                h, k = n, j
            odds = 0
            for i in range(h - 1, -1, -1):
                odds += sites[i] % 2
                if not rises(h - i, odds):
                    raise ArithmeticError(f'prefix {x}, {n}, {h}, {i}')
            if odds != k or path(sites[h]).index(y) != n - h:
                raise ArithmeticError(f'cut labels {x}, {n}, {h}')
            odds = 0
            for i in range(h, n):
                odds += sites[i] % 2
                if rises(i + 1 - h, odds):
                    raise ArithmeticError(f'suffix {x}, {n}, {h}, {i}')
            interior += 0 < h < n
            count += 1
            j += y % 2
    checker.check('first maxima and residual first dates', count > interior > 0)
    print(f'{count} first visits, {interior} interior cuts')


def prefix_length(sites: list[int]) -> int:
    """Find the first date breaking the weak barrier, or the list length."""
    j = 0
    for i, y in enumerate(sites[:-1], start=1):
        j += y % 2
        if rises(i, j):
            return i
    return len(sites)


def contacts(checker: Checker, paths: dict[int, list[int]]) -> None:
    """Include the edge entering two when testing the three-pair allowance."""
    sizes = {z: prefix_length(sites) for z, sites in paths.items()}
    peak = kept = last = 0
    for z, left in paths.items():
        for w, right in paths.items():
            right_set = set(right)
            pairs = []
            for u in left:
                y = step(u)
                if y % 3 == 2:
                    v = 2 * y if u % 2 else (2 * y - 1) // 3
                    if v in right_set:
                        pairs.append((u, v))
            peak = max(peak, len(pairs))
            for u, v in pairs:
                if (
                    step(u) <= 2
                    or left.index(u) >= sizes[z]
                    or right.index(v) >= sizes[w]
                ):
                    continue
                r = next(i for i, y in enumerate(left) if y in right_set)
                if r > sizes[z] or r > left.index(u) + 1:
                    raise ArithmeticError(f'first contact {z}, {w}, {u}, {v}')
                last += r == sizes[z]
                kept += 1
                stop = min(r, (z - 1).bit_length())
                j = 0
                offset = 0
                for i, x in enumerate(left[:stop]):
                    if x % 2:
                        offset = 3 * offset + (1 << i)
                        j += 1
                if (left[stop] << stop) - 3**j * z != offset:
                    raise ArithmeticError(f'offset {z}, {stop}')
                if (3 * offset) ** 4096 > (stop * 3**j) ** 4096 << stop:
                    raise ArithmeticError(f'confinement {z}, {stop}')
    checker.check('including the ordinary cycle attains three pairs', peak == 3)
    checker.check('barrier can fail on contact', kept >= last > 0)
    print(f'{kept} admissible cut pairs with child above two, {last} fail at contact')


def products(checker: Checker, paths: dict[int, list[int]], limit: int) -> None:
    """Compare reciprocal products from individual paths and paired rows."""
    samples = {}
    rows = {}
    common = lcm(*range(1, (3 << limit) + 1))
    for b in range(1, limit + 1):
        sample = range((1 << b) + 1, (3 << b) + 1)
        samples[b] = sample
        row = defaultdict(Counter)
        for x in sample:
            for n, u in enumerate(paths[x]):
                row[u][n] += common // x
        rows[b] = row
    cells = nonunits = 0
    for b, left in samples.items():
        for c, right in samples.items():
            direct = Counter()
            for x in left:
                arrivals = {
                    step(u): (u, n) for n, u in enumerate(paths[x]) if step(u) > 2
                }
                for y in right:
                    for m, v in enumerate(paths[y]):
                        if step(v) in arrivals:
                            u, n = arrivals[step(v)]
                            if u != v:
                                direct[u, v, n, m] += (common // x) * (common // y)
            grouped = Counter()
            for j in range(1, max(rows[b]) // 2 + 1):
                even, odd = 6 * j + 4, 2 * j + 1
                for u, v in ((even, odd), (odd, even)):
                    for n, a in rows[b].get(u, {}).items():
                        for m, d in rows[c].get(v, {}).items():
                            grouped[u, v, n, m] = a * d
            if direct != grouped:
                raise ArithmeticError(f'ordered parent and date cells at {b}, {c}')
            cells += len(direct)
            nonunits += sum(u % 3 == 0 or v % 3 == 0 for u, v, _, _ in direct)
    checker.check('ordered products including multiples of three', cells > nonunits > 0)
    print(f'{cells} positive cells, {nonunits} with a parent divisible by three')


def main() -> int:
    """Run the exponent certificate and the three finite comparisons."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    bound = 1 << (110 * 1931)
    checker.check(
        'binary entropy bound', bound * (67**67 * 43**43) ** 2000 > 110 ** (110 * 2000)
    )
    checker.check(
        'image and tail exponents',
        bound > 3 ** (67 * 2000) and (1931 + 68) * 4096 + 2000 < 2000 * 4096,
    )
    size, limit = (48, 3) if args.quick else (192, 5)
    paths = {x: path(x) for x in range(1, size + 1)}
    cuts(checker, paths)
    contacts(checker, paths)
    products(checker, paths, limit)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
