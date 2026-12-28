"""Test the finite facts behind the counts from parity words above the offset.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15326_parity_word_counts_above_the_offset/evidence/main.py
It takes a few seconds with exact integer arithmetic and needs no data
files. Use --quick for fewer offsets and smaller ranges. The checks cover
the parity words on intervals of 2^L consecutive integers, the rational
bounds on the entropy exponent and the closed forms of the two counts of
words, the block count of starts that stay above themselves with a brute
force comparison, the count of arrivals at a target by date, and the
cycles at q = 2^n - 3^j for the two values of j next to n/log_2(3). They
do not test the record cells, the residue estimate, the strip estimate or
any asymptotic count.
"""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterator
from itertools import combinations, product
from math import comb

from tools import Checker, evidence_parser


OFFSETS = (1, -1, 5, -5, 7, -7, 11, -13, 25, -35, 1319, -6487)
TILT = 32  # the tilted test uses a = 1/32


def step(q: int, x: int) -> int:
    """Apply T_q once on the integers."""
    return x // 2 if x % 2 == 0 else (3 * x + q) // 2


def odd_counts(q: int, x: int, length: int) -> tuple[list[int], list[int]]:
    """Return the sites x_0, ..., x_length and the counts J_0, ..., J_length."""
    sites = [x]
    counts = [0]
    for _ in range(length):
        counts.append(counts[-1] + x % 2)
        x = step(q, x)
        sites.append(x)
    return sites, counts


def tilted(i: int, j: int) -> bool:
    """Test D_i <= 0 at a = 1/TILT, that is 3^(TILT j) >= 2^((TILT - 1) i)."""
    return 3 ** (TILT * j) >= 2 ** ((TILT - 1) * i)


def tilted_tail(length: int) -> int:
    """Count the words of the given length that pass the tilted test."""
    return sum(comb(length, j) for j in range(length + 1) if tilted(length, j))


def grows(q: int, level: int, j: int) -> bool:
    """Test (3 + q^+/2^level)^j >= 2^level in integers, q^+ = max(q, 0)."""
    return (3 * 2**level + max(q, 0)) ** j >= 2 ** (level * (j + 1))


def growth_tail(q: int, level: int) -> int:
    """Count the words of length level that pass the growth test."""
    return sum(comb(level, j) for j in range(level + 1) if grows(q, level, j))


def check_parity_words(checker: Checker, quick: bool) -> None:
    """Test the parity words and the two counts on intervals of 2^L integers."""
    offsets = OFFSETS[:6] if quick else OFFSETS
    levels = range(9) if quick else range(11)
    distinct = True
    tilt = True
    growth = True
    intervals = 0
    for q, level in product(offsets, levels):
        for base in (1, 2**level, 1234, -5000):
            words = set()
            passing = 0
            growing = 0
            for x in range(base, base + 2**level):
                sites, counts = odd_counts(q, x, level)
                words.add(tuple(site % 2 for site in sites[:level]))
                passing += tilted(level, counts[level])
                growing += grows(q, level, counts[level])
            distinct &= len(words) == 2**level
            tilt &= passing == tilted_tail(level)
            growth &= growing == growth_tail(q, level)
            intervals += 1
    checker.check(
        f'Each interval of 2^L integers carries each word once ({intervals} intervals)',
        distinct and intervals > 0,
    )
    checker.check('The tilted test passes on exactly the binomial count', tilt)
    checker.check('The growth test passes on exactly the binomial count', growth)


def check_entropy(checker: Checker, quick: bool) -> None:
    """Test the rational bounds on the exponent and the two closed forms."""
    # 41/65 < 1/log_2(3) < 53/84
    checker.check('3^41 < 2^65 and 2^84 < 3^53', 3**41 < 2**65 and 2**84 < 3**53)
    # H(53/84) > 0.9499 and H(41/65) < 0.9501, with H the binary entropy
    low = 84 ** (84 * 10000) > 2 ** (9499 * 84) * 53 ** (53 * 10000) * 31 ** (31 * 10000)
    high = 65 ** (65 * 10000) < 2 ** (9501 * 65) * 41 ** (41 * 10000) * 24 ** (24 * 10000)
    checker.check('H(53/84) > 0.9499 and H(41/65) < 0.9501', low and high)
    # with u = 1/(log_2(3) - 1) < 53/31: u^2 < 3 and u^3 < 3^(84/53)
    checker.check(
        'log_2(u) < log_2(3)/2 and log_2(u) < log_2(3)^2/3 at u = 53/31',
        53**2 < 3 * 31**2 and 53**159 < 3**84 * 31**159,
    )
    # 2^0.949 > 1.93, 1/0.93 < 1.1, 1.93/0.93 < 2.1, e < 2.77 < 1.12^9, 1.12 * 2.1 < 2.4
    checker.check(
        'The constants 1.1, 2.1 and 2.4 of the block sums',
        193**1000 < 2**949 * 100**1000
        and 1000 < 11 * 93
        and 1930 < 21 * 93
        and 277 * 100**8 < 112**9
        and 112 * 21 < 2400,
    )
    # 901/125 <= 2^2.8497, a rational below 2^(3 (1 - eta_0))
    base = 901**10000 <= 2**28497 * 125**10000
    levels = list(range(48 if quick else 80)) + ([] if quick else [100, 150, 200, 300])
    tilt = True
    growth = True
    cases = 0
    for level in levels:
        # tilted count <= 2^((1 - eta_0 + 1/64) L)
        tilt &= tilted_tail(level) ** 192 * 125 ** (64 * level) <= 901 ** (
            64 * level
        ) * 8**level
        # growth count <= 2^((1 - eta_0) L) (1 + q^+/(3 2^L))^(L/3)
        for q in (-1, 1, 2**level // 8 + 1, 2**level + 1, 8 * 2**level + 1):
            plus = max(q, 0)
            growth &= growth_tail(q, level) ** 3 * (3 * 2**level) ** level * 125**level <= (
                901**level * (3 * 2**level + plus) ** level
            )
            cases += 1
    checker.check(f'Closed form of the tilted count ({len(levels)} levels)', base and tilt)
    checker.check(f'Closed form of the growth count ({cases} cases)', base and growth)


def never_falls(q: int, y: int) -> bool:
    """Decide whether T_q^i y >= y for all i >= 0, by following the orbit."""
    seen = set()
    x = y
    for _ in range(100000):
        if x < y:
            return False
        if x in seen:
            return True
        seen.add(x)
        x = step(q, x)
    raise ValueError(f'orbit of {y} under T_{q} is undecided')


def check_blocks(checker: Checker, quick: bool) -> None:
    """Test the block count of starts that stay above themselves."""
    offsets = OFFSETS[:6] if quick else OFFSETS
    top = 11 if quick else 13
    product_ok = True
    count_ok = True
    high_ok = True
    sums = True
    live = 0
    high = 0
    never = 0
    for q in offsets:
        plus = max(q, 0)
        total = 0
        for level in range(top + 1):
            stay = 0
            for y in range(2**level, 2 ** (level + 1)):
                sites, counts = odd_counts(q, y, level)
                if min(sites) < y:
                    continue
                stay += 1
                j = counts[level]
                # R_L <= (1 + q^+/(3y))^J and its form on the block
                product_ok &= 2**level * y**j <= (3 * y + plus) ** j
                product_ok &= grows(q, level, j)
                total += never_falls(q, y)
            count_ok &= stay <= growth_tail(q, level)
            live += stay
            # v_q(L) <= 1.12 * 2^(0.9499 L) once L >= 1 and 2^L >= L q, and
            # v_q(L) <= 2^(0.9499 L) for q < 0
            if q < 0 or (level >= 1 and 2**level >= level * q):
                factor = 112 if q > 0 else 100
                high_ok &= stay**10000 * 100**10000 <= factor**10000 * 2 ** (9499 * level)
                high += 1
            # the sums of the block bounds at M = 2^(L+1) - 1, with 0.9499 in
            # place of 1 - eta_0 and 1 + floor(2 log_2 q) in place of 1 + 2 log_2 q
            bound = 2 ** (level + 1) - 1
            surplus = total - (2 * q * (q * q).bit_length() if q > 0 else 0)
            factor = 24 if q > 0 else 21
            sums &= surplus <= 0 or (
                surplus**10000 * 10**10000 <= factor**10000 * bound**9499
            )
        never += total
    checker.check(f'Growth bound for starts above themselves ({live} starts)', product_ok)
    checker.check('Block counts are at most the binomial count', count_ok and live > 0)
    checker.check(
        f'Blocks above the height L q are within the bound of the sums ({high} blocks)',
        high_ok and high > 0,
    )
    checker.check(
        f'Sums of the block bounds hold for the exact counts ({never} starts)',
        sums and never > 0,
    )
    # the least L >= 1 with 2^L >= L q satisfies 2^L <= 2 q (1 + floor(2 log_2 q))
    threshold = True
    for q in range(1, 20001 if quick else 200001, 2):
        level = 1
        while 2**level < level * q:
            level += 1
        threshold &= 2**level <= 2 * q * (q * q).bit_length()
    checker.check('The least level with 2^L >= L q is at most 2q(1 + 2 log_2 q)', threshold)


def backward(q: int, y: int, steps: int) -> Iterator[int]:
    """Yield the integers z with T_q^steps z = y."""
    if steps == 0:
        yield y
        return
    yield from backward(q, 2 * y, steps - 1)
    if (2 * y - q) % 3 == 0:
        yield from backward(q, (2 * y - q) // 3, steps - 1)


def check_arrivals(checker: Checker, quick: bool) -> None:
    """Test the count of the starts that arrive at a target at a given date."""
    offsets = (5, -7) if quick else (1, -1, 5, -7, 11, -13, 25)
    depth = 12 if quick else 16
    one_to_one = True
    affine = True
    by_date = True
    found = 0
    for q, y in product(offsets, (1, 5, 13, 22, 77, -3, -40)):
        for r in range(depth + 1):
            words = set()
            passing = 0
            for z in backward(q, y, r):
                sites, counts = odd_counts(q, z, r)
                words.add(tuple(site % 2 for site in sites[:r]))
                found += 1
                # 2^r y = 3^J z + q sum 3^(J - J_l - 1) 2^l over the odd dates l
                tail = sum(
                    3 ** (counts[r] - counts[l] - 1) * 2**l
                    for l in range(r)
                    if sites[l] % 2
                )
                affine &= sites[r] == y and 2**r * y == 3 ** counts[r] * z + q * tail
                passing += tilted(r, counts[r])
            one_to_one &= len(words) == sum(1 for _ in backward(q, y, r))
            by_date &= passing <= tilted_tail(r)
    checker.check(
        f'Starts with one target and date have distinct words ({found} starts)',
        one_to_one and affine and found > 0,
    )
    checker.check('Arrivals at one date number at most the tilted count', by_date)
    # every pair z, y with y first visited at a date r and D_i(z) <= 0 up to r
    top = 10 if quick else 12
    blocks = True
    pairs = 0
    for q in offsets:
        early: dict[tuple[int, int], int] = defaultdict(int)
        late: dict[tuple[int, int], int] = defaultdict(int)
        dated: dict[tuple[int, int], int] = defaultdict(int)
        for z in range(1, 2 ** (top + 1)):
            level = z.bit_length() - 1
            seen = set()
            x = z
            j = 0
            r = 0
            while tilted(r, j) and x not in seen:
                seen.add(x)
                if x >= 1:
                    dated[x, r] += 1
                    if r < level:
                        early[x, level] += 1
                    else:
                        late[x, level] += 1
                    pairs += 1
                j += x % 2
                x = step(q, x)
                r += 1
                if r > 100000:
                    raise ValueError(f'orbit of {z} under T_{q} is undecided')
        blocks &= all(n <= tilted_tail(r) for (_, r), n in dated.items())
        blocks &= all(n <= tilted_tail(level) for (_, level), n in late.items())
        blocks &= all(
            n <= sum(tilted_tail(r) for r in range(level)) for (_, level), n in early.items()
        )
    checker.check(
        f'Arrivals from each block number at most the two counts ({pairs} pairs)',
        blocks and pairs > 0,
    )


def numerator(word: tuple[int, ...]) -> int:
    """Return c_w, the sum of 3^(number of later ones) 2^i over the ones of w."""
    total = 0
    later = sum(word)
    for i, letter in enumerate(word):
        if letter:
            later -= 1
            total += 3**later * 2**i
    return total


def cycle_checks(n: int, ones: int) -> tuple[bool, bool, int]:
    """Test the cycles of the words of length n with the given number of ones."""
    q = 2**n - 3**ones
    floor = 3 ** (ones - 1)
    orbit = True
    heights = True
    least = {}
    for places in combinations(range(n), ones):
        word = tuple(int(i in places) for i in range(n))
        value = numerator(word)
        orbit &= step(q, value) == numerator(word[1:] + word[:1])
        heights &= value >= floor
        members = [numerator(word[i:] + word[:i]) for i in range(n)]
        least.setdefault(min(members), members)
    for low, members in least.items():
        # the product of 3 + q/x over the odd dates of one period is 2^n
        odd = [x for x in members if x % 2]
        left = 1
        right = 2**n
        for x in odd:
            left *= 3 * x + q
            right *= x
        orbit &= len(odd) == ones and left == right
        # the least member stays below 2 j 3^(j-1) for q > 0, j 3^(j-1) for q < 0
        heights &= low < 2 * ones * floor if q > 0 else low <= ones * floor
        heights &= never_falls(q, low)
    return orbit, heights, len(least)


def check_family(checker: Checker, quick: bool) -> None:
    """Test the cycles at q = 2^n - 3^j for j next to n/log_2(3)."""
    orbit = True
    heights = True
    counts = True
    cycles = 0
    for n in range(8, 13 if quick else 17):
        j = max(i for i in range(n + 1) if 3**i <= 2**n)
        for ones in (j, j + 1):
            ok_orbit, ok_heights, found = cycle_checks(n, ones)
            orbit &= ok_orbit
            heights &= ok_heights
            counts &= found * n >= comb(n, ones)
            cycles += found
        # C(n, j) (n + 1) >= 2^(0.9501 n) and 3 C(n, j + 1) >= C(n, j)
        counts &= (comb(n, j) * (n + 1)) ** 10000 >= 2 ** (9501 * n)
        counts &= 3 * comb(n, j + 1) >= comb(n, j) and 2 * j >= n
        counts &= 3**j < 2**n < 3 ** (j + 1)
    checker.check(f'Each word gives a cycle with the product identity ({cycles} cycles)', orbit)
    checker.check('The cycles lie above 3^(ones - 1) with a bounded least member', heights)
    checker.check('The counts of cycles reach the entropy exponent', counts and cycles > 0)
    # offsets far below the cycles: c (2^n - 3^j) <= 3^(j - 1) at j = floor(n/log_2(3))
    small = True
    for n, c in ((8, 6), (65, 28), (485, 300)):
        j = max(i for i in range(n + 1) if 3**i <= 2**n)
        small &= 0 < c * (2**n - 3**j) <= 3 ** (j - 1)
    checker.check('The offset is far below the cycles at n = 8, 65 and 485', small)


def main() -> int:
    """Run the finite tests."""
    args = evidence_parser('Check the finite facts behind L15326.').parse_args()
    checker = Checker()
    check_parity_words(checker, args.quick)
    check_entropy(checker, args.quick)
    check_blocks(checker, args.quick)
    check_arrivals(checker, args.quick)
    check_family(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
