"""Check signed rational laps, repeated gap lists and numerical bounds for L15572.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L15572_repeated_factors_after_unit_displacements/evidence/main.py

Allow a few seconds with Python integers, fractions and tools. Both modes
test all admissible words for a small range with B=2 and larger examples
of each family. The asymptotic guarantees are on paper.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import pairwise
from math import comb, gcd, isqrt

from tools import Checker, evidence_parser, v2


def gaps(positions: list[int]) -> tuple[int, ...]:
    """Return the gaps including the one ending at the total."""
    return tuple(b - a for a, b in pairwise(positions))


def lap(word: tuple[int, ...]) -> tuple[list[int], int]:
    """Recover the reduced numerator at every odd site of a primitive word."""
    scale = 1
    offset = 0
    for gap in word:
        offset = 3 * offset + scale
        scale <<= gap
    delta = scale - 3 ** len(word)
    common = gcd(offset, delta)
    q = abs(delta) // common
    x = (1 if delta > 0 else -1) * (offset // common)
    sites = []
    for gap in word:
        sites.append(x)
        y = 3 * x + q
        if not y or v2(abs(y)) != gap:
            raise ArithmeticError('wrong gap')
        x = y >> gap
    if x != sites[0] or len(set(sites)) != len(word):
        raise ArithmeticError('wrong period')
    return sites, q


def inspect(
    base: list[int], actual: list[int], block: int, moved: set[int], lengths: range
) -> tuple[int, int, int]:
    """Check the encoding, incidences and binary divisibility for every repeated list."""
    p, total = len(actual) - 1, actual[-1]
    word = gaps(actual)
    if min(word) < 1 or any(
        actual[j] - base[j] != (j in moved) for j in range(block, p + 1)
    ):
        raise ArithmeticError('invalid displacement')
    sites, q = lap(word)
    errors = [p * a - j * total for j, a in enumerate(actual)]
    width = max(errors[: block + 1]) - min(errors[: block + 1])
    if width > (total - p) * block + p or max(errors) - min(errors) > width + 2 * p:
        raise ArithmeticError('discrepancy')
    original = gaps(base)
    forced = repeats = 0
    for k in lengths:
        n = p - block - k
        first = {}
        patterns = {}
        count = 0
        for i in range(block, p - k):
            offsets = tuple(a for a in range(k + 1) if i + a in moved)
            count += len(offsets)
            profile = original[i : i + k]
            factor = word[i : i + k]
            by_offset = patterns.setdefault(profile, {})
            if by_offset.setdefault(offsets, factor) != factor:
                raise ArithmeticError('encoding')
            j = first.setdefault(factor, i)
            if j != i:
                length = actual[i + k] - actual[i]
                if length < k * total // p - 1 or v2(abs(sites[i] - sites[j])) < length:
                    raise ArithmeticError('binary separation')
        if len(patterns) > k + 1 or count > (k + 1) * len(moved):
            raise ArithmeticError('incidences')
        if len(first) < n:
            repeats += 1
            # Round log(q^6 u^31) down to certify the strict inequality in (1).
            loss = (k * total // p - 56) * p - width
            u = p // gcd(p, total)
            if ((q**6 * u**31).bit_length() - 1) * p <= 6 * loss:
                raise ArithmeticError('denominator')
        bound = 0
        capacity = 0
        for r in range(k + 2):
            capacity += (k + 1) * comb(k + 1, r)
            bound += capacity
            if (r + 1) * n - (k + 1) * len(moved) > bound:
                if len(first) == n:
                    raise ArithmeticError('forced repeat')
                forced += 1
    return (1 if sites[0] > 0 else -1), forced, repeats


def ceiling(p: int, total: int) -> list[int]:
    """Compute the balanced positions including both endpoints."""
    return [(j * total + p - 1) // p for j in range(p + 1)]


def coverage(p: int, block: int, moved: set[int]) -> None:
    """Compare the spacing criterion with every window, including both boundaries."""
    points = sorted(moved)
    for k in range(1, p - block):
        least = min(sum(i <= j <= i + k for j in moved) for i in range(block, p - k))
        for h in range(1, k + 2):
            covered = (
                len(points) >= h
                and points[h - 1] <= block + k
                and points[-h] >= p - 1 - k
                and all(b - a <= k + 1 for a, b in zip(points, points[h:]))
            )
            if covered != (least >= h):
                raise ArithmeticError('coverage criterion')
            if covered and (len(points) - h) * (k + 1) < h * (
                p - block - 2 * k + h - 2
            ):
                raise ArithmeticError('coverage bound')


def exhaustive(limit: int) -> tuple[int, int, int]:
    """Enumerate every interior position and every legal tail with a two-gap block."""
    tested = 0
    triggered = {-1: 0, 1: 0}
    for p in range(5, limit + 1):
        for total in range(p + 1, 2 * p):
            base = ceiling(p, total)
            for mask in range(1 << (p - 3)):
                moved = {j for j in range(3, p) if mask & (1 << (j - 3))}
                coverage(p, 2, moved)
                actual = [a + (j in moved) for j, a in enumerate(base)]
                for first in range(1, base[2]):
                    actual[1] = first
                    word = gaps(actual)
                    if min(word) == 0 or any(
                        word == word[j:] + word[:j] for j in range(1, p) if p % j == 0
                    ):
                        continue
                    sign, forced, _ = inspect(base, actual, 2, moved, range(1, p - 2))
                    tested += 1
                    triggered[sign] += forced
    return tested, triggered[-1], triggered[1]


def examples(p: int, sign: int) -> int:
    """Check the full displacement allowance, triples and each permitted modulus."""
    total = (3**p).bit_length() - (sign < 0)
    base = ceiling(p, total)
    twos = [j for j, g in enumerate(gaps(base)) if g == 2]
    block = (((2 * p) ** 97).bit_length() - 1) // 10
    k = ((2 * p) ** 7).bit_length() - 1
    moved = set([j for j in twos if j > block][: p // 50])
    actual = [a + (j in moved) for j, a in enumerate(base)]
    for j in range(1, block):
        actual[j] = base[block] - block + j
    s, _, repeated = inspect(base, actual, block, moved, range(k, k + 1))
    if s != sign or len(moved) != p // 50 or not repeated:
        raise ArithmeticError('logarithmic block')

    block = isqrt(p)
    k = 37 * block // 100
    ends = []
    for j in twos:
        if j >= block + 3 and (not ends or j >= ends[-1] + 4):
            ends.append(j)
    size = 504995 * block // 100000
    triples = {j - a for j in ends[:size] for a in range(3)}
    if len(triples) != 3 * size:
        raise ArithmeticError('triple count')
    lifted = gaps([a + (j in triples) for j, a in enumerate(base)])
    hits = [sum(i <= j <= i + k + 2 for j in ends[:size]) for i in range(block, p - k)]
    if sum(hits) > (k + 3) * size:
        raise ArithmeticError('triple incidence')
    for count, bound in ((0, k + 1), (1, (k + 1) * (k + 3))):
        factors = {lifted[i : i + k] for i, h in enumerate(hits, block) if h == count}
        if len(factors) > bound:
            raise ArithmeticError('triple lists')
    cases = [triples]
    for m in range(1, 15):
        modulus = block // m
        moved = {j for j in twos if j > block and j % modulus == 0}
        cases.append(moved)
        q, r = divmod(k + 1, modulus)
        actual = [a + (j in moved) for j, a in enumerate(base)]
        word = gaps(actual)
        lists = {word[i : i + k] for i in range(block, p - k)}
        if len(lists) > (k + 1) * 2**q * (modulus + r):
            raise ArithmeticError('residue class count')
    for moved in cases:
        actual = [a + (j in moved) for j, a in enumerate(base)]
        s, _, repeated = inspect(base, actual, block, moved, range(k, k + 1))
        if s != sign or not repeated:
            raise ArithmeticError('square root block')
    return 1 + len(cases)


def clustered(p: int, lengths: list[int], step: int, k: int) -> tuple[int, int, int]:
    """Place intervals after a sorted block and recover a repeated binary factor."""
    block = isqrt(p)
    base = ceiling(p, (3**p).bit_length())
    original = gaps(base)
    moved = set()
    cursor = block + 1
    for i, length in enumerate(lengths):
        start = max(cursor, block + 1 + i * step)
        while original[start + length - 1] != 2:
            start += 1
        moved.update(range(start, start + length))
        cursor = start + length + 1
    if len(moved) != sum(lengths):
        raise ArithmeticError('interval count')
    return sorted_block(base, moved, k)


def sorted_block(base: list[int], moved: set[int], k: int) -> tuple[int, int, int]:
    """Compute displacement count, denominator bits and first repeat length."""
    actual = [a + (j in moved) for j, a in enumerate(base)]
    p, block = len(base) - 1, isqrt(len(base) - 1)
    ones = 2 * block - base[block]
    for j in range(1, block):
        actual[j] = j + max(0, j - ones)
    sign, _, repeated = inspect(base, actual, block, moved, range(k, k + 1))
    if sign < 0 or not repeated:
        raise ArithmeticError('clustered repeat')
    word = gaps(actual)
    _, q = lap(word)
    seen = set()
    for i in range(block, p - k):
        factor = word[i : i + k]
        if factor in seen:
            return len(moved), q.bit_length(), sum(factor)
        seen.add(factor)
    raise ArithmeticError('missing repeated list')


def comb_example(m: int, length: int, k: int) -> tuple[int, int, int]:
    """Use separated intervals with starts in one residue class."""
    p, block = (2500, 50) if m == 10 else (3600, 60)
    modulus = block // m
    base = ceiling(p, (3**p).bit_length())
    original = gaps(base)
    starts = [
        j
        for j in range(block + 1, p - length)
        if j % modulus == 2 and original[j + length - 1] == 2
    ]
    moved = {j + a for j in starts for a in range(length)}
    actual = [a + (j in moved) for j, a in enumerate(base)]
    if not starts or length >= modulus:
        raise ArithmeticError('comb spacing')
    word = gaps(actual)
    factors = {}
    for i in range(block, p - k):
        factors.setdefault(original[i : i + k], set()).add(word[i : i + k])
    for profile, lists in factors.items():
        slots = [0] * modulus
        for j in range(k + length):
            if j >= k or profile[j] == 2:
                slots[j % modulus] += 1
        if len(lists) > sum(2**a for a in slots) or max(slots) > 6:
            raise ArithmeticError('comb slots')
    return sorted_block(base, moved, k)


def main() -> int:
    """Check the constants and both signs in each family."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    checker.check('entropy', 50**350 < 2**50 * 49**343)
    slope = Fraction(8, 5)
    gain = 7 * slope - Fraction(97, 10) * (slope - 1) - Fraction(31, 6)
    checker.check('logarithmic gain', gain == Fraction(16, 75))
    upper = 1 - Fraction(6956, 11025)
    checker.check('log bounds', 3**6956 < 2**11025 and 3**63 < 2**100)
    checker.check(
        'one shape',
        2 / upper - upper == Fraction(226544489, 44860725) > Fraction(504995, 100000),
    )
    maxima = [Fraction(0)] * 6
    for m in range(1, 15):
        b, e = divmod(37 * m, 100)
        maxima[b] = max(maxima[b], Fraction(37 * 2**b * (100 + e), 10000 * m))
    expected = [
        (5069, 10000),
        (1369, 5000),
        (1813, 5000),
        (629, 1250),
        (6697, 8125),
        (4366, 4375),
    ]
    checker.check(
        'six group maxima',
        maxima == [Fraction(a, b) for a, b in expected] and max(maxima) < 1,
    )
    theta = Fraction(37, 100)
    checker.check(
        'separated ends',
        2 - Fraction(26, 5) * upper > (Fraction(11025, 6956) - 1) * upper**2,
    )
    checker.check(
        'six slots',
        16 * theta < 6 and theta / 15 + Fraction(63, 6) * (slope - 1) * theta**2 < 1,
    )
    checker.check('four', clustered(1600, [4] * 196, 7, 15) == (784, 2528, 24))
    checker.check('five', clustered(1600, [5] * 196, 7, 15) == (980, 2532, 24))
    checker.check('full count', clustered(1600, [4] * 208, 0, 15)[0] == 832)
    checker.check('mixed', clustered(1600, [5] * 7 + [4] * 33, 0, 15)[0] == 167)
    checker.check('comb of triples', comb_example(10, 3, 19) == (861, 3962, 29))
    for m in (15, 16):
        checker.check(f'comb m={m}', comb_example(m, 2, 16)[0] > 0)
    counts = exhaustive(8 if args.quick else 10)
    target = (270, 39, 64) if args.quick else (1248, 272, 761)
    checker.check(f'words and triggered tests by sign {counts}', counts == target)
    p = 1009 if args.quick else 2003
    for sign in (-1, 1):
        checker.check(f'{p} gaps, sign {sign}', examples(p, sign) == 16)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
