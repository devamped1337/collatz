"""Check the finite part of L15354 with integers and exact fractions.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L15354_forced_gaps_in_shortest_arrivals/evidence/main.py

Both modes check the prefix exclusions, price cutoffs, residual labels and
terminal lifts. The search for successful paths covers q below 2^22, or
2^12 with --quick. Allow a few minutes for full and seconds for quick.
Uses Python and tools. The search does not test shortest arrivals.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import groupby
from math import isqrt
from operator import itemgetter

from tools import Checker, evidence_parser

HEAD = (1, 1, 1, 2, 1, 1, 1, 2, 2, 1, 3)
LAP = (1, 1, 1, 1, 3, 1, 1, 2, 2, 1, 3)
RHO = Fraction(2**17, 3**11)
LIMIT = Fraction(81, 20)


def valuation(x: int) -> int:
    """Count factors of two in a nonzero integer."""
    if not x:
        raise ArithmeticError('zero numerator')
    return (x & -x).bit_length() - 1


def prefix(check: Checker) -> None:
    """Enumerate the small nonsquares and follow their positive orbits."""
    squares = {x * x % 23 for x in range(23)}
    labels = [x for x in range(1, 38, 2) if x % 23 not in squares]
    check.check('squares', {2, 3} <= squares and 14 not in squares)
    check.check('possible labels', labels == [5, 7, 11, 15, 17, 19, 21, 33, 37])
    sites = set()
    for x in labels:
        while x not in sites and x <= 103:
            sites.add(x)
            x = 3 * x + 23
            x >>= valuation(x)
        check.check('bounded orbit', x in sites)
    check.check('no changed cut', 79 not in sites and max(sites) == 103)


def cutoffs(check: Checker) -> None:
    """Bound the product at all 41 indices and check both fourth powers."""
    values = [Fraction(1)]
    for p in range(40):
        value = values[-1] * RHO
        for s in range(11 * p, 11 * (p + 1)):
            site = 67 + 2 * s
            value /= 1 - Fraction(19, 3 * site)
        values.append(value)
    check.check('maximum at eight', values.index(max(values)) == 8)
    check.check('uniform bound', max(values) < Fraction(25, 4))
    check.check('bound at forty', values[40] < Fraction(1, 32))
    first = 3 * (67 + 2 * 440)
    check.check('tail ratio', RHO * Fraction(first, first - 19) ** 11 < 1)
    for a, bound in ((10001, Fraction(25, 4)), (67, Fraction(1, 32))):
        check.check(
            f'price cutoff at {a}',
            (3 * a) ** 4 > (115 * bound * LIMIT) ** 4 * (a + 19),
        )


def prices(check: Checker) -> None:
    """Find first visits through 429 gaps and compare squared prices."""
    for a in range(1, 67, 2):
        if a % 3 == 0:
            continue
        x = a
        for _ in range(50):
            if x <= 0 or x in (19, 115):
                break
            x = 3 * x - 19
            x >>= valuation(x)
        check.check(f'small label {a}', x <= 0 or x == 19)

    hits = []
    for a in range(67, 10001, 2):
        if a % 3 == 0:
            continue
        x = a
        steps = []
        seen = set()
        while x != 115 and x > 0 and x not in seen and len(steps) < 429:
            seen.add(x)
            x = 3 * x - 19
            steps.append(valuation(x))
            x >>= steps[-1]
        if x != 115:
            continue
        j = len(steps)
        p = (j + 10) // 11
        total = sum(steps)
        ratio = Fraction(2**total, 3**j)
        product = Fraction(a, 115)
        for site in seen:
            product *= 1 - Fraction(19, 3 * site)
        if ratio != product:
            raise ArithmeticError(f'product at {a}')
        if a % 3 == 1:
            square = Fraction(64)
        elif (a + 19) % 4:
            square = Fraction(144)
        else:
            square = 9 * Fraction(3, 4) ** valuation(a + 19)
        hits.append((square * (ratio / RHO**p) ** 2, a, j, total, p, tuple(steps)))
    hits.sort()
    check.check('first visits', len(hits) == 417)
    check.check('winner', hits[0] == (16, 67, 11, 16, 1, HEAD))
    second = Fraction(282429536481, 17179869184)
    check.check('second price', hits[1][:5] == (second, 185, 12, 19, 2))
    check.check('separation', second > LIMIT**2 and 4 / RHO > LIMIT)
    check.check(
        'exit interval',
        (4 * Fraction(485, 1000)) ** 2
        < Fraction(243, 64)
        < (LIMIT * Fraction(483, 1000)) ** 2,
    )


def terminal(check: Checker, word: tuple[int, ...], offset: int, b: int) -> None:
    """Lift a label word to a positive terminal and invert actual gaps."""
    modulus = 3 ** (len(word) + 1)
    z = (-b * pow(offset, -1, modulus)) % modulus
    if z % 2 == 0:
        z += modulus
    previous = 0
    flags = []
    for gap in reversed(word):
        nominal = 1 if z % 3 == 2 else 2
        if previous == nominal == 2:
            flags.append('22')
        elif ((z << nominal) - 1) % 9 == 0:
            flags.append('N')
        else:
            flags.append('')
        z, remainder = divmod((z << gap) - 1, 3)
        if remainder or z <= 0 or z % 6 not in (1, 5):
            raise ArithmeticError('illegal inverse')
        previous = gap
    if offset == 19:
        check.check(
            'winning branch', z % 3 == 2 and flags.count('22') >= len(word) // 11
        )
    else:
        check.check('two forced stops', flags[2:5] == ['N', '', '22'])
        check.check('large gap', word[-1] >= 7 and word[-1] % 2 == 1)


def cycles(check: Checker) -> None:
    """Check the small label cycle and four different large gaps."""
    x = 115
    for gap in LAP:
        x = 3 * x - 19
        if valuation(x) != gap:
            raise ArithmeticError('incorrect lap')
        x >>= gap
    check.check('label period', x == 115 and sum(LAP) == 17)
    for n in (1, 2, 5):
        terminal(check, HEAD + LAP * (n - 1), 19, 115)

    for gap in (7, 9, 17, 41):
        word = (1,) * (2 * gap) + (2, 2, 3, 1, gap)
        offset = 3 ** len(word) - 2 ** sum(word)
        b = sum(3 ** (len(word) - i - 1) << sum(word[:i]) for i in range(len(word)))
        x = b
        for f in word:
            x = 3 * x - offset
            if x <= 0 or valuation(x) != f:
                raise ArithmeticError('positive label cycle')
            x >>= f
        check.check(f'cycle for {gap}', x == b and offset > 0 and offset % 6 == 1)
        terminal(check, word, offset, b)


def odd_return(x: int) -> int:
    """Take one positive odd return."""
    x = 3 * x + 1
    return x >> valuation(x)


def square(x: int) -> int:
    """Evaluate the squared score of a unit."""
    if x == 1:
        return 0
    if x % 3 == 2:
        return (8 * x) ** 2
    if x % 4 == 3:
        return (12 * x) ** 2
    j = valuation(x - 1)
    return 3 ** (j + 2) * ((x - 1) >> j) ** 2


def sublevel(bound: int) -> list[tuple[int, int]]:
    """Include every unit with V at most 9(bound-1)/4, even beyond bound."""
    cap = (9 * (bound - 1)) ** 2 // 16
    rows = [(0, 1)]
    for start, step, factor in ((5, 6, 8), (7, 12, 12)):
        rows.extend(
            ((factor * x) ** 2, x) for x in range(start, isqrt(cap) // factor + 1, step)
        )

    # Write x = 1 + 3 * 2^j * t with t odd and j >= 2.
    stride, weight = 12, 729
    while weight <= cap:
        rows.extend(
            (weight * t * t, 1 + stride * t)
            for t in range(1, isqrt(cap // weight) + 1, 2)
        )
        stride *= 2
        weight *= 3
    rows.sort()
    return rows


def succeeds(z: int, depth: int, threshold: int, budget: int) -> bool:
    """Search the first two legal gaps at each site, including voluntary moves."""
    stack = [(z, 0, depth, budget)]
    while stack:
        x, previous, left, spare = stack.pop()
        if square(x) < threshold:
            return True
        if not left:
            continue
        nominal = 1 if x % 3 == 2 else 2
        # Exactly two of these three gaps give unit predecessors.
        for gap in (nominal + 4, nominal + 2, nominal):
            cost = int(gap != nominal or previous == nominal == 2)
            if cost <= spare and (x << gap) % 9 in (4, 7):
                stack.append((((x << gap) - 1) // 3, gap, left - 1, spare - cost))
    return False


def census(bound: int) -> tuple[int, int, int, int]:
    """Find first losing radii before testing the two restricted searches."""
    first: dict[int, int] = {}
    total = clean = extra = largest = 0
    for score, tied in groupby(sublevel(bound), key=itemgetter(0)):
        # Query every candidate before inserting any path of this score.
        group = [x for _, x in tied]
        for q in group:
            if q >= bound or q % 36 not in (13, 25):
                continue
            total += 1
            z = q
            for r in range(257):
                if first.get(z, 513) <= 2 * r:
                    break
                z = odd_return(z)
            else:
                raise ArithmeticError(f'no loss through radius 256 at {q}')
            largest = max(largest, r)
            if succeeds(z, 2 * r, score, 0):
                clean += 1
            elif succeeds(z, 2 * r, score, 2):
                extra += 1

        for x in group:
            for i in range(513):
                # An earlier visit also dominates on the entire common suffix.
                if first.get(x, 513) <= i:
                    break
                first[x] = i
                x = odd_return(x)
    return total, clean, extra, largest


def main() -> int:
    """Keep the proof checks in both modes and vary only the census bound."""
    args = evidence_parser(__doc__ or 'Check L15354.').parse_args()
    check = Checker()
    prefix(check)
    cutoffs(check)
    prices(check)
    cycles(check)
    bits = 12 if args.quick else 22
    expected = (228, 204, 23, 53) if args.quick else (233017, 211269, 20760, 143)
    result = census(1 << bits)
    check.check(
        f'candidates, clean, additional, max radius below 2^{bits}',
        result == expected,
        str(result),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
