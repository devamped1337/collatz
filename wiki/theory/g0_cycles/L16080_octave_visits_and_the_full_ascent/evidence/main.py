"""Check L16080's window counts and ascent identities.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L16080_octave_visits_and_the_full_ascent/evidence/main.py
Use tools and integer arithmetic. Both modes take a few seconds or less.
Check component counts on cyclic level strings and compare actual odd paths
to their shortcut steps. No long nontrivial integer cycle is known to test.
The Subspace Theorem and the asymptotic claims are not checked by this code.
"""

from __future__ import annotations

from itertools import product

from tools import Checker, evidence_parser


def count_windows(length: int, check: Checker) -> int:
    """Compare cyclic test incidences with the bound from low crossings."""
    total = 0
    for row in product(range(4), repeat=length):
        if any(row[i] > row[i - 1] + 1 for i in range(length)):
            continue
        total += 1
        # Level 3 is ordinary, 0 splits components, and 0 or 1 counts low.
        extended = row * 2
        for b in (1, 2, 3):
            tests = [min(extended[i : i + b]) == 3 for i in range(length)]
            if any(z != 3 for z in row):
                runs = sum(z != 3 and row[i - 1] == 3 for i, z in enumerate(row))
                check.check(
                    'ordinary run tails',
                    row.count(3) <= sum(tests) + runs * (b - 1),
                )
            count = 0
            for i in range(length):
                sites = extended[i : i + length - 1]
                inside = hits = 0
                active = False
                for j, z in enumerate(sites):
                    if z == 0:
                        active = False
                    if j + b <= len(sites) and min(sites[j : j + b]) == 3:
                        inside += 1
                        hits += int(not active)
                        active = True
                low = sum(z <= 1 for z in sites)
                check.check('two low sites per return', 2 * (hits - 1) <= low)
                count += inside
            check.check('test incidence', count == sum(tests) * (length - b))
    return total


def ascent(limit: int, check: Checker) -> tuple[int, int]:
    """Compare the two charged subarcs with actual odd and even steps."""
    trials = both = 0
    for start in range(3, limit, 2):
        sites = [start]
        even = []
        for _ in range(16):
            z = sites[-1]
            value = 3 * z + 1
            exponent = (value & -value).bit_length() - 1
            end = value >> exponent
            if end <= start:
                break
            even.append(exponent - 1)
            sites.append(end)
        last = sites.index(max(sites))
        if not last:
            continue
        sites = sites[: last + 1]
        for lower in set(sites) | {z // 2 + 1 for z in sites}:
            upper = 2 * lower
            left = next(i for i, x in enumerate(sites) if x >= lower)
            right = max(i for i, x in enumerate(sites) if x <= upper)
            check.check('two arcs meet in order', left <= right)
            charged = sites[:left] + sites[right + 1 :]
            outside = sum(x < lower or x > upper for x in sites)
            check.check(
                'charged departures and arrivals',
                all(x < lower or x > upper for x in charged)
                and len(charged) <= outside,
            )
            trials += 1
            both += int(left > 0 and right < last)
            top = bottom = 1
            odds = halves = 0
            for a, b in ((0, left), (right, last)):
                value = sites[a]
                count = 0
                for _ in range(a, b):
                    top *= 3 * value + 1
                    bottom *= 2 * value
                    value = (3 * value + 1) // 2
                    odds += 1
                    while value % 2 == 0:
                        value //= 2
                        count += 1
                check.check(
                    'shortcut count on a charged interval',
                    value == sites[b] and count == sum(even[a:b]),
                )
                halves += count
            bottom <<= halves
            check.check(
                'gain including corrections',
                top * start * sites[right] == bottom * sites[left] * sites[-1]
                and 2 * top * start >= bottom * sites[-1],
            )
            check.check(
                'cost of the even steps',
                odds == len(charged) and halves == sum(even[:left] + even[right:last]),
            )
    return trials, both


def main() -> int:
    """Test all short strings on the grid and path starts in each range."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    rows = count_windows(6 if args.quick else 8, check)
    arcs = ascent(512 if args.quick else 8192, check)
    print('Cyclic strings, band tests, tests using both arcs', rows, *arcs)
    coverage = (730, 1229, 457) if args.quick else (6562, 18043, 5697)
    check.check('grid and path coverage', (rows, *arcs) == coverage)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
