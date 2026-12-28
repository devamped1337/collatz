"""Check strict arrivals, columns, first visits, and heads on both maps.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/evidence/main.py
Both endpoint tilts use integers and fractions from the standard library.
Check lengths through 9 and starts through 4096 for the cut test, or 6
and 2048 with --quick. Allow a few seconds. No limit is tested.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import product
from math import comb

from tools import Checker, evidence_parser

Tilt = tuple[int, int]


def shortcut(x: int, changed: bool) -> int:
    """Apply the selected forward map."""
    if x % 2 == 0:
        return x // 2
    return (3 * x + (35 if changed and x == 1201 else 1)) // 2


def parents(y: int, changed: bool) -> tuple[int, ...]:
    """List the incoming edges, deleting one odd edge and adding another for F."""
    if changed and y == 1819:
        return 2 * y, 1201
    if y % 3 == 2 and not (changed and y == 1802):
        return 2 * y, (2 * y - 1) // 3
    return (2 * y,)


@cache
def power(x: int, d: int) -> int:
    """Clear the denominator of the tilt in a height comparison."""
    return x**d


def check_rows(check: Checker, changed: bool, tilt: Tilt, depth: int) -> None:
    """Compare forward record lows with the complete strict inverse tree."""
    n, d = tilt
    records = defaultdict(set)
    for x in range(1, (9 << depth) + 1):
        y, count, best = x, 0, power(x, d) + 1
        for step in range(depth + 1):
            value = power(y, d) << (step * n)
            if value < best:
                best = value
                if y <= 9:
                    records[y, step].add((x, count))
            count += y % 2
            y = shortcut(y, changed)

    for v in range(1, 10):
        label = f'{v}, {changed=}, {tilt=}'
        starts = {(v, 0)}
        rows = defaultdict(Fraction)
        classes = defaultdict(Fraction)
        odd = defaultdict(Fraction)
        for step in range(depth + 1):
            check.check(f'strict tree {step} at {label}', records[v, step] == starts)
            for x, k in starts:
                rows[step, k] += Fraction(v, x)
                classes[k, x % 9] += Fraction(v, x)
                if step < depth:
                    classes[k, 2 * x % 9] -= Fraction(v, 2 * x)
            for x, k in records[v, step]:
                if x % 2:
                    odd[k, x % 9] += Fraction(1, x)
            starts = {
                (x, k + x % 2)
                for y, k in starts
                for x in parents(y, changed)
                if power(x, d) > power(v, d) << ((step + 1) * n)
            }

        # Retain the terminal row in the finite sum of the defects.
        defects = {}
        for step in range(depth + 1):
            for k in range(step + 1):
                prior = (rows[step - 1, k] + rows[step - 1, k - 1]) / 2
                defects[step, k] = rows[step, k] - prior
        for i in range(depth + 1):
            total = sum(w for (_, k), w in defects.items() if k <= i)
            last = sum(rows[depth, k] for k in range(i + 1))
            column = sum(rows[j, i] for j in range(depth))
            check.check(f'column {i} at {label}', total == last + column / 2)
            if v % 2:
                check.check(
                    f'odd column {i} mod 9 at {label}',
                    all(classes[i, r] == v * odd[i, r] for r in range(9)),
                )

        # Derivative at zero, comparing coefficients of -ln 2 and ln 3.
        mass = sum(rows[j, k] for j in range(depth) for k in range(j + 1))
        end = sum(rows[depth, k] for k in range(depth + 1))
        count = sum(k * rows[depth, k] for k in range(depth + 1))
        check.check(
            f'duration term at {label}',
            sum(j * w for (j, _), w in defects.items()) == depth * end - mass,
        )
        check.check(
            f'count term at {label}',
            sum(k * w for (_, k), w in defects.items()) == count - mass / 2,
        )


def check_words(check: Checker, depth: int) -> None:
    """Invert every word with at most half ones in each suffix."""
    total = 0
    lower = 2**20
    for reverse in product((0, 1), repeat=depth):
        if any(2 * sum(reverse[:j]) > j for j in range(1, depth + 1)):
            continue
        total += 1
        valid = []
        for y in range(lower, lower + 3 ** sum(reverse)):
            x = y
            for bit in reverse:
                if bit and x % 3 != 2:
                    break
                x = (2 * x - 1) // 3 if bit else 2 * x
            else:
                valid.append((x, y))
        check.check(f'unique class for {reverse}', len(valid) == 1)
        for x, y in valid:
            for j in range(depth, 0, -1):
                check.check(f'strict {reverse} at {j}', x**256 > y**256 << (53 * j))
                x = shortcut(x, True)
            check.check(f'endpoint for {reverse}', x == y)
    check.check('suffix word count', total == comb(depth, depth // 2))
    order = 2 * 3 ** (depth - 1)
    residues = {pow(2, e, 3**depth) for e in range(order)}
    check.check('unit classes', len(residues) == order)
    print('Inverse words and unit classes', total, len(residues))


@cache
def head(x: int, changed: bool, tilt: Tilt) -> bool:
    """Check the defining weak inequalities until the tilt alone suffices."""
    n, d = tilt
    y = x
    for step in range(1, d * x.bit_length() // n + 1):
        y = shortcut(y, changed)
        if power(y, d) << (step * n) < power(x, d):
            return False
    return True


def cut(x: int, changed: bool, tilt: Tilt) -> tuple[int, int, int]:
    """Find the first absolute minimum on the entire shortcut path."""
    n, d = tilt
    best = power(x, d)
    mark = 0, 0, x
    step = count = 0
    while 1 << (step * n) < best:
        count += x % 2
        step += 1
        x = shortcut(x, changed)
        value = power(x, d) << (step * n)
        if value < best:
            best = value
            mark = step, count, x
    return mark


@cache
def odd_path(x: int, changed: bool) -> tuple[int, ...]:
    """Follow odd returns directly up to the first repeated odd site."""
    sites = {}
    while x not in sites:
        if len(sites) == 1024:
            raise RuntimeError('No repeat within the tested odd horizon')
        sites[x] = None
        y = 3 * x + (35 if changed and x == 1201 else 1)
        x = y // (y & -y)
    return tuple(sites)


def check_heads(check: Checker, changed: bool, tilt: Tilt, upper: int) -> None:
    """Compare first-visit dates with suffix dates and test incoming gaps."""
    count = longest = 0
    n, d = tilt
    for x in range(1, upper + 1, 2):
        label = f'{x}, {changed=}, {tilt=}'
        _, i, v = cut(x, changed, tilt)
        direct = {
            y: j for j, y in enumerate(odd_path(x, changed)) if head(y, changed, tilt)
        }
        via_cut = {
            y: i + j
            for j, y in enumerate(odd_path(v, changed))
            if head(y, changed, tilt)
        }
        check.check(
            f'first head at {label}', next(iter(direct.items()), None) == (v, i)
        )
        check.check(f'first visits at {label}', direct == via_cut)
        if x == 1201 and tilt == (1, 16):
            check.check('changed cut at 1201', (v == 1201) == changed)
        if i:
            continue
        count += 1
        y = shortcut(v, changed)
        length, gap, z = cut(y, changed, tilt)
        longest = max(longest, length + 1)
        check.check(
            f'incoming gap at {label}',
            z % 3 != 0
            and head(z, changed, tilt)
            and gap <= length
            and power(v, d) <= power(z, d) << ((length + 1) * n)
            and power(y, d) <= power(3 * z, d) << (length * n),
        )
    check.check('nontrivial gap tested', longest > 1)
    print('Changed, tilt, heads, longest gap', changed, tilt, count, longest)


def main() -> int:
    """Run exact finite checks at the two endpoint tilts."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    depth, upper = (6, 2048) if args.quick else (9, 4096)
    print('Depth and cut limit', depth, upper)
    check.check('tilt margin', 3**128 < 2**203)
    check_words(check, depth)
    for changed in (False, True):
        incoming = {(y, x) for y in range(1, 1820) for x in parents(y, changed)}
        direct = {(shortcut(x, changed), x) for x in range(1, 3639)}
        check.check(
            'parent changes', incoming == {(y, x) for y, x in direct if y <= 1819}
        )
        for tilt in ((1, 16), (53, 256)):
            check_rows(check, changed, tilt, depth)
            check_heads(check, changed, tilt, upper)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
