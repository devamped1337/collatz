#!/usr/bin/env python3
"""Exact checks for L14721 (a cycle of 3x - 1 has an odd point above 5z/2).

Notation: U sends an odd x to (3x - 1)/2 and an even x to x/2 on the
positive integers. A cycle has least element z, K odd points and n
elements; alpha = log2 3, Delta = K ln 3 - n ln 2, which is positive on a
cycle, and eta = Delta / ln 2. On the odd points
2^(e_i) x_(i+1) = 3 x_i - 1. A normalized point is y = t x in [2z, 4z)
with the toll t = 2 for x < 2z and t = 1 otherwise; ranks order the
normalized points by size, and s = n - K. A path from an odd z' is
confined for d steps when its first d odd successors lie in
[z', 5z'/2]. A rational cycle is given by an exponent word, with
denominator 3^K - 2^n.

What is checked (section numbers are those of the proof page):

 1. Section 2, the known cycles. Iterating U from 1, 5 and 17 gives the
    cycles {1}, {5, 7, 10} and the cycle of eleven elements through 17,
    with (n, K) = (1, 1), (3, 2) and (11, 7). Their largest odd elements
    are 1, 7 and 91: the conclusion fails on the first two and holds on
    the third. Each satisfies the step identity, the word formula for
    its odd points and 0 < K ln 3 - n ln 2 < K/(3z - 1). For
    1 <= x <= 10^5, T(-x) = -U(x), and the negatives of the three
    cycles are cycles of T.
 2. Sections 3 and 4 on {5, 7, 10}, the one known cycle with K >= 2
    whose odd points lie in [z, 5z/2]: the tolls, the rotation by s and
    identity (3.1), the range of 3y - t, the image 3z - 1 of rank 0, the
    positions of Lemma 3.2, the count of Lemma 3.3, the endpoint identity
    of Lemma 4.1 at twelve clocks, and Lemma 4.3 (i) with its
    injectivity. The cycle through 17 has an odd point above 4z, so the
    lemmas do not apply to it.
 3. Section 4, the cells. For four triples (K, s, M) and clocks k the
    floors alone cut the ranks into at most k + 1 intervals, the cells
    are at most 3k + 1 intervals, their ending ranks are consecutive,
    and their available positions add up to k M.
 4. Sections 3 and 4 on rational cycles. For every primitive word of at
    most 18 exponents in {1, 2} with 3^K > 2^n whose rational cycle lies
    in [z, 5z/2], and whose ranks advance by s, identity (3.1), Lemma
    3.2, Lemma 3.3 and the endpoint identity at the clocks of sections 4
    and 8 hold. The numbers of such cycles are pinned.
 5. Sections 4 and 5, the constants of the first count and of the first
    proof of Proposition 5.1, as integer or rational comparisons.
 6. Sections 6 and 8, the constants of the height, of the convexity and
    of the second count.
 7. Section 9, the second proof of Proposition 5.1. Its two comparisons
    hold at h = 48 and h = 16 and from there on. The tree of the odd z'
    with 3 <= z' < 2^53 whose path is confined has exactly one member
    at depth 42, the number 5; the widest level and the number of rows
    are pinned, and the same numbers below 2^37, the range that the
    proof needs. Below 2^20 the tree agrees with direct iteration at
    every depth up to 64.
 8. Controls. With 3x + 1 the same tree program gives the numbers of
    L13505: first empty depth 41, widest level 2048, 9651 rows. The path
    of 5 is confined for 10000 steps. The comparison of step 2 of the
    first proof does not yet fail at h = 14, and with 13 in the place of
    7 it would not fail at K = 31867. The bound 1/2 of Lemma 4.3 (ii)
    fails at k = 19. Among the rational cycles of check 4 many have
    ranks that do not rotate. A rational cycle of 12 odd points, with
    denominator 7153, satisfies every step of the first count except the
    passage from a congruence to an equality: two starting ranks in one
    cell have the same tolls and different endpoints.

With --quick, check 4 stops at 12 exponents, check 7 runs the tree below
2^45 and the comparison with direct iteration below 2^14, and the first
control of check 8 runs below 2^45.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L14721_three_x_minus_one_cycle_spread_five_halves/evidence/main.py

Dependencies: the Python standard library and the repository checker.
The program reads no input and writes no file. Exit status 0 means every
check passed. Integer and fraction arithmetic is exact; ln 2 and ln 3 are
enclosed between two rationals by the series of 2 atanh(1/3) and of
2 atanh(1/5).

The first proof of Proposition 5.1 uses no computation of this program:
its finite inputs are those of L14702. The tree of check 7 is the one
finite computation of the second proof of that proposition, and the first
proof stands without it.
No cycle of U other than the three known ones is known, so the lemmas
about such a cycle cannot be run on one. Checks 2 to 4 run their steps on
{5, 7, 10}, on model data and on rational cycles; checks 5 and 6 confirm
constants. They accompany the proof and do not replace it.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from itertools import pairwise, product

from tools import Checker, evidence_parser

Row = tuple[int, int, int, int, int, int]

LOG_BITS = 256
# least element -> (elements in the order of U, n, K, largest odd element, exponents)
KNOWN_CYCLES = {
    1: ((1,), 1, 1, 1, (1,)),
    5: ((5, 7, 10), 3, 2, 7, (1, 2)),
    17: (
        (17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34),
        11,
        7,
        91,
        (1, 1, 1, 2, 1, 1, 4),
    ),
}
CONJUGACY_RANGE = 10**5
ROTATIONS = ((101, 59, 33, 7), (64, 37, 21, 9), (257, 150, 83, 12), (17, 10, 6, 6))
WORD_LENGTH = 18
QUICK_WORD_LENGTH = 12
# longest word -> (cycles in [z, 5z/2], of which with ranks that rotate)
RATIONAL_CYCLES = {WORD_LENGTH: (2056, 393), QUICK_WORD_LENGTH: (203, 85)}
ODD_FLOOR = 31867
TREE_BOUND = 2**53
QUICK_TREE_BOUND = 2**45
NEEDED_BOUND = 2**37
TREE_CAP = 96
# bound -> (first depth with one member, widest level, rows through that depth)
TREE = {
    TREE_BOUND: (42, 2049, 9415),
    QUICK_TREE_BOUND: (36, 513, 3214),
    NEEDED_BOUND: (30, 129, 935),
}
# 3x + 1, from L13505: bound -> (first empty depth, widest level, rows)
TREE_PLUS = {TREE_BOUND: (41, 2048, 9651), QUICK_TREE_BOUND: (35, 512, 3207)}
DIRECT_BOUND = 2**20
QUICK_DIRECT_BOUND = 2**14
DIRECT_CAP = 64
LONG_PATH = 10**4
CONTROL_WORD = (1, 1, 2, 2, 1, 2, 2, 1, 1, 2, 2, 2)
# the control: denominator, least numerator, greatest numerator, clock,
# the two starting ranks, their ending ranks, (difference of endpoints) q / 3^6
CONTROL = (7153, 1416233, 3366799, 6, (10, 11), (4, 5), 292)


def atanh_enclosure(base: int, bits: int) -> tuple[int, int]:
    """Enclose 2^bits * 2 atanh(1/base) between two integers."""
    scale = 2**bits
    lower = 0
    terms = 0
    power = base
    while power <= 4 * scale:
        lower += 2 * scale // ((2 * terms + 1) * power)
        power *= base * base
        terms += 1
    return lower, lower + terms + 1


def log_enclosures(bits: int) -> tuple[Fraction, Fraction, Fraction, Fraction]:
    """Return rational bounds (ln 2 low, ln 2 high, ln 3 low, ln 3 high)."""
    two_low, two_high = atanh_enclosure(3, bits)
    half_low, half_high = atanh_enclosure(5, bits)
    scale = 2**bits
    return (
        Fraction(two_low, scale),
        Fraction(two_high, scale),
        Fraction(two_low + half_low, scale),
        Fraction(two_high + half_high, scale),
    )


def step(x: int) -> int:
    """Apply U once."""
    return x // 2 if x % 2 == 0 else (3 * x - 1) // 2


def shortcut(x: int) -> int:
    """Apply the shortcut map T of 3x + 1 once, on any integer."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def word_numerators(word: tuple[int, ...]) -> tuple[list[int], int]:
    """Return the numerators of the odd points of a word and their denominator.

    The points x_i = N_i / D satisfy 2^(e_i) x_(i+1) = 3 x_i - 1, with
    D = 3^K - 2^n.
    """
    count = len(word)
    numerators = []
    for start in range(count):
        rotated = word[start:] + word[:start]
        numerator = 0
        prefix = 0
        for i, e in enumerate(rotated):
            numerator += 3 ** (count - 1 - i) * 2**prefix
            prefix += e
        numerators.append(numerator)
    return numerators, 3**count - 2 ** sum(word)


def cells(count: int, shift: int, available: int, clock: int) -> dict[tuple, list[int]]:
    """Group the starting ranks by their floors and availability tests."""
    groups: dict[tuple, list[int]] = {}
    for j in range(count):
        floors = tuple((j + i * shift) // count for i in range(1, clock + 1))
        tests = tuple((j + i * shift) % count < available for i in range(clock))
        groups.setdefault((floors, tests), []).append(j)
    return groups


def clock_for(target: int, denominator: int) -> int:
    """Return the least k with 3^k >= target / denominator."""
    clock = 0
    while 3**clock * denominator < target:
        clock += 1
    return clock


def rank_data(numerators: list[int], denominator: int, word: tuple[int, ...]) -> dict:
    """Return the data of sections 3 and 4 for odd points N_i / D in cycle order."""
    count = len(word)
    period = sum(word)
    least = min(numerators)
    tolls = [2 if x < 2 * least else 1 for x in numerators]
    normalized = [t * x for t, x in zip(tolls, numerators)]
    order = sorted(range(count), key=normalized.__getitem__)
    rank = {i: r for r, i in enumerate(order)}
    shift = period - count
    return {
        'count': count,
        'period': period,
        'least': least,
        'denominator': denominator,
        'shift': shift,
        'listed': [normalized[i] for i in order],
        'toll_at': [tolls[i] for i in order],
        'distinct': len(set(normalized)) == count,
        'rotates': all(
            (rank[(i + 1) % count] - rank[i] - shift) % count == 0 for i in range(count)
        ),
    }


def extended(listed: list[int], index: int) -> int:
    """Return y_index of the list extended by y_(j + K) = 2 y_j."""
    count = len(listed)
    return listed[index % count] << (index // count)


def rotation_identity(data: dict) -> bool:
    """Return whether 2 y_(j+s) = 3 y_j - t_j for every rank, identity (3.1)."""
    listed, toll_at = data['listed'], data['toll_at']
    return all(
        2 * extended(listed, j + data['shift'])
        == 3 * listed[j] - toll_at[j] * data['denominator']
        for j in range(data['count'])
    )


def positions(data: dict) -> bool:
    """Return whether |log2(y_j / (2z)) - j/K| <= eta for every rank, Lemma 3.2.

    With 2^eta = 3^K / 2^n and K-th powers this is
    2^j 2^(n K) (2z)^K <= 3^(K K) y_j^K and
    2^(n K) y_j^K <= 2^j 3^(K K) (2z)^K.
    """
    count = data['count']
    base = (2 * data['least']) ** count
    three = 3 ** (count * count)
    two = 2 ** (data['period'] * count)
    return all(
        2**j * two * base <= three * y**count and two * y**count <= 2**j * three * base
        for j, y in enumerate(data['listed'])
    )


def available_ranks(data: dict) -> int:
    """Return M, the number of ranks with y_j <= 5z/2."""
    return sum(1 for y in data['listed'] if 2 * y <= 5 * data['least'])


def available_bound(data: dict) -> bool:
    """Return whether the tolls beyond M are 2 and M/K <= w + eta + 1/K, Lemma 3.3.

    The inequality is 2^(M - 1) <= (5/4)^K (3^K / 2^n)^K.
    """
    count = data['count']
    available = available_ranks(data)
    return set(data['toll_at'][available:]) <= {2} and 2 ** (
        available - 1
    ) * 4**count * 2 ** (data['period'] * count) <= 5**count * 3 ** (count * count)


def endpoint_identity(data: dict, clock: int) -> bool:
    """Return whether the identity of Lemma 4.1 holds from every starting rank."""
    count, shift = data['count'], data['shift']
    listed, toll_at = data['listed'], data['toll_at']
    for j in range(count):
        advance = [i + (j + i * shift) // count for i in range(clock + 1)]
        right = 3**clock * listed[j] - data['denominator'] * sum(
            3 ** (clock - 1 - i) * 2 ** advance[i] * toll_at[(j + i * shift) % count]
            for i in range(clock)
        )
        end = (j + clock * shift) % count
        if 2 ** advance[clock] * listed[end] != right:
            return False
    return True


def toll_word(data: dict, start: int, clock: int) -> tuple[int, ...]:
    """Return the tolls met at times 0, ..., clock - 1 from a starting rank."""
    return tuple(
        data['toll_at'][(start + i * data['shift']) % data['count']]
        for i in range(clock)
    )


def check_known_cycles(checker: Checker, logs: tuple[Fraction, ...]) -> None:
    """Check 1: the cycles through 1, 5 and 17 and the conjugacy with T."""
    ln2_low, ln2_high, ln3_low, ln3_high = logs
    for z, (elements, n, count, largest, word) in KNOWN_CYCLES.items():
        cycle = [z]
        x = step(z)
        while x != z and len(cycle) < 1000:
            cycle.append(x)
            x = step(x)
        odd = [y for y in cycle if y % 2]
        checker.check(
            f'the cycle through {z} has the pinned elements, n = {n}, K = {count}, '
            f'least element {z} and largest odd element {largest}',
            x == z
            and tuple(cycle) == elements
            and len(cycle) == n
            and len(odd) == count
            and min(cycle) == z
            and z % 2 == 1
            and max(odd) == largest,
            str(cycle),
        )
        numerators, denominator = word_numerators(word)
        steps = all(
            2**e * odd[(i + 1) % count] == 3 * y - 1
            for i, (y, e) in enumerate(zip(odd, word))
        )
        checker.check(
            f'the cycle through {z}: 2^(e_i) x_(i+1) = 3 x_i - 1 with exponents '
            f'{word}, '
            'of sum n, and the word formula gives its odd points',
            steps
            and sum(word) == n
            and denominator > 0
            and [Fraction(x, denominator) for x in numerators] == odd,
        )
        margin_low = count * ln3_low - n * ln2_high
        margin_high = count * ln3_high - n * ln2_low
        checker.check(
            f'the cycle through {z}: 0 < K ln 3 - n ln 2 < K/(3z - 1)',
            margin_low > 0 and margin_high < Fraction(count, 3 * z - 1),
        )
    spreads = {z: 2 * data[3] > 5 * z for z, data in KNOWN_CYCLES.items()}
    checker.check(
        'an odd element above 5z/2: none in {1} and in {5, 7, 10}, and 91 in the '
        'cycle through 17',
        spreads == {1: False, 5: False, 17: True},
        str(spreads),
    )
    checker.check(
        f'T(-x) = -U(x) for 1 <= x <= {CONJUGACY_RANGE}',
        all(shortcut(-x) == -step(x) for x in range(1, CONJUGACY_RANGE + 1)),
    )
    negatives = True
    for z, (elements, *_rest) in KNOWN_CYCLES.items():
        x = -z
        seen = []
        for _ in elements:
            seen.append(x)
            x = shortcut(x)
        negatives = negatives and x == -z and seen == [-y for y in elements]
    checker.check('the negatives of the three cycles are cycles of T', negatives)


def check_small_cycle(checker: Checker) -> None:
    """Check 2: the lemmas of sections 3 and 4 on the cycle {5, 7, 10}."""
    word = KNOWN_CYCLES[5][4]
    numerators, denominator = word_numerators(word)
    data = rank_data(numerators, denominator, word)
    z, count, shift = data['least'], data['count'], data['shift']
    checker.check(
        '{5, 7, 10}: the odd points are at most 5z/2, the normalized points are '
        '10 and 14, '
        'both tolls are 2 and s = 1',
        denominator == 1
        and 2 * max(numerators) <= 5 * z
        and data['listed'] == [10, 14]
        and data['toll_at'] == [2, 2]
        and shift == 1,
        str(data),
    )
    spans = all(
        6 * z - 2 <= 3 * y - t <= 12 * z - 4
        for y, t in zip(data['listed'], data['toll_at'])
    )
    checker.check(
        '{5, 7, 10}: 6z - 2 <= 3y - t <= 12z - 4, the ranks advance by s, and '
        '2 y_(j+s) = 3 y_j - t_j',
        spans and data['rotates'] and rotation_identity(data),
    )
    images = [
        (3 * y - t) // (2 if 3 * y - t < 8 * z else 4)
        for y, t in zip(data['listed'], data['toll_at'])
    ]
    checker.check(
        '{5, 7, 10}: the image of rank 0 is 3z - 1, and the images g/4 lie below '
        'the images g/2',
        images == [3 * z - 1, 2 * z] and sorted(images) == data['listed'],
        str(images),
    )
    checker.check(
        '{5, 7, 10}: the positions of Lemma 3.2 and the count of Lemma 3.3, with M = 1',
        positions(data) and available_ranks(data) == 1 and available_bound(data),
    )
    checker.check(
        '{5, 7, 10}: the endpoint identity of Lemma 4.1 at the clocks 1 to 12',
        all(endpoint_identity(data, clock) for clock in range(1, 13)),
    )
    clock = clock_for(2 * z, denominator)
    keys = set()
    for j in range(count):
        advance = tuple(i + (j + i * shift) // count for i in range(1, clock + 1))
        keys.add((advance, toll_word(data, j, clock)))
    checker.check(
        '{5, 7, 10}: k_0 = 3, K <= (k_0 + 1) 2^(k_0), and the floors and tolls '
        'determine the starting rank',
        clock == 3 and count <= (clock + 1) * 2**clock and len(keys) == count,
    )
    wide = KNOWN_CYCLES[17]
    checker.check(
        'the cycle through 17 has the odd point 91 >= 4 * 17, outside the '
        'hypothesis of section 3',
        wide[3] >= 4 * 17,
    )


def check_cells(checker: Checker) -> None:
    """Check 3: the cells of the rank rotation on model data."""
    floors_few = True
    intervals = True
    few = True
    consecutive = True
    average = True
    for count, shift, available, clock in ROTATIONS:
        by_floors = {
            tuple((j + i * shift) // count for i in range(1, clock + 1))
            for j in range(count)
        }
        floors_few = floors_few and len(by_floors) <= clock + 1
        groups = cells(count, shift, available, clock)
        few = few and len(groups) <= 3 * clock + 1
        total = 0
        for (_floors, tests), ranks in groups.items():
            intervals = intervals and ranks == list(
                range(ranks[0], ranks[0] + len(ranks))
            )
            ends = [(j + clock * shift) % count for j in ranks]
            consecutive = consecutive and ends == list(
                range(ends[0], ends[0] + len(ends))
            )
            total += len(ranks) * sum(tests)
        average = average and total == clock * available
    checker.check(
        'the k floors alone cut the ranks into at most k + 1 classes', floors_few
    )
    checker.check('every cell is an interval of starting ranks', intervals)
    checker.check('there are at most 3k + 1 cells', few)
    checker.check(
        'the ending ranks of a cell are consecutive, with no wrap', consecutive
    )
    checker.check('the available positions of the cells sum to k M', average)


def confined_words(longest: int) -> list[tuple[tuple[int, ...], dict]]:
    """Return the primitive words, up to rotation, with cycle in [z, 5z/2]."""
    found = []
    for count in range(1, longest + 1):
        for word in product((1, 2), repeat=count):
            if 3**count <= 2 ** sum(word):
                continue
            rotations = [word[d:] + word[:d] for d in range(count)]
            if word != min(rotations) or word in rotations[1:]:
                continue
            numerators, denominator = word_numerators(word)
            if 2 * max(numerators) > 5 * min(numerators):
                continue
            found.append((word, rank_data(numerators, denominator, word)))
    return found


def check_rational_cycles(checker: Checker, quick: bool) -> int:
    """Check 4: sections 3 and 4 on rational cycles; return how many do not rotate."""
    longest = QUICK_WORD_LENGTH if quick else WORD_LENGTH
    found = confined_words(longest)
    rotating = [data for _word, data in found if data['rotates']]
    counts = (len(found), len(rotating))
    checker.check(
        f'words of at most {longest} exponents: the numbers of cycles in '
        '[z, 5z/2] and of those whose ranks rotate are the pinned ones',
        counts == RATIONAL_CYCLES[longest],
        str(counts),
    )
    checker.check(
        'on each of them the normalized points are distinct',
        all(data['distinct'] for _word, data in found),
    )
    checker.check(
        'where the ranks rotate: 2 y_(j+s) = 3 y_j - t_j, identity (3.1)',
        all(rotation_identity(data) for data in rotating),
    )
    checker.check(
        'where the ranks rotate: |log2(y_j / (2z)) - j/K| <= eta, Lemma 3.2',
        all(positions(data) for data in rotating),
    )
    checker.check(
        'where the ranks rotate: the tolls beyond M are 2 and '
        'M/K <= w + eta + 1/K, Lemma 3.3',
        all(available_bound(data) for data in rotating),
    )
    identity = True
    for data in rotating:
        for target in (2, 4):
            clock = clock_for(target * data['least'], data['denominator'])
            identity = identity and endpoint_identity(data, clock)
    checker.check(
        'where the ranks rotate: the endpoint identity of Lemma 4.1 at the clocks with '
        '3^k >= 2z and 3^k >= 4z',
        identity,
    )
    return counts[0] - counts[1]


def check_first_count(checker: Checker, logs: tuple[Fraction, ...]) -> None:
    """Check 5: the constants of Lemma 4.3 and of the first proof of Proposition 5.1."""
    ln2_low, _ln2_high, _ln3_low, _ln3_high = logs
    checker.check('3^12 > 2^19, so alpha > 19/12', 3**12 > 2**19)
    checker.check('5^64 < 4^64 * 3^13, so log3(5/4) < 13/64', 5**64 < 4**64 * 3**13)
    checker.check('2^77 < 3^51, so 6^(13/64) < 3/2', 2**77 < 3**51)
    checker.check(
        '3^19 < 2^31 < 3^20, so z > 2^30 gives a clock of at least 20',
        3**19 < 2**31 < 3**20,
    )
    checker.check('1/ln 2 < 3/2', 3 * ln2_low > 2)
    values = [
        Fraction(27, 8) * k * (k + 1) * Fraction(2, 3) ** k for k in range(1, 300)
    ]
    checker.check(
        '(27/8) k (k + 1) (2/3)^k is largest at k = 4 and 5, where it is 40/3',
        max(values) == values[3] == values[4] == Fraction(40, 3),
    )
    checker.check(
        '(27/8) k (k + 1) (2/3)^k decreases from k = 5 on and is below 1/2 at k = 20',
        all(values[i + 1] < values[i] for i in range(4, 298))
        and values[19] < Fraction(1, 2),
        str(float(values[19])),
    )
    checker.check(
        '9 * 2^(40/3) < 2^17, 9 sqrt 2 < 13 and (9/2) 2^(1/2 + 1/256) < 7',
        9**3 < 2**11 and 2 * 9**2 < 13**2 and 2**129 * 9**256 < 14**256,
    )
    checker.check(
        '1 + 648/19 < 36, 62/19 < 4 and 256 (36 + 4 * 15) < 31867 < 2^15',
        19 + 648 < 36 * 19 and 62 < 4 * 19 and 256 * 96 < ODD_FLOOR < 2**15,
    )
    checker.check(
        'K - 256 (36 + 4 log2 K) increases for K >= 1478, because 1478 ln 2 > 1024',
        1478 * ln2_low > 1024,
    )
    checker.check(
        '8230/(3 ln 2) + 1/3 < 2^12 and 57/(3 ln 2) + 1/3 < 28',
        Fraction(8230) / (3 * ln2_low) + Fraction(1, 3) < 2**12
        and Fraction(57) / (3 * ln2_low) + Fraction(1, 3) < 28,
    )
    checker.check(
        '2^39 < (11/2)^16 and 28^13 < 2^64, so 2^(39/16) < 11/2 and 28^(13/64) < 2',
        2**55 < 11**16 and 28**13 < 2**64,
    )
    checker.check(
        'step 1: 2^(19 h / 32) >= (77/38)(194 + 24 h) at h = 48, and from there on',
        2 ** (19 * 48) * 38**32 >= (77 * (194 + 24 * 48)) ** 32
        and Fraction(19, 32) * ln2_low > Fraction(24, 194 + 24 * 48),
    )
    checker.check(
        'step 2: 2^(19 h / 32) >= (14/19)(110 + 24 h) at h = 71/5, and from there on',
        2 ** (19 * 71) * 95**160 >= (14 * (550 + 24 * 71)) ** 160
        and Fraction(19, 32) * ln2_low > Fraction(24 * 5, 550 + 24 * 71),
    )
    checker.check(
        '2^(71/5) < 18821 < 31867',
        2**71 < 18821**5 and ODD_FLOOR > 18821,
    )
    checker.check(
        'at K = 31867 the left side of step 2 is above 471 and the right side '
        'below 347',
        ODD_FLOOR**19 > 471**32 and Fraction(14 * (110 + 24 * 15), 19) < 347,
    )


def check_tail(checker: Checker, logs: tuple[Fraction, ...]) -> None:
    """Check 6: the comparisons of sections 6 and 8."""
    ln2_low, _ln2_high, _ln3_low, _ln3_high = logs
    checker.check(
        '2^(3 h / 16) >= 2^17 (3 + 4 h) at h = 8192, and from there on',
        2**1536 >= 2**17 * (3 + 4 * 8192)
        and Fraction(3, 16) * ln2_low > Fraction(4, 3 + 4 * 8192),
    )
    checker.check(
        '(ln 2)^2 > 1/4 and ln 2 > 2/3',
        ln2_low**2 > Fraction(1, 4) and ln2_low > Fraction(2, 3),
    )
    checker.check(
        '221 * 125 < 1152 * 24, so (17/18)(13/64) < 24/125', 221 * 125 < 1152 * 24
    )
    checker.check('12^24 < 2^125, so 12^(24/125) < 2', 12**24 < 2**125)
    checker.check('9 + 53 * 24/125 < 20', 9 * 125 + 53 * 24 < 20 * 125)
    checker.check(
        '2^(h/125) >= 2^20 (57 + 6 h) at h = 8192, and from there on',
        2**8192 >= (2**20 * (57 + 6 * 8192)) ** 125
        and Fraction(1, 125) * ln2_low > Fraction(6, 57 + 6 * 8192),
    )


def tree_levels(offset: int, low: int, bound: int, cap: int) -> list[list[Row]]:
    """Walk the tree of the odd z in [low, bound) whose path stays in [z, 5z/2].

    The map is x -> (3x + offset) / 2^v on odd x. A row
    (three, c, two, residue, low, high) stands for the z in [low, high]
    with z = residue (mod 2 two): their paths share one word of exponents
    in {1, 2}, and the last point of the path is (three z + c) / two.
    Level d holds the rows of the words of length d with at least one z.
    The walk stops after the first empty level or at depth cap.
    """
    levels: list[list[Row]] = [[(1, 0, 1, 1, low, bound - 1)]]
    while levels[-1] and len(levels) <= cap:
        following = []
        for three, c, two, _residue, row_low, row_high in levels[-1]:
            for e in (1, 2):
                three_next = 3 * three
                c_next = 3 * c + offset * two
                two_next = two << e
                modulus = 2 * two_next
                residue = (two_next - c_next) * pow(three_next, -1, modulus) % modulus
                low_next, high_next = row_low, row_high
                # the new point is at least z and at most 5z/2: slope * z >= floor
                for slope, floor in (
                    (three_next - two_next, -c_next),
                    (5 * two_next - 2 * three_next, 2 * c_next),
                ):
                    if slope > 0:
                        low_next = max(low_next, -(-floor // slope))
                    elif slope < 0:
                        high_next = min(high_next, (-floor) // (-slope))
                    elif floor > 0:
                        high_next = low_next - 1
                first = low_next + (residue - low_next) % modulus
                if first <= high_next:
                    following.append(
                        (three_next, c_next, two_next, residue, low_next, high_next)
                    )
        levels.append(following)
    return levels


def members(rows: list[Row]) -> list[int]:
    """Return the z of the rows of one level."""
    found = []
    for _three, _c, two, residue, low, high in rows:
        modulus = 2 * two
        first = low + (residue - low) % modulus
        found.extend(range(first, high + 1, modulus))
    return found


def member_count(rows: list[Row]) -> int:
    """Return the number of z in the rows of one level."""
    total = 0
    for _three, _c, two, residue, low, high in rows:
        modulus = 2 * two
        first = low + (residue - low) % modulus
        if first <= high:
            total += (high - first) // modulus + 1
    return total


def confined_depth(offset: int, z: int, cap: int) -> int:
    """Return the number of odd steps from z that stay in [z, 5z/2], at most cap."""
    x = z
    for depth in range(cap):
        x = 3 * x + offset
        while x % 2 == 0:
            x //= 2
        if x < z or 2 * x > 5 * z:
            return depth
    return cap


def single_survivor(bound: int) -> tuple[tuple[int, int, int], list[int], bool]:
    """Return the tree numbers of U below bound, the last members, and persistence."""
    levels = tree_levels(-1, 3, bound, TREE_CAP)
    counts = [member_count(rows) for rows in levels]
    depth = next((d for d, total in enumerate(counts) if total <= 1), len(levels) - 1)
    sizes = [len(rows) for rows in levels[: depth + 1]]
    persists = all(members(rows) == [5] for rows in levels[depth:])
    return (depth, max(sizes), sum(sizes)), members(levels[depth]), persists


def check_second_proof(
    checker: Checker, logs: tuple[Fraction, ...], quick: bool
) -> None:
    """Check 7: the comparisons of section 9 and the tree of confined paths."""
    ln2_low, _ln2_high, _ln3_low, _ln3_high = logs
    checker.check(
        'step 1: 2^(19 h / 32) >= 2^16 * 11 (194 + 24 h)/19 at h = 48, and from '
        'there on',
        2 ** (19 * 48) * 19**32 >= (2**16 * 11 * (194 + 24 * 48)) ** 32
        and Fraction(19, 32) * ln2_low > Fraction(24, 194 + 24 * 48),
    )
    checker.check(
        'step 2: 2^(19 h / 32) >= (26/19)(110 + 24 h) at h = 16, and from there on',
        2**19 * 19**2 >= (26 * (110 + 24 * 16)) ** 2
        and Fraction(19, 32) * ln2_low > Fraction(24, 110 + 24 * 16),
    )
    checker.check('28 * 2^32 < 2^37', 28 * 2**32 < 2**37)
    bound = QUICK_TREE_BOUND if quick else TREE_BOUND
    for limit in (bound, NEEDED_BOUND):
        name = f'2^{limit.bit_length() - 1}'
        found, last, persists = single_survivor(limit)
        checker.check(
            f'the tree of U below {name}: the first depth with one member, the '
            'widest level and the rows through that depth are the pinned ones',
            found == TREE[limit],
            str(found),
        )
        checker.check(
            f'below {name} that member is 5, and it is the only one at every depth '
            f'up to {TREE_CAP}',
            last == [5] and persists,
            str(last),
        )
    small = QUICK_DIRECT_BOUND if quick else DIRECT_BOUND
    levels = tree_levels(-1, 3, small, DIRECT_CAP)
    depths = {z: confined_depth(-1, z, DIRECT_CAP) for z in range(3, small, 2)}
    by_depth: dict[int, list[int]] = {}
    for z, depth in depths.items():
        by_depth.setdefault(depth, []).append(z)
    agree = len(levels) == DIRECT_CAP + 1
    alive: set[int] = set()
    for level in range(DIRECT_CAP, -1, -1):
        alive.update(by_depth.get(level, []))
        agree = agree and set(members(levels[level])) == alive
    checker.check(
        f'below 2^{small.bit_length() - 1} the tree agrees with direct iteration at '
        f'every depth up to {DIRECT_CAP}',
        agree,
    )


def check_controls(
    checker: Checker, logs: tuple[Fraction, ...], quick: bool, unrotated: int
) -> None:
    """Check 8: controls, each of which must fail the conclusion it is named for."""
    bound = QUICK_TREE_BOUND if quick else TREE_BOUND
    sizes = [len(rows) for rows in tree_levels(1, 3, bound, TREE_CAP)]
    found = (len(sizes) - 1, max(sizes), sum(sizes))
    checker.check(
        f'control: with 3x + 1 the tree below 2^{bound.bit_length() - 1} gives the '
        'numbers of L13505',
        found == TREE_PLUS[bound],
        str(found),
    )
    checker.check(
        f'control: the path of 5 under U is confined for {LONG_PATH} steps',
        confined_depth(-1, 5, LONG_PATH) == LONG_PATH,
    )
    checker.check(
        'control: 2^(19 h / 32) < (14/19)(110 + 24 h) at h = 14, so step 2 needs '
        'the floor on K',
        2 ** (19 * 14) * 19**32 < (14 * (110 + 24 * 14)) ** 32,
    )
    checker.check(
        'control: with 13 in the place of 7 the comparison of step 2 does not fail '
        'at K = 31867',
        ODD_FLOOR**19 * 19**32 < (26 * (110 + 24 * 14)) ** 32 and ODD_FLOOR > 2**14,
    )
    checker.check(
        'control: (27/8) k (k + 1) (2/3)^k > 1/2 at k = 19',
        Fraction(27, 8) * 19 * 20 * Fraction(2, 3) ** 19 > Fraction(1, 2),
    )
    checker.check(
        'control: among the rational cycles of check 4 some have ranks that do '
        'not rotate',
        unrotated > 0,
        str(unrotated),
    )
    denominator, least, greatest, clock, starts, ends, quotient = CONTROL
    numerators, found_denominator = word_numerators(CONTROL_WORD)
    count = len(CONTROL_WORD)
    closes = all(
        2**e * numerators[(i + 1) % count] == 3 * x - found_denominator
        for i, (x, e) in enumerate(zip(numerators, CONTROL_WORD))
    )
    data = rank_data(numerators, found_denominator, CONTROL_WORD)
    checker.check(
        'the control cycle closes, with the pinned denominator, least point and '
        'greatest point below 5z/2',
        closes
        and found_denominator == denominator
        and min(numerators) == least
        and max(numerators) == greatest
        and 2 * greatest < 5 * least,
    )
    gaps = [y - x for x, y in pairwise(data['listed'])]
    checker.check(
        'in the control the ranks advance by n - K, identity (3.1) holds and the '
        'normalized list is strictly convex',
        data['rotates']
        and data['shift'] == sum(CONTROL_WORD) - count
        and rotation_identity(data)
        and all(g < h for g, h in pairwise(gaps)),
    )
    available = available_ranks(data)
    checker.check(
        'in the control 3^5 < 2z <= 3^6, and two of the four available ranks have '
        'toll 1',
        clock_for(2 * least, denominator) == clock == 6
        and available == 4
        and data['toll_at'][:4].count(1) == 2
        and set(data['toll_at'][4:]) == {2},
    )
    checker.check(
        'in the control the endpoint identity holds from every starting rank',
        endpoint_identity(data, clock),
    )
    groups = cells(count, data['shift'], available, clock)
    together = any(set(starts) <= set(ranks) for ranks in groups.values())
    words = [toll_word(data, j, clock) for j in starts]
    finish = tuple((j + clock * data['shift']) % count for j in starts)
    difference = data['listed'][finish[1]] - data['listed'][finish[0]]
    checker.check(
        'control: two starting ranks in one cell have the same tolls and endpoints '
        'that differ by 3^6 * 292 / q',
        together
        and words[0] == words[1]
        and finish == ends
        and difference == 3**clock * quotient
        and denominator % 3 != 0,
        f'{words}, {finish}, {difference}',
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    logs = log_enclosures(LOG_BITS)
    check_known_cycles(checker, logs)
    check_small_cycle(checker)
    check_cells(checker)
    unrotated = check_rational_cycles(checker, args.quick)
    check_first_count(checker, logs)
    check_tail(checker, logs)
    check_second_proof(checker, logs, args.quick)
    check_controls(checker, logs, args.quick, unrotated)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
