"""Check the level count and the cycle tests of L16081.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L16081_weighted_cycle_windows/evidence/main.py
Use the repository checker with integers and exact fractions. Allow a few
seconds. Both modes check the weighted table and all count pairs through
10^13. Reduce the small path tests with --quick. There is no known
nontrivial positive integer cycle on which to check a full lap.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import ceil, comb, gcd

from tools import Checker, evidence_parser

X = 2**71
LIMIT = 10**13
R = 41
M = 128
TARGETS = tuple(range(23 * M, 25 * M + 1, M // 8))
SCALE = 2**192
CEILINGS = [
    8_980_810_648_611,
    6_954_820_373_095,
    5_369_741_382_777,
    4_133_137_342_628,
    3_171_203_992_171,
    2_425_194_646_029,
    1_848_434_228_706,
    1_403_949_958_991,
    1_062_543_814_628,
    801_196_632_678,
    601_840_310_870,
    450_325_517_395,
    335_595_313_245,
    249_057_769_749,
    184_045_381_514,
    135_401_260_724,
    99_160_942_296,
]


def logs(base: int) -> tuple[int, int]:
    """Enclose SCALE times ln(base), base two or three."""
    low = sum(
        2 * SCALE * (base - 1) ** j // (j * (base + 1) ** j) for j in range(1, 193, 2)
    )
    return low, low + 97


def denominators(check: Checker) -> list[int]:
    """Certify each needed continued fraction digit of log2(3)."""
    a, b = logs(2)
    c, d = logs(3)
    left, right = F(c, b), F(d, a)
    qs = [1, 0]
    while qs[-1] <= LIMIT:
        digit = int(left)
        check.check('same quotient at both ends', digit == int(right))
        qs.append(digit * qs[-1] + qs[-2])
        left, right = 1 / (right - digit), 1 / (left - digit)
    return qs[2:-1][::-1]


def phases(r: int, pivot: int) -> tuple[list[int], list[F], int]:
    """Compute floors, reciprocal phase weights, and the rounded base value."""
    floors = []
    coefficients = []
    for j in range(r + 1):
        power = 3 ** abs(j - pivot)
        if j < pivot:
            k = -power.bit_length()
            value = F(power, 2 ** (-k))
        else:
            k = power.bit_length() - 1
            value = F(2**k, power)
        floors.append(k)
        coefficients.append(value)
    diff = F(317 * r, 200) - floors[-1] + floors[0]
    return floors, coefficients, ceil(M * (sum(coefficients) + diff / 4))


def histogram(r: int, pivot: int, cutoff: int) -> tuple[list[int], int, int, F]:
    """Pack exact coefficients for each ending level in a power-of-two base."""
    floors, coefficients, top = phases(r, pivot)
    start = max(0, (top - cutoff) // (M // 4))
    rise = (3 * r + 4) // 5
    width = 2 * r + start + (start + 1).bit_length() + 1
    width = (width + 7) // 8 * 8
    degree = top - cutoff + rise * (M // 4)
    if degree < 0:
        raise ValueError('Unexpected empty grid')
    mask = (1 << (width * (degree + 1))) - 1
    counts = [1 << (width * j * (M // 4)) for j in range(start + 1)]
    counts.extend([0] * rise)
    for j, phase in enumerate(coefficients):
        if j:
            carry = floors[j] - floors[j - 1] - 1
            suffix = 0
            for level in reversed(range(len(counts))):
                suffix += counts[level]
                counts[level] = suffix
            if carry:
                counts = [counts[0], *counts[:-1]]
        if j == pivot:
            counts[1:] = [0] * (len(counts) - 1)
        for level, value in enumerate(counts):
            if not value:
                continue
            penalty = (
                M * phase.numerator * (2**level - 1) // (phase.denominator << level)
            )
            counts[level] = (value << (width * penalty)) & mask
    return counts, width, top, coefficients[-1]


def excess(check: Checker) -> list[int]:
    """Sum positive parts over integer ranks, then round up once."""
    totals = [F(0) for _ in TARGETS]
    for pivot in range(R + 1):
        counts, width, top, final = histogram(R, pivot, TARGETS[0])
        for level, value in enumerate(counts):
            if not value:
                continue
            check.check('final level', level <= 25)
            cost = [0] * len(TARGETS)
            ranks = [0] * len(TARGETS)
            slopes = [
                F(2 * 3**R * (x - (level + 1) * (M // 4)), X * (2**level)) * final
                for x in TARGETS
            ]
            stride = width // 8
            data = value.to_bytes((value.bit_length() + 7) // 8, 'little')
            for degree in range(
                min(len(data) // stride + 1, top + level * (M // 4) - TARGETS[0])
            ):
                coefficient = int.from_bytes(
                    data[degree * stride : (degree + 1) * stride], 'little'
                )
                high = top + level * (M // 4) - degree
                if coefficient:
                    for j, target in enumerate(TARGETS):
                        gap = high - target
                        if gap <= 0:
                            break
                        slope = slopes[j]
                        k = gap * slope.denominator // slope.numerator
                        cost[j] += coefficient * gap * (k + 1)
                        ranks[j] += coefficient * k * (k + 1) // 2

            for j, target in enumerate(TARGETS):
                lower = target - (level + 1) * (M // 4)
                check.check('positive denominator', lower > 0)
                totals[j] += (cost[j] - ranks[j] * slopes[j]) / M
    rounded = [ceil(t) for t in totals]
    check.check('all excess ceilings', rounded == CEILINGS)
    return rounded


def census(check: Checker, ceilings: list[int]) -> None:
    """Enumerate lattice points with a narrow positive logarithmic gap."""
    a, b = logs(2)
    c, d = logs(3)
    qs = denominators(check)
    check.check('tail bound and log range', a * 3 > 2 * SCALE and b < SCALE)
    p, q = 217_976_794_617, 137_528_045_312
    h, k = 1_193_652_440_098, 753_110_839_881
    check.check('basis determinant', abs(p * k - q * h) == 1)
    check.check(
        'first error', max(abs(p * a - q * d), abs(p * b - q * c)) * 10**12 < 2 * a
    )
    check.check('second coefficient', LIMIT * (F(2 * q, X) + F(2, 10**12)) < 1200)

    rows = []
    for v in range(-1200, 1201):
        for u in range((-v * k) // q + 1, (LIMIT - v * k) // q + 1):
            count = u * q + v * k
            time = u * p + v * h
            if time <= 0:
                continue
            low = time * a - count * d
            high = time * b - count * c
            if high < 0 or low * X > count * SCALE:
                continue
            check.check('short positive gap', 0 < low <= high < SCALE)
            terms = 0
            rest = count
            for den in qs:
                pieces, rest = divmod(rest, den)
                terms += pieces
            check.check('greedy decomposition', not rest and terms <= count)
            if (
                3 * X * a * low * (2 * SCALE - low)
                > (count * SCALE + 3 * terms * a) * SCALE**2
            ):
                continue
            check.check(
                'inside the initial test',
                6 * X * b * high < (count * SCALE + 3 * terms * b) * SCALE,
            )
            rejected = False
            for target, ceiling in zip(TARGETS, ceilings, strict=True):
                left = (3 * X - R) * (R + 1) * 4 * a - R * SCALE
                right = (3 * X - R) * (R + 1) * 4 * b - R * SCALE
                bound = count * target + ceiling * M
                if M * low * left >= 4 * a * SCALE * bound:
                    rejected = True
                    break
                check.check(
                    'outside the exclusion', M * high * right < 4 * b * SCALE * bound
                )
            rows.append((count, time, rejected))
    for limit, expected in (
        (10**12, (73, 11, 43, 10)),
        (LIMIT, (7342, 1519, 4467, 927)),
    ):
        data = [(n, k, flag) for n, k, flag in rows if n <= limit]
        rejected_rows = [n for n, _, flag in data if flag]
        primitive = [(x, y, flag) for x, y, flag in data if gcd(x, y) == 1]
        result = (
            len(data),
            len(rejected_rows),
            len(primitive),
            sum(flag for _, _, flag in primitive),
        )
        print('Initial, excluded, coprime initial, coprime excluded', limit, result)
        check.check('count comparison', result == expected)
        check.check(
            'least excluded odd count',
            min(rejected_rows, default=None) == 438_931_410_616,
        )


def uniform(check: Checker) -> None:
    """Select an admissible support cutoff on every finite dyadic range."""
    for a in range(13, 160):
        r = (10 * a + 2) // 3 + 37
        carries = (3 * r + 4) // 5
        target = 84 if a < 36 else 34
        check.check('window fits', r < 2**a)
        found = False
        for d in range(a // 2 + 1):
            count = (r + 1) * comb(carries + d, d)
            if (d + 1) * target * (2**a - r - count) > 2**a * (r + 2 * d + 1):
                found = True
                break
        check.check(f'level margin at exponent {a}', found)
    check.check('tail binomial base', 16**10 < 2 * 15**10)


def brute(r: int, check: Checker) -> None:
    """Rebuild a small packed table by listing cumulative exponent sums."""
    cutoff = M * (r + 1) // 2
    direct: Counter[tuple[int, int, int]] = Counter()
    packed: Counter[tuple[int, int, int]] = Counter()
    tops = [phases(r, i)[2] for i in range(r + 1)]
    starts = [max(0, (v - cutoff) // (M // 4)) for v in tops]
    for sums in combinations(range(1, max(starts) + 2 * r + 1), r):
        prefixes = (0, *sums)
        multipliers = [F(3**j, 2**s) for j, s in enumerate(prefixes)]
        pivot = multipliers.index(min(multipliers))
        ratios = [x / multipliers[pivot] for x in multipliers]
        levels = [x.numerator.bit_length() - x.denominator.bit_length() for x in ratios]
        levels = [k - int(x < 2**k) for x, k in zip(ratios, levels, strict=True)]
        if levels[0] > starts[pivot]:
            continue
        loss = sum(int(M * (2**k - 1) / x) for k, x in zip(levels, ratios, strict=True))
        degree = levels[0] * (M // 4) + loss
        if degree <= tops[pivot] - cutoff + ((3 * r + 4) // 5) * (M // 4):
            direct[pivot, levels[-1], degree] += 1
    for pivot in range(r + 1):
        counts, width, _, _ = histogram(r, pivot, cutoff)
        for level, x in enumerate(counts):
            j = 0
            while x:
                x, n = divmod(x, 2**width)
                if n:
                    packed[pivot, level, j] = n
                j += 1
    check.check(f'exact histogram at length {r}', bool(direct) and packed == direct)


def ranks(limit: int, check: Checker) -> None:
    """Test ranks for actual gap words with nonuniform weights at both ends."""
    counts: dict[tuple[int, ...], int] = defaultdict(int)
    weights = (2, 0, 3, 1)
    floor = 9
    for start in range(floor, limit, 2):
        sites = [start]
        powers = [0]
        for _ in range(3):
            value = 3 * sites[-1] + 1
            e = (value & -value).bit_length() - 1
            powers.append(powers[-1] + e)
            sites.append(value >> e)
        if min(sites) < floor:
            continue
        rank = counts[tuple(powers)]
        counts[tuple(powers)] += 1
        factors = [F(2**s, 3**i) for i, s in enumerate(powers)]
        energy = sum(w * f for w, f in zip(weights, factors, strict=True)) / max(
            factors
        )
        value = sum(F(w * floor, y) for w, y in zip(weights, sites, strict=True))
        spacing = 2 ** (powers[-1] + 1) / max(factors)
        check.check(
            'weighted window at rank',
            (floor - 1) * value * (floor + rank * spacing) <= floor**2 * energy,
        )
    check.check('repeated windows present', max(counts.values()) > 1)


def main() -> int:
    """Run the exact table and census."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    check.check('phase ceiling and lower bound', 2**19 < 3**12 and 3**200 < 2**317)
    uniform(check)
    ranks(512 if args.quick else 4096, check)
    for r in range(1, 4 if args.quick else 6):
        brute(r, check)
    ceilings = excess(check)
    census(check, ceilings)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
