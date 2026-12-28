#!/usr/bin/env python3
"""Exact checks for L14722 (the narrow cycles of 3x + q).

Notation: q is an odd integer prime to 3, of either sign. U_q sends an
even x to x/2 and an odd x to (3x + q)/2 on the positive integers. A
cycle has least element z, K odd points and n elements, and it is narrow
when its odd points lie in [z, 5z/2]. It is primitive when its elements
are prime to q. On the odd points 2^(e_i) x_(i+1) = 3 x_i + q. A
normalized point is y = t x in [2z, 4z) with the toll t = 2 for x < 2z
and t = 1 otherwise; ranks order the normalized points by size, and
s = n - K. A tight pair is a pair of odd points (x, x') with
x' = 2x + c, where c has the sign of q and 3|c| < |q|. A pair state
(m, c) of two odd points (x, x') says x' = 2^m x + c with m in {0, 1}.
A path from an odd z' is confined for d steps when its first d odd
successors lie in [z', 5z'/2]. The word of exponents (e_0, ..., e_(K-1))
gives a cycle of U_q for q = 2^n - 3^K, and after division by a common
factor a primitive cycle of a divisor of that offset.

What is checked (section numbers are those of the proof page):

 1. Section 2. Each cycle of the list of clause (d) is a cycle of its
    map, is narrow and primitive, and satisfies the step identity, the
    product identity, the sign rule for n ln 2 - K ln 3 and its bound.
    On every narrow cycle met by the program the common factor with q
    is the same at every element. The list has the pinned numbers of
    cycles for each K. Every word gives a cycle with its exponents, and
    the words give narrow primitive cycles with every K up to the
    longest word.
 2. Section 3, the crude count. On model data the confined real words
    of length k number at most (k + 1) 2^((k + 1)/2), and the forward
    and backward words from one point at most 2^ceil(m/2). On every
    narrow test cycle with z > 4|q| the exponents are 1 or 2, the odd
    points have distinct words of length k_0, and
    K <= (k_0 + 1) 2^((k_0 + 1)/2). The constants of clause (b).
 3. Section 4, the order. On every narrow test cycle with z > |q|: the
    numbers 3y + q t increase along the extended list exactly when
    the cycle has no tight pair; when they do, the ranks advance by
    s = n - K, identity (4.1) holds, gcd(s, K) = 1, and the positions
    of Lemma 4.3 and the count of Lemma 4.4 hold. The numbers of test
    cycles of each kind are pinned. Every test cycle with a tight pair
    has z < 27 |q|; this is an observation, not a lemma of the proof.
 4. Section 5. On the same cycles with rotating ranks, the endpoint
    identity at two clocks, and the fact that the floors and tolls at
    the clock k_0 determine the starting rank. The cells on model data.
    The constants of Lemma 5.3.
 5. Section 6. The test cycles are the narrow test cycles that satisfy
    the hypotheses of Lemma 6.2 and the cycles built from the rotations
    by 19/12 and 84/53, repeated up to four times, with tolls 1 chosen
    among the free ranks; most of the built cycles have gcd(n, K) > 1,
    and each of those has a tight pair. On every test cycle: the
    statements of Lemma 6.2, the shape of the cells, the endpoint
    identity of Lemma 6.3, and in every cell the step of Lemma 6.7 from
    equal sums of toll strings to equal sums of endpoints, with the
    inequality between (3/8)^b and the proportion of quadruples. A
    control on unequal sums, and the cycle {5, 11} of U_7 as a control
    of the hypothesis. Lemma 6.5 and its bins on model data. The
    comparisons of Lemmas 6.1, 6.6, 6.7, of Proposition 6.8 and of the
    end of the proof.
 6. Section 7. On every narrow test cycle with z > 4|q|, every pair
    state with |c| <= 2|q| has the predecessor that Lemma 7.1 gives,
    and the tree step with a tolerance fitted to the cycle keeps it.
    From every tight pair of a test cycle the true chain of states is
    in the tree at every depth. The certificate: for every q of the
    range, the tree of pair states with tolerance 2^-10 is empty at a
    pinned depth, and all its states have |c| <= 2|q|. The doubled
    cycles of Proposition 7.4 at six convergents of log2 3: each is a
    narrow primitive cycle with gcd(n, K) = 2 and a tight pair with the
    c of the proposition, the size of q and floor(z / |q|) are pinned,
    and the bounds for z / |q| by K / |n ln 2 - K ln 3| hold. On each,
    the true chain from the tight pair returns to its first state
    after one lap, and a path of the tree follows it for three laps,
    with the tolerance 2^-10 on the cycles with z > 2^12 |q|. The
    cycle at 84/53 is pinned.
 7. Section 8. The comparisons of Proposition 8.1. The certificate: for
    every q of the range, the odd z' with 4|q| < z' < 2^45 |q| whose
    path is confined for 64 steps are the least elements of the listed
    cycles and of their multiples, and so are the least elements at
    most 4|q| found by direct iteration. A separate direct search and
    a comparison of the tree with direct iteration at every depth.
 8. Controls. With q = 1 and q = -1 the tree program gives the numbers
    on file in L13505 and L14721. The cycle of 12 odd points for
    q = -7153 is narrow, primitive and without a tight pair, and its
    ranks rotate. The cycle through 73 for q = -17 has a tight pair,
    its ranks do not rotate, and gcd(n, K) = 2. For q = 2^m - 3 the
    list has the cycle through 1. Three comparisons do not yet fail one
    step earlier.

With --quick the offsets are those with |q| <= 100 in the place of 2000,
the words of check 3 have at most 10 exponents in the place of 16, the
rotation by 84/53 is repeated at most twice in check 5, the doubled
cycles of check 6 stop at 84/53, the direct search stops at 2^12 in the
place of 2^14, and the first control runs below 2^45 in the place of
2^53.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L14722_three_x_plus_q_cycle_spread_five_halves/evidence/main.py

Dependencies: the Python standard library and the repository checker.
The program reads no input and writes no file. Exit status 0 means every
check passed. Integer and fraction arithmetic is exact; ln 2 and ln 3 are
enclosed between two rationals by the series of 2 atanh(1/3) and of
2 atanh(1/5).

The two certificates of the proof are in checks 6 and 7. No narrow cycle
with a least element above 2^20 q^2 is known, so Lemma 5.3 and the count
of section 6 cannot be run on one; the checks of their steps run on the
listed cycles, on the cycles of words and on the built cycles, and the
checks of constants confirm arithmetic. They accompany the proof and do
not replace it.
"""

from __future__ import annotations

import sys
from collections import Counter
from fractions import Fraction
from itertools import pairwise, product
from math import gcd

from tools import Checker, evidence_parser

Row = tuple[int, int, int, int, int, int]
State = tuple[int, int, Fraction, Fraction]

LOG_BITS = 256
OFFSET_BOUND = 2000
QUICK_OFFSET_BOUND = 100
# the narrow primitive cycles of clause (d): q -> odd points, least first
# fmt: off
PRIMITIVE: dict[int, tuple[tuple[int, ...], ...]] = {
    1: ((1,),),
    -1: ((1,), (5, 7)),
    5: ((1,), (23, 37, 29)),
    7: ((5, 11),),
    -11: ((19, 23, 29),),
    13: ((1,), (283, 431, 653, 493, 373), (319, 485, 367, 557, 421)),
    -17: ((73, 101, 143, 103),),
    23: ((7, 11),),
    25: ((17, 19, 41, 37),),
    29: ((1,),),
    37: ((23, 53, 49), (29, 31, 65)),
    47: ((85, 151, 125, 211), (101, 175, 143, 119)),
    -49: ((65, 73, 85, 103),),
    61: ((1,),),
    101: ((37, 53, 65),),
    -115: ((227, 283, 367, 493, 341), (251, 319, 421, 287, 373)),
    119: ((11, 19),),
    125: ((1,),),
    -139: (
        (3155, 4663, 6925, 5159, 7669, 5717, 4253),
        (3443, 5095, 7573, 5645, 4199, 6229, 4637),
        (3479, 5149, 3827, 5671, 8437, 6293, 4685),
        (3767, 5581, 4151, 6157, 4583, 6805, 5069),
    ),
    -145: ((617, 853, 1207, 869, 1231, 887, 629, 871),),
    175: ((101, 239, 223, 211), (143, 151, 157, 323)),
    -179: ((211, 227, 251, 287, 341),),
    -217: ((881, 1213, 1711, 1229, 1735, 1247), (977, 1357, 1927, 1391, 989, 1375)),
    229: ((53, 97, 65),),
    233: ((1907, 2977, 2291, 3553, 2723, 4201, 3209, 2465),),
    253: ((1,),),
    269: ((367, 685, 581, 503, 889), (431, 781, 653, 557, 485)),
    295: ((1213, 1967, 1549, 2471, 1927, 1519),),
    337: ((227, 509, 233, 259, 557, 251, 545, 493),),
    431: ((175, 239, 287, 323),),
    -473: ((697, 809, 977, 1229, 1607, 1087), (745, 881, 1085, 1391, 925, 1151)),
    481: ((353, 385, 409, 427, 881, 781),),
    -485: ((4249, 6131, 4477, 6473, 9467, 6979, 5113, 7427, 5449, 7931, 5827),),
    503: ((19, 35),),
    509: ((1,),),
    -601: ((665, 697, 745, 817, 925, 1087),),
    781: (
        (431, 1037, 973, 925, 889),
        (503, 1145, 527, 1181, 1081),
        (557, 613, 655, 1373, 1225),
        (581, 631, 1337, 599, 1289),
        (653, 685, 709, 727, 1481),
    ),
    -791: ((919, 983, 1079, 1223, 1439, 1763, 2249, 1489),),
    943: ((239, 415, 547, 323),),
    997: ((97, 161, 185),),
    1021: ((1,),),
    -1163: (
        (2491, 3155, 4151, 5645, 3943, 5333, 3709),
        (2683, 3443, 4583, 6293, 4429, 3031, 3965),
        (2707, 3479, 4637, 3187, 4199, 5717, 3997),
        (2899, 3767, 5069, 3511, 4685, 3223, 4253),
    ),
    1201: ((1339, 2609, 2257, 1993, 1795, 3293, 1385),),
    -1241: (
        (5233, 7229, 10223, 7357, 10415, 7501, 10631, 7663, 5437, 7535, 5341,
         7391),
    ),
    1319: ((1549, 2983, 2567, 2255, 2021, 3691), (1805, 3367, 2855, 2471, 2183, 1967)),
    -1417: ((2153, 2521, 3073, 3901, 5143, 3503, 2273, 2701, 3343),),
    1631: (
        (12377, 19381, 29887, 22823, 17525, 27103, 20735, 15959),
        (13529, 21109, 32479, 24767, 18983, 14645, 22783, 17495),
        (14501, 22567, 17333, 26815, 20519, 15797, 24511, 18791),
    ),
    -1675: (
        (2123, 2347, 2683, 3187, 3943, 5077, 3389),
        (2219, 2491, 2899, 3511, 4429, 2903, 3517),
        (2363, 2707, 3223, 3997, 2579, 3031, 3709),
    ),
    1805: ((781, 1037, 1229, 1373, 1481),),
    -1843: (
        (14267, 20479, 29797, 21887, 31909, 23471, 34285, 25253, 18479, 26797,
         19637),
    ),
    1909: (
        (4663, 7949, 6439, 10613, 8437, 6805, 5581),
        (5095, 8597, 6925, 5671, 9461, 7573, 6157),
    ),
    -1931: ((2059, 2123, 2219, 2363, 2579, 2903, 3389),),
    1967: ((415, 803, 547, 451),),
}
# fmt: on
# offset bound -> the number of listed cycles for each K
LIST_COUNTS = {
    OFFSET_BOUND: {
        1: 10,
        2: 5,
        3: 7,
        4: 10,
        5: 13,
        6: 9,
        7: 15,
        8: 7,
        9: 1,
        11: 2,
        12: 1,
    },
    QUICK_OFFSET_BOUND: {1: 6, 2: 3, 3: 4, 4: 5, 5: 2},
}
TREE_SHIFT = 45
TREE_CAP = 64
# offset bound -> (last depth with a member that is not a least element of a
# narrow cycle, widest level, rows of all trees)
TREE = {OFFSET_BOUND: (53, 2052, 15921768), QUICK_OFFSET_BOUND: (44, 1161, 418005)}
PAIR_SLACK = Fraction(1, 2**10)
PAIR_CAP = 40
PAIR_RATIO = 2
PAIR_HEIGHT = 27
# offset bound -> (greatest first empty depth, states of all trees)
PAIR_TREE = {OFFSET_BOUND: (25, 517954), QUICK_OFFSET_BOUND: (9, 1186)}
WORD_LENGTH = 16
QUICK_WORD_LENGTH = 10
# longest word -> (test cycles, those with z > |q|, of the latter those with a
# tight pair, of the latter those whose ranks do not rotate, those with z > 4|q|)
WORD_CYCLES = {
    WORD_LENGTH: (1228, 1195, 829, 829, 281),
    QUICK_WORD_LENGTH: (133, 122, 59, 59, 36),
}
# longest word -> (pair states checked, chains followed from tight pairs)
PAIR_STEPS = {WORD_LENGTH: (18721, 587), QUICK_WORD_LENGTH: (738, 43)}
DIRECT_BOUND = 2**14
QUICK_DIRECT_BOUND = 2**12
AGREE_OFFSETS = 25
AGREE_BOUND = 2**13
ROTATIONS = ((101, 59, 33, 7), (64, 37, 21, 9), (257, 150, 83, 12), (17, 10, 6, 6))
# model data for the crude count: (z, q) with z > 4|q|
MODEL = ((5, 1), (5, -1), (29, 7), (29, -7), (101, 25), (101, -25), (4249, -485))
MODEL_LENGTH = 14
MODEL_POINTS = 16
MODEL_STEPS = 10
# 3x - 1 and 3x + 1, from L14721 and L13505: bound -> tree numbers
TREE_MINUS = {2**53: (42, 2049, 9415), 2**45: (36, 513, 3214)}
TREE_PLUS = {2**53: (41, 2048, 9651), 2**45: (35, 512, 3207)}
CONTROL_WORD = (1, 1, 2, 2, 1, 2, 2, 1, 1, 2, 2, 2)
# the control of L14721: offset, least point, greatest point
CONTROL = (-7153, 1416233, 3366799)
TIGHT = (-17, (73, 101, 143, 103), (73, 143))
# section 6: n'/K' -> the numbers of copies of the rotation by n'/K' whose
# cycles with chosen tolls are test cycles of the cluster lemma
COPIES = {(19, 12): (1, 2, 3, 4), (84, 53): (1, 2, 3, 4)}
QUICK_COPIES = {(19, 12): (1, 2, 3, 4), (84, 53): (1, 2)}
COPY_TRIES = 8
# longest word -> (test cycles under the hypotheses of Lemma 6.2, of those the
# ones with gcd(n, K) > 1, of the latter those with a tight pair, the same
# three numbers for the built cycles, built cycles, pairs of unequal sums of
# toll strings compared in the control, of those the ones with congruent sums
# of endpoints)
CLUSTER_CYCLES = {
    WORD_LENGTH: (23, 6, 6, 50, 39, 39, 50, 7858, 0),
    QUICK_WORD_LENGTH: (15, 6, 6, 34, 23, 23, 34, 1922, 0),
}
CELL_LIMIT = 40
POSITION_BITS = 2**16
# model data for Lemma 6.5: (classes, points in a class, radius, seed)
CLUSTERED = tuple(
    (classes, size, radius, seed)
    for classes in (1, 2, 5, 9, 14)
    for size in (1, 2, 4)
    for radius in (1, 3)
    for seed in (1, 2, 3)
)
# section 7: the convergents n'/K' of log2 3 with a doubled cycle ->
# (the number of binary digits of |q|, floor(z / |q|)) on that cycle
DOUBLED = {
    (8, 5): (13, 23),
    (19, 12): (33, 213),
    (65, 41): (125, 860),
    (84, 53): (161, 6107),
    (485, 306): (962, 71984),
    (1054, 665): (2095, 3663055),
}
QUICK_DOUBLED = ((8, 5), (19, 12), (65, 41), (84, 53))
# the doubled cycle at 84/53: offset, least element, the tight pair (x, x')
DOUBLED_WITNESS = (
    -1565793456925113265436846423769454767917652536873,
    9562610169332541978425276581054704399224026421881549,
    10617359559444601391264618006512949467170615851799373,
)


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


def offsets(bound: int) -> list[int]:
    """Return the odd q prime to 3 with |q| <= bound, of both signs."""
    return [sign * a for a in range(1, bound + 1, 2) if a % 3 for sign in (1, -1)]


def odd_step(x: int, q: int) -> tuple[int, int]:
    """Return the odd point after the odd x and its exponent, or (0, 0)."""
    value = 3 * x + q
    if value <= 0:
        return 0, 0
    e = (value & -value).bit_length() - 1
    return value >> e, e


def fate(z: int, q: int) -> tuple[int, ...] | None:
    """Follow the odd points from z while they stay in [z, 5z/2].

    Return the odd points of the cycle when the path returns to z, the
    empty tuple when it leaves the band, and None when it stays for ever
    without returning.
    """
    seen = {z}
    points = [z]
    x = z
    while True:
        x = odd_step(x, q)[0]
        if x < z or 2 * x > 5 * z:
            return ()
        if x == z:
            return tuple(points)
        if x in seen:
            return None
        seen.add(x)
        points.append(x)


def exponents(points: tuple[int, ...], q: int) -> list[int]:
    """Return the exponents of the odd points of a cycle, in its order."""
    return [odd_step(x, q)[1] for x in points]


def elements(points: tuple[int, ...], q: int) -> list[int]:
    """Return all elements of a cycle, in the order of the map."""
    found = []
    for x in points:
        found.append(x)
        value = (3 * x + q) // 2
        while value % 2 == 0:
            found.append(value)
            value //= 2
    return found


def expected(q: int) -> list[tuple[int, ...]]:
    """Return the narrow cycles of U_q that clauses (a) and (d) predict."""
    size = abs(q)
    found = []
    for g in range(1, size + 1, 2):
        if size % g == 0:
            found.extend(
                tuple(g * x for x in points) for points in PRIMITIVE.get(q // g, ())
            )
    return sorted(found)


def word_cycles(longest: int) -> tuple[list[tuple[int, tuple[int, ...]]], bool]:
    """Return the narrow primitive cycles of the words of at most longest exponents.

    A word is taken when it is below each of its proper rotations. Its
    cycle for the offset 2^n - 3^K is divided by the common factor of
    its points and the offset. The flag says that every such cycle has
    the exponents of its word and one common factor at all its points.
    """
    found = []
    sound = True
    for count in range(1, longest + 1):
        for word in product((1, 2), repeat=count):
            if any(word[i:] + word[:i] <= word for i in range(1, count)):
                continue
            offset = 2 ** sum(word) - 3**count
            x = 0
            partial = 0
            for i, e in enumerate(word):
                x += 3 ** (count - 1 - i) * 2**partial
                partial += e
            points = []
            for e in word:
                points.append(x)
                x, found_e = odd_step(x, offset)
                sound = sound and found_e == e
            sound = sound and x == points[0]
            g = gcd(points[0], abs(offset))
            sound = sound and all(gcd(p, abs(offset)) == g for p in points)
            least = min(points)
            if 2 * max(points) <= 5 * least:
                turn = points.index(least)
                found.append(
                    (offset // g, tuple(p // g for p in points[turn:] + points[:turn]))
                )
    return found, sound


def clock_for(target: int) -> int:
    """Return the least k with 3^k >= target."""
    clock = 0
    while 3**clock < target:
        clock += 1
    return clock


def rank_data(q: int, points: tuple[int, ...]) -> dict:
    """Return the data of sections 4 and 5 for the odd points of a narrow cycle."""
    count = len(points)
    least = points[0]
    words = exponents(points, q)
    tolls = [2 if x < 2 * least else 1 for x in points]
    normalized = [t * x for t, x in zip(tolls, points)]
    order = sorted(range(count), key=normalized.__getitem__)
    rank = {i: r for r, i in enumerate(order)}
    return {
        'offset': q,
        'count': count,
        'period': sum(words),
        'least': least,
        'shift': sum(words) - count,
        'listed': [normalized[i] for i in order],
        'toll_at': [tolls[i] for i in order],
        'next_rank': [rank[(i + 1) % count] for i in order],
    }


def extended(listed: list[int], index: int) -> int:
    """Return y_index of the list extended by y_(j + K) = 2 y_j."""
    count = len(listed)
    return listed[index % count] << (index // count)


def increasing(data: dict) -> bool:
    """Return whether 3y + q t increases along the list extended by one term."""
    steps = [
        3 * y + data['offset'] * t for y, t in zip(data['listed'], data['toll_at'])
    ]
    steps.append(2 * steps[0])
    return all(a < b for a, b in pairwise(steps))


def tight_pairs(q: int, points: tuple[int, ...]) -> list[tuple[int, int]]:
    """Return the pairs (x, x') of odd points with x' = 2x + c, c q > 0, 3|c| < |q|."""
    return [
        (x, other)
        for x in points
        for other in points
        if (other - 2 * x) * q > 0 and 3 * abs(other - 2 * x) < abs(q)
    ]


def rotates(data: dict) -> bool:
    """Return whether the ranks advance by s with 2 y_(j+s) = 3 y_j + q t_j."""
    count, shift = data['count'], data['shift']
    listed, toll_at = data['listed'], data['toll_at']
    return all(
        data['next_rank'][j] == (j + shift) % count
        and 2 * extended(listed, j + shift)
        == 3 * listed[j] + data['offset'] * toll_at[j]
        for j in range(count)
    )


def positions(data: dict) -> bool:
    """Return whether |log2(y_j / (2z)) - j/K| <= eta for every rank, Lemma 4.3.

    With 2^eta the ratio above 1 of 2^n and 3^K, and K-th powers, this is
    2^j small^K (2z)^K <= large^K y_j^K and
    small^K y_j^K <= 2^j large^K (2z)^K.
    """
    count = data['count']
    base = (2 * data['least']) ** count
    powers = sorted((2 ** (data['period'] * count), 3 ** (count * count)))
    small, large = powers
    return all(
        2**j * small * base <= large * y**count
        and small * y**count <= 2**j * large * base
        for j, y in enumerate(data['listed'])
    )


def available_bound(data: dict) -> bool:
    """Return whether the tolls beyond M are 2 and M/K <= w + eta + 1/K, Lemma 4.4.

    The inequality is 2^(M - 1) 4^K small^K <= 5^K large^K.
    """
    count = data['count']
    available = sum(1 for y in data['listed'] if 2 * y <= 5 * data['least'])
    small, large = sorted((2 ** (data['period'] * count), 3 ** (count * count)))
    return (
        set(data['toll_at'][available:]) <= {2}
        and 2 ** (available - 1) * 4**count * small <= 5**count * large
    )


def advances(data: dict, start: int, clock: int) -> list[int]:
    """Return A_0, ..., A_clock for a starting rank."""
    return [i + (start + i * data['shift']) // data['count'] for i in range(clock + 1)]


def toll_word(data: dict, start: int, clock: int) -> tuple[int, ...]:
    """Return the tolls met at times 0, ..., clock - 1 from a starting rank."""
    return tuple(
        data['toll_at'][(start + i * data['shift']) % data['count']]
        for i in range(clock)
    )


def endpoint_identity(data: dict, clock: int) -> bool:
    """Return whether the identity of Lemma 5.1 holds from every starting rank."""
    count, shift = data['count'], data['shift']
    listed = data['listed']
    for j in range(count):
        advance = advances(data, j, clock)
        tolls = toll_word(data, j, clock)
        right = 3**clock * listed[j] + data['offset'] * sum(
            3 ** (clock - 1 - i) * 2 ** advance[i] * tolls[i] for i in range(clock)
        )
        if 2 ** advance[clock] * listed[(j + clock * shift) % count] != right:
            return False
    return True


def determined(data: dict, clock: int) -> bool:
    """Return whether the floors and tolls at a clock determine the starting rank."""
    keys = {
        (tuple(advances(data, j, clock)), toll_word(data, j, clock))
        for j in range(data['count'])
    }
    return len(keys) == data['count']


def cycle_of_word(word: tuple[int, ...]) -> tuple[int, tuple[int, ...]] | None:
    """Return the offset and the odd points, least first, of the cycle of a word.

    The cycle of the word for the offset 2^n - 3^K is divided by the common
    factor of its first point and the offset. The result is None when the
    exponents of the cycle are not those of the word, or when its odd points
    are not distinct.
    """
    count = len(word)
    offset = 2 ** sum(word) - 3**count
    x = 0
    partial = 0
    for i, e in enumerate(word):
        x += 3 ** (count - 1 - i) * 2**partial
        partial += e
    g = gcd(x, abs(offset))
    q, x = offset // g, x // g
    points = []
    for e in word:
        points.append(x)
        x, found_e = odd_step(x, q)
        if found_e != e:
            return None
    if x != points[0] or len(set(points)) != count:
        return None
    turn = points.index(min(points))
    return q, tuple(points[turn:] + points[:turn])


def rotation_word(
    reduced_period: int, reduced_count: int, copies: int, ones: set[int]
) -> tuple[int, ...]:
    """Return the word of copies * K' exponents with toll 1 at the indices of ones.

    The index i has the rank (i n') mod K' and the normalized exponent
    a_i = floor((rank + n') / K'). With u_i = 1 at the indices of ones and
    u_i = 0 elsewhere, the exponent is e_i = a_i + u_i - u_(i+1).
    """
    count = copies * reduced_count
    return tuple(
        (i * reduced_period % reduced_count + reduced_period) // reduced_count
        + (i in ones)
        - ((i + 1) % count in ones)
        for i in range(count)
    )


def free_indices(
    reduced_period: int, reduced_count: int, copies: int, margin: int
) -> list[int]:
    """Return the indices of copies * K' with a rank from 1 to w K' - margin.

    The inequality rank + margin <= K' log2(5/4) is
    4^K' 2^(rank + margin) <= 5^K'.
    """
    return [
        i
        for i in range(copies * reduced_count)
        if i * reduced_period % reduced_count > 0
        and 4**reduced_count * 2 ** (i * reduced_period % reduced_count + margin)
        <= 5**reduced_count
    ]


def built_cycles(
    rotations: dict[tuple[int, int], tuple[int, ...]],
) -> list[tuple[int, tuple[int, ...]]]:
    """Return narrow cycles of words built from rotations with chosen tolls.

    For each rotation n'/K' and each number of copies, the tolls 1 are
    chosen at the free indices of margin 1 by the bits of a fixed linear
    congruential sequence, COPY_TRIES times; the narrow cycles with
    copies * K' distinct odd points are kept.
    """
    found = []
    state = 1
    for (reduced_period, reduced_count), numbers in rotations.items():
        for copies in numbers:
            free = free_indices(reduced_period, reduced_count, copies, 1)
            for _attempt in range(COPY_TRIES):
                ones = set()
                for i in free:
                    state = (6364136223846793005 * state + 1442695040888963407) % 2**64
                    if state >> 63:
                        ones.add(i)
                cycle = cycle_of_word(
                    rotation_word(reduced_period, reduced_count, copies, ones)
                )
                if cycle and 2 * max(cycle[1]) <= 5 * cycle[1][0]:
                    found.append(cycle)
    return sorted(set(found))


def cluster_data(q: int, points: tuple[int, ...]) -> dict | None:
    """Return the data of Lemma 6.2 for the odd points of a narrow cycle, or None.

    None when the hypothesis eta < 1/K' and eta <= 1/2 fails. With 2^eta
    the ratio above 1 of 2^n and 3^K these are large^K' < 2 small^K' and
    large^2 <= 2 small^2. The entry 'lags' holds the numbers m_i - E_i, and
    'available' the number M' of ranks kappa with kappa <= (w + eta) K',
    that is 2^kappa 4^K' small^K' <= 5^K' large^K'.
    """
    count = len(points)
    words = exponents(points, q)
    period = sum(words)
    common = gcd(period, count)
    reduced_count, reduced_period = count // common, period // common
    small, large = sorted((2**period, 3**count))
    small_power, large_power = small**reduced_count, large**reduced_count
    if not (large_power < 2 * small_power and large**2 <= 2 * small**2):
        return None
    lags = []
    ranks = []
    partial = 0
    for i in range(count):
        quotient, rank = divmod(i * reduced_period, reduced_count)
        lags.append(quotient - partial)
        ranks.append(rank)
        partial += words[i]
    tolls = [2 if lag == 0 else 1 for lag in lags]
    ceiling = (5**reduced_count * large_power) // (4**reduced_count * small_power)
    return {
        'offset': q,
        'count': count,
        'period': period,
        'common': common,
        'reduced_count': reduced_count,
        'reduced_period': reduced_period,
        'least': points[0],
        'lags': lags,
        'ranks': ranks,
        'tolls': tolls,
        'points': [t * x for t, x in zip(tolls, points)],
        'available': min(reduced_count, ceiling.bit_length()),
        'powers': (small_power, large_power),
        'separated': large_power**2 <= 2 * small_power**2,
    }


def cluster_structure(data: dict) -> bool:
    """Return whether Lemma 6.2 (i) to (iv) hold, except the positions of (i)."""
    count, common = data['count'], data['common']
    reduced_count, reduced_period = data['reduced_count'], data['reduced_period']
    ranks, tolls, normalized = data['ranks'], data['tolls'], data['points']
    return (
        set(data['lags']) <= {0, 1}
        and len(set(normalized)) == count
        and all(ranks.count(rank) == common for rank in range(reduced_count))
        and all(
            ranks[(i + 1) % count] == (ranks[i] + reduced_period) % reduced_count
            and 2 ** ((ranks[i] + reduced_period) // reduced_count)
            * normalized[(i + 1) % count]
            == 3 * normalized[i] + data['offset'] * tolls[i]
            for i in range(count)
        )
        and all(
            rank < data['available'] for rank, toll in zip(ranks, tolls) if toll == 1
        )
    )


def cluster_positions(data: dict) -> bool:
    """Return whether |log2(Y_i / (2z)) - kappa_i / K'| <= eta at every index.

    With K'-th powers this is small^K' Y^K' <= 2^kappa large^K' (2z)^K' and
    2^kappa small^K' (2z)^K' <= large^K' Y^K'.
    """
    reduced_count = data['reduced_count']
    small_power, large_power = data['powers']
    base = (2 * data['least']) ** reduced_count
    return all(
        small_power * y**reduced_count <= 2**rank * large_power * base
        and 2**rank * small_power * base <= large_power * y**reduced_count
        for rank, y in zip(data['ranks'], data['points'])
    )


def cluster_cells(data: dict) -> tuple[bool, bool, bool, bool, int, int]:
    """Check Lemma 6.3 and the steps of Lemma 6.7 on one cycle.

    Return whether the cells are at most 3k + 1 intervals of ranks with
    consecutive ending ranks; whether the endpoint identity holds from
    every index and the tolls off the available times are 2; whether
    equal sums of toll strings give sums of endpoints that are congruent
    modulo 3^k, and equal when 2 eta <= 1/K'; whether
    (3/8)^b N^4 <= #{quadruples of endpoints with equal sums} on every
    cell of at most CELL_LIMIT indices when 2 eta <= 1/K'; and the numbers
    of pairs of neighbouring keys with unequal sums of toll strings, and of
    those among them with congruent sums of endpoints.
    """
    count, q = data['count'], data['offset']
    reduced_count, reduced_period = data['reduced_count'], data['reduced_period']
    ranks, tolls, normalized = data['ranks'], data['tolls'], data['points']
    clock = clock_for(4 * data['least'])
    modulus = 3**clock
    groups = cells(reduced_count, reduced_period, data['available'], clock)
    shaped = len(groups) <= 3 * clock + 1
    identity = True
    sums = True
    chain = True
    controls = 0
    hits = 0
    for (floors, tests), cell in groups.items():
        ends = [(rank + clock * reduced_period) % reduced_count for rank in cell]
        shaped = (
            shaped
            and cell == list(range(cell[0], cell[0] + len(cell)))
            and ends == list(range(ends[0], ends[0] + len(ends)))
        )
        advance = [0, *floors]
        starts = [i for i in range(count) if cell[0] <= ranks[i] <= cell[-1]]
        whole = len(starts) <= CELL_LIMIT
        starts = starts[:CELL_LIMIT]
        strings = {}
        for i in starts:
            string = tuple(tolls[(i + step) % count] for step in range(clock))
            strings[i] = string
            right = modulus * normalized[i] + q * sum(
                3 ** (clock - 1 - step) * 2 ** advance[step] * string[step]
                for step in range(clock)
            )
            identity = (
                identity
                and 2 ** advance[clock] * normalized[(i + clock) % count] == right
                and all(toll == 2 for toll, test in zip(string, tests) if not test)
            )
        by_sum: dict[tuple[int, ...], list[int]] = {}
        for first in starts:
            for second in starts:
                key = tuple(a + b for a, b in zip(strings[first], strings[second]))
                by_sum.setdefault(key, []).append(
                    normalized[(first + clock) % count]
                    + normalized[(second + clock) % count]
                )
        keys = list(by_sum)
        for key, other in pairwise(keys):
            controls += 1
            hits += (by_sum[key][0] - by_sum[other][0]) % modulus == 0
        for ends_sums in by_sum.values():
            sums = sums and all(
                (value - ends_sums[0]) % modulus == 0 for value in ends_sums
            )
            if data['separated']:
                sums = sums and len(set(ends_sums)) == 1
        if whole and data['separated']:
            equal = sum(
                total**2
                for total in Counter(
                    value for ends_sums in by_sum.values() for value in ends_sums
                ).values()
            )
            chain = (
                chain and 3 ** sum(tests) * len(starts) ** 4 <= 8 ** sum(tests) * equal
            )
    return shaped, identity, sums, chain, controls, hits


def clustered_list(
    classes: int, size: int, radius: int, seed: int
) -> tuple[list[int], list[int]]:
    """Return centers and points of a clustered convex list of integers.

    The gaps of the centers exceed 4 radius and their second differences
    are at least 8 radius. Each class has at most size points within
    radius of its center; when seed is odd they are in arithmetic
    progression, which gives many equal sums.
    """
    state = seed
    centers = [0]
    gap = 4 * radius + 1 + seed
    for _index in range(classes - 1):
        centers.append(centers[-1] + gap)
        state = (1103515245 * state + 12345) % 2**31
        gap += 8 * radius + state % 3
    listed = set()
    for center in centers:
        for index in range(size):
            if seed % 2:
                shift = index - (size - 1) // 2
            else:
                state = (1103515245 * state + 12345) % 2**31
                shift = state % (2 * radius + 1) - radius
            if abs(shift) <= radius:
                listed.add(center + shift)
    return centers, sorted(listed)


def real_words(z: int, q: int, length: int, low: Fraction, high: Fraction) -> list[int]:
    """Count the words whose real paths from [low, high] stay in [z, 5z/2].

    A row (three, c, two, a, b) stands for the real starts u in [a, b]
    whose path with one word of exponents in {1, 2} stays in the band;
    the last point of the path is (three u + c) / two. The entry d of
    the result is the number of words of length d with a nonempty row.
    """
    rows = [(1, 0, 1, low, high)]
    counts = [1 if low <= high else 0]
    for _depth in range(length):
        following = []
        for three, c, two, a, b in rows:
            for e in (1, 2):
                three_next = 3 * three
                c_next = 3 * c + q * two
                two_next = two << e
                a_next = max(a, Fraction(z * two_next - c_next, three_next))
                b_next = min(b, Fraction(5 * z * two_next - 2 * c_next, 2 * three_next))
                if a_next <= b_next:
                    following.append((three_next, c_next, two_next, a_next, b_next))
        rows = following
        counts.append(len(rows))
    return counts


def backward_words(z: int, q: int, end: Fraction, length: int) -> int:
    """Count the words of real paths in [z, 5z/2] that end at a given point."""
    if length == 0:
        return 1
    total = 0
    for e in (1, 2):
        before = (2**e * end - q) / 3
        if z <= before and 2 * before <= 5 * z:
            total += backward_words(z, q, before, length - 1)
    return total


def cells(count: int, shift: int, available: int, clock: int) -> dict[tuple, list[int]]:
    """Group the starting ranks by their floors and availability tests."""
    groups: dict[tuple, list[int]] = {}
    for j in range(count):
        floors = tuple((j + i * shift) // count for i in range(1, clock + 1))
        tests = tuple((j + i * shift) % count < available for i in range(clock))
        groups.setdefault((floors, tests), []).append(j)
    return groups


def pair_predecessors(state: State, q: int, slack: Fraction) -> list[State]:
    """Return the pair states that Lemmas 7.1 and 7.2 allow before a pair state.

    A state (m, c, low, high) stands for two odd points x, x' of a
    narrow cycle with x' = 2^m x + c and x / z in [low, high]. The
    predecessors p, p' have 2^e x = 3p + q and 2^f x' = 3p' + q. With
    m' = m + f - e in {0, 1} the new state is (m', c') for (p, p') with
    3 c' = (2^m' - 1) q + 2^f c; with m' = -1 it is (1, c') for (p', p)
    with 3 c' = q - 4c. The intervals use the tolerance slack.
    """
    m, c, low, high = state
    scale = 2**m
    found = []
    for e in (1, 2):
        for f in (1, 2):
            m_next = m + f - e
            if m_next == 2:
                continue
            triple = (2**m_next - 1) * q + 2**f * c if m_next >= 0 else q - 4 * c
            if triple % 3:
                continue
            c_next = triple // 3
            m_new = max(m_next, 1) if m_next < 0 else m_next
            if c_next == 0 or (c_next + m_new) % 2:
                continue
            a = max(low, Fraction(1), (1 - slack) / scale)
            b = min(high, Fraction(5, 2), (Fraction(5, 2) + slack) / scale)
            if e == 1:
                a = max(a, Fraction(3, 2) - slack)
            else:
                b = min(b, Fraction(15, 8) + slack)
            if f == 1:
                a = max(a, (Fraction(3, 2) - 2 * slack) / scale)
            else:
                b = min(b, (Fraction(15, 8) + 2 * slack) / scale)
            if a > b:
                continue
            factor = Fraction(2**e if m_next >= 0 else 2 ** (f + m), 3)
            a_next = factor * a - slack
            b_next = factor * b + slack
            if b_next < 1 or 2 * a_next > 5:
                continue
            found.append((m_new, c_next, a_next, b_next))
    return found


def pair_roots(q: int) -> list[State]:
    """Return the states of the tight pairs: m = 1, c q > 0, 3|c| < |q|."""
    sign = 1 if q > 0 else -1
    return [
        (1, sign * c, Fraction(1), Fraction(5, 2))
        for c in range(1, abs(q), 2)
        if 3 * c < abs(q)
    ]


def pair_tree(q: int, slack: Fraction, cap: int) -> list[list[State]]:
    """Walk back from the tight pairs, level by level, to the first empty level."""
    levels = [pair_roots(q)]
    while levels[-1] and len(levels) <= cap:
        following: set[State] = set()
        for state in levels[-1]:
            following.update(pair_predecessors(state, q, slack))
        levels.append(sorted(following))
    return levels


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
    """Return the z of the rows of one level, in increasing order."""
    found = []
    for _three, _c, two, residue, low, high in rows:
        modulus = 2 * two
        first = low + (residue - low) % modulus
        found.extend(range(first, high + 1, modulus))
    return sorted(found)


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
        x = odd_step(x, offset)[0]
        if x < z or 2 * x > 5 * z:
            return depth
    return cap


def check_list(
    checker: Checker, logs: tuple[Fraction, ...], bound: int
) -> list[tuple[int, tuple[int, ...]]]:
    """Check 1: the listed cycles and the identities of section 2."""
    ln2_low, ln2_high, ln3_low, ln3_high = logs
    listed = [
        (q, points)
        for q, cycles in PRIMITIVE.items()
        if abs(q) <= bound
        for points in cycles
    ]
    cycles = True
    narrow = True
    primitive = True
    identities = True
    margin = True
    for q, points in listed:
        all_elements = elements(points, q)
        count, period = len(points), len(all_elements)
        step_images = [x // 2 if x % 2 == 0 else (3 * x + q) // 2 for x in all_elements]
        cycles = (
            cycles
            and q % 2 == 1
            and q % 3 != 0
            and len(set(all_elements)) == period
            and step_images == all_elements[1:] + all_elements[:1]
            and min(all_elements) == points[0]
            and points[0] % 2 == 1
        )
        narrow = narrow and 2 * max(points) <= 5 * points[0]
        primitive = primitive and all(gcd(x, abs(q)) == 1 for x in all_elements)
        words = exponents(points, q)
        left = 2**period
        right = 1
        for x in points:
            left *= x
            right *= 3 * x + q
        identities = (
            identities
            and sum(words) == period
            and all(
                2**e * after == 3 * x + q
                for x, e, after in zip(points, words, points[1:] + points[:1])
            )
            and left == right
        )
        # Lambda = n ln 2 - K ln 3 has the sign of q, and |Lambda| < K|q|/(3z - |q|)
        if q > 0:
            lower, upper = (
                period * ln2_low - count * ln3_high,
                period * ln2_high - count * ln3_low,
            )
        else:
            lower, upper = (
                count * ln3_low - period * ln2_high,
                count * ln3_high - period * ln2_low,
            )
        margin = margin and lower > 0
        if 3 * points[0] > abs(q):
            margin = margin and upper < Fraction(count * abs(q), 3 * points[0] - abs(q))
    checker.check(
        'every listed cycle is a cycle of its map, with an odd least element',
        cycles,
    )
    checker.check('every listed cycle has its odd points in [z, 5z/2]', narrow)
    checker.check('every element of a listed cycle is prime to q', primitive)
    checker.check(
        'on every listed cycle 2^(e_i) x_(i+1) = 3 x_i + q, the exponents sum to n, '
        'and 2^n = product of (3 + q/x)',
        identities,
    )
    checker.check(
        'on every listed cycle n ln 2 - K ln 3 has the sign of q, and is below '
        'K|q|/(3z - |q|) in absolute value when 3z > |q|',
        margin,
    )
    counts = dict(sorted(Counter(len(points) for _q, points in listed).items()))
    checker.check(
        f'the list for |q| <= {bound} has the pinned number of cycles for each K',
        counts == LIST_COUNTS[bound],
        str(counts),
    )
    return listed


def check_crude_count(
    checker: Checker,
    logs: tuple[Fraction, ...],
    tests: list[tuple[int, tuple[int, ...]]],
) -> None:
    """Check 2: the crude count of section 3 and the constants of clause (b)."""
    ln2_low, _ln2_high, _ln3_low, _ln3_high = logs
    words_few = True
    forward_few = True
    backward_few = True
    for z, q in MODEL:
        counts = real_words(z, q, MODEL_LENGTH, Fraction(z), Fraction(5 * z, 2))
        words_few = words_few and all(
            total**2 <= (k + 1) ** 2 * 2 ** (k + 1) for k, total in enumerate(counts)
        )
        for i in range(MODEL_POINTS + 1):
            point = z + Fraction(3 * z * i, 2 * MODEL_POINTS)
            forward = real_words(z, q, MODEL_STEPS, point, point)
            forward_few = forward_few and all(
                total <= 2 ** ((m + 1) // 2) for m, total in enumerate(forward)
            )
            backward_few = backward_few and all(
                backward_words(z, q, point, m) <= 2 ** ((m + 1) // 2)
                for m in range(MODEL_STEPS + 1)
            )
    checker.check(
        'model data: the confined real words of length k number at most '
        '(k + 1) 2^((k + 1)/2)',
        words_few,
    )
    checker.check(
        'model data: the confined forward words of length m from one point number '
        'at most 2^ceil(m/2)',
        forward_few,
    )
    checker.check(
        'model data: the confined backward words of length m to one point number '
        'at most 2^ceil(m/2)',
        backward_few,
    )
    small_exponents = True
    distinct = True
    bounded = True
    used = 0
    for q, points in tests:
        if points[0] <= 4 * abs(q):
            continue
        used += 1
        count = len(points)
        words = exponents(points, q)
        small_exponents = small_exponents and set(words) <= {1, 2}
        clock = clock_for(2 * points[0])
        read = {
            tuple(words[(i + d) % count] for d in range(clock)) for i in range(count)
        }
        distinct = distinct and len(read) == count
        bounded = bounded and count**2 <= (clock + 1) ** 2 * 2 ** (clock + 1)
    checker.check(
        'on every narrow test cycle with z > 4|q| the exponents are 1 or 2',
        small_exponents and used > 0,
    )
    checker.check(
        'on those cycles the odd points have distinct words of length k_0',
        distinct,
    )
    checker.check('on those cycles K <= (k_0 + 1) 2^((k_0 + 1)/2)', bounded)
    checker.check('3^12 > 2^19, so alpha > 19/12 and log9 2 < 6/19', 3**12 > 2**19)
    checker.check(
        '8230/(3 ln 2) + 1/3 < 2^12 and 57/(3 ln 2) + 1/3 < 28',
        Fraction(8230, 1) / (3 * ln2_low) + Fraction(1, 3) < 2**12
        and Fraction(57, 1) / (3 * ln2_low) + Fraction(1, 3) < 28,
    )
    checker.check(
        '2 + (12/19)(13 + L + 2h) = (194 + 12 L + 24 h)/19, and '
        '1 + 6 (13 + L + 2h)/19 = (97 + 6 L + 12 h)/19',
        2 * 19 + 12 * 13 == 194 and 19 + 6 * 13 == 97,
    )
    checker.check(
        '2^134 >= 54^19, 54 * 19 >= 986 and 54 ln 2 > 36: the comparison of clause '
        '(b) fails from h = 33 + log2 |q| on',
        2**134 >= 54**19 and 54 * 19 >= 986 and 54 * ln2_low > 36,
    )
    checker.check(
        'directly: 2^(134 + L) 19^19 >= (986 + 36 L)^19 for the integers '
        '0 <= L <= 8192',
        all(
            2 ** (134 + level) * 19**19 >= (986 + 36 * level) ** 19
            for level in range(8193)
        ),
    )


def check_order(
    checker: Checker, tests: list[tuple[int, tuple[int, ...]]], longest: int
) -> tuple[list[dict], tuple[int, ...]]:
    """Check 3: the order of section 4 on the narrow test cycles."""
    large = 0
    with_pair = 0
    unrotated = 0
    larger = 0
    equivalent = True
    rotation = True
    coprime = True
    placed = True
    available = True
    unrotated_have_pairs = True
    pairs_low = True
    rotating = []
    for q, points in tests:
        if points[0] > 4 * abs(q):
            larger += 1
        if points[0] <= abs(q):
            continue
        large += 1
        data = rank_data(q, points)
        pairs = tight_pairs(q, points)
        with_pair += bool(pairs)
        pairs_low = pairs_low and (not pairs or points[0] < PAIR_HEIGHT * abs(q))
        equivalent = equivalent and increasing(data) == (not pairs)
        turns = rotates(data)
        unrotated += not turns
        if not pairs:
            rotation = rotation and turns
        unrotated_have_pairs = unrotated_have_pairs and (turns or bool(pairs))
        if turns:
            rotating.append(data)
            coprime = coprime and gcd(data['shift'], data['count']) == 1
            placed = placed and positions(data)
            available = available and available_bound(data)
    found = (len(tests), large, with_pair, unrotated, larger)
    checker.check(
        f'the narrow primitive cycles of the words of at most {longest} exponents, '
        'with the listed cycles: the numbers of test cycles are the pinned ones',
        found == WORD_CYCLES[longest],
        str(found),
    )
    checker.check(
        'on every test cycle with z > |q|: 3y + q t increases along the extended '
        'list exactly when there is no tight pair',
        equivalent,
    )
    checker.check(
        'on every such cycle without a tight pair the ranks advance by s = n - K, '
        'and 2 y_(j+s) = 3 y_j + q t_j',
        rotation,
    )
    checker.check(
        'every such cycle whose ranks do not rotate has a tight pair',
        unrotated_have_pairs,
    )
    checker.check(
        f'observed: every test cycle with a tight pair has z < {PAIR_HEIGHT} |q|',
        pairs_low,
    )
    checker.check('gcd(s, K) = 1 on every cycle with rotating ranks', coprime)
    checker.check('Lemma 4.3: |log2(y_j/(2z)) - j/K| <= eta on those cycles', placed)
    checker.check(
        'Lemma 4.4: the tolls beyond M are 2 and M/K <= w + eta + 1/K on those cycles',
        available,
    )
    return rotating, found


def check_first_count(
    checker: Checker, logs: tuple[Fraction, ...], rotating: list[dict]
) -> None:
    """Check 4: section 5 on the rotating cycles, the cells, and the constants."""
    ln2_low, _ln2_high, _ln3_low, _ln3_high = logs
    endpoints = True
    fixed = True
    for data in rotating:
        first = clock_for(2 * data['least'])
        second = clock_for(4 * data['least'])
        endpoints = endpoints and all(
            endpoint_identity(data, clock) for clock in (first, second)
        )
        fixed = fixed and determined(data, first)
    checker.check(
        'Lemma 5.1: the endpoint identity at the clocks ceil(log3(2z)) and '
        'ceil(log3(4z)), on every test cycle with rotating ranks',
        endpoints,
    )
    checker.check(
        'on those cycles the floors and tolls at the clock k_0 determine the '
        'starting rank',
        fixed,
    )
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
        'model data: the cells are at most 3k + 1 intervals of starting ranks, and '
        'the k floors alone give at most k + 1 classes',
        floors_few and intervals and few,
    )
    checker.check(
        'model data: the ending ranks of a cell are consecutive, and the available '
        'positions of the cells sum to k M',
        consecutive and average,
    )
    checker.check('5^64 < 4^64 * 3^13, so log3(5/4) < 13/64', 5**64 < 4**64 * 3**13)
    checker.check('2^77 < 3^51, so 6^(13/64) < 3/2', 2**77 < 3**51)
    checker.check('1/ln 2 < 3/2', 3 * ln2_low > 2)
    checker.check('81 * 12 < 32^2, so (9/16) sqrt(12) < 2', 81 * 12 < 32**2)
    checker.check(
        'psi(k) = 2^-9 k (k + 1) (2/3)^(k/2) increases up to k = 9 and decreases '
        'from there on',
        all(2 * (k + 2) ** 2 > 3 * k**2 for k in range(1, 9))
        and all(2 * (k + 2) ** 2 < 3 * k**2 for k in range(9, 10**4))
        and 2 * (1 + Fraction(2, 9)) ** 2 < 3,
    )
    checker.check(
        'psi(9)^2 < 1/256, so k_0 eta < 1/16',
        Fraction(9 * 10, 2**9) ** 2 * Fraction(2, 3) ** 9 < Fraction(1, 256),
    )
    checker.check('19^16 > 2 * 18^16, so 9 * 2^(1/16) < 19/2', 19**16 > 2 * 18**16)


def check_clusters(
    checker: Checker,
    logs: tuple[Fraction, ...],
    tests: list[tuple[int, tuple[int, ...]]],
    longest: int,
    quick: bool,
) -> None:
    """Check 5: the clusters, the cells and the comparisons of section 6."""
    ln2_low, _ln2_high, _ln3_low, _ln3_high = logs
    built = built_cycles(QUICK_COPIES if quick else COPIES)
    numbers = []
    structure = True
    placed = True
    shaped = True
    identity = True
    sums = True
    chain = True
    controls = 0
    hits = 0
    for cycles in (tests, built):
        used = 0
        common = 0
        pairs = 0
        for q, points in cycles:
            data = cluster_data(q, points)
            if data is None:
                continue
            used += 1
            common += data['common'] > 1
            pairs += data['common'] > 1 and bool(tight_pairs(q, points))
            structure = structure and cluster_structure(data)
            placed = placed and cluster_positions(data)
            found = cluster_cells(data)
            shaped = shaped and found[0]
            identity = identity and found[1]
            sums = sums and found[2]
            chain = chain and found[3]
            controls += found[4]
            hits += found[5]
        numbers += [used, common, pairs]
    found_numbers = (*numbers, len(built), controls, hits)
    checker.check(
        'the test cycles and the cycles built from rotations with chosen tolls '
        "that satisfy eta < 1/K' and eta <= 1/2, those among them with "
        'gcd(n, K) > 1, and the pairs of the control, number the pinned ones',
        found_numbers == CLUSTER_CYCLES[longest],
        str(found_numbers),
    )
    checker.check(
        'Lemma 6.2: on those cycles m_i - E_i is 0 or 1, the normalized points are '
        "distinct, each rank has gcd(n, K) indices, the ranks advance by n', "
        "2^(a_i) Y_(i+1) = 3 Y_i + q T_i, and the toll 1 occurs at the first M' "
        'ranks only',
        structure,
    )
    checker.check(
        "Lemma 6.2 (i): |log2(Y_i / (2z)) - kappa_i / K'| <= eta on those cycles",
        placed,
    )
    checker.check(
        'on those cycles the cells of the clock k = ceil(log3(4z)) are at most '
        '3k + 1 intervals of ranks, with consecutive ending ranks',
        shaped,
    )
    checker.check(
        'Lemma 6.3: the endpoint identity at that clock from every index of a cell, '
        'and the tolls off the available times are 2',
        identity,
    )
    checker.check(
        'Lemma 6.7: in a cell, equal sums of toll strings give sums of endpoints '
        "that are congruent modulo 3^k, and equal when 2 eta <= 1/K'",
        sums,
    )
    checker.check(
        "Lemma 6.7: on every whole cell with 2 eta <= 1/K', (3/8)^b is at most the "
        'proportion of the quadruples of endpoints with equal sums',
        chain,
    )
    checker.check(
        'control: no pair of unequal sums of toll strings that was compared has '
        'congruent sums of endpoints',
        controls > 0 and hits == 0,
        str((controls, hits)),
    )
    small, large = sorted((2**4, 3**2))
    checker.check(
        "control: the cycle of U_7 through 5 and 11 has K' = 1 and "
        "1/2 < eta < 1/K', so it is outside Lemma 6.2",
        fate(5, 7) == (5, 11)
        and gcd(4, 2) == 2
        and small < large < 2 * small
        and large**2 > 2 * small**2
        and cluster_data(7, (5, 11)) is None,
    )
    few = True
    bins_few = True
    for classes, size, radius, seed in CLUSTERED:
        centers, listed = clustered_list(classes, size, radius, seed)
        convex = all(b - a > 4 * radius for a, b in pairwise(centers)) and all(
            c - 2 * b + a >= 8 * radius
            for a, b, c in zip(centers, centers[1:], centers[2:])
        )
        by_class = Counter(
            min(range(classes), key=lambda j, p=p: abs(p - centers[j])) for p in listed
        )
        near = all(min(abs(p - c) for c in centers) <= radius for p in listed)
        totals = Counter(a + b for a in listed for b in listed)
        equal = sum(total**2 for total in totals.values())
        few = (
            few
            and convex
            and near
            and max(by_class.values()) <= size
            and equal**2 <= 192**2 * size**6 * classes**5
        )
        bins = Counter((a + b) // (4 * radius) for a in centers for b in centers)
        squares = sum(total**2 for total in bins.values())
        adjacent = sum(
            total * (bins[index - 1] + total + bins[index + 1])
            for index, total in list(bins.items())
        )
        bins_few = (
            bins_few and squares**2 <= 64**2 * classes**5 and adjacent <= 3 * squares
        )
    checker.check(
        "model data: a clustered convex list with N' classes of at most G points "
        "has at most 192 G^3 N'^(5/2) quadruples with equal pair sums",
        few,
    )
    checker.check(
        'model data: the bins of the pairs of classes have sum of R^2 at most '
        "64 N'^(5/2), and the pairs of pairs in equal or adjacent bins number at "
        'most three times that sum',
        bins_few,
    )
    checker.check(
        'Lemma 6.1: 3 * 2^128 + 1 < 2^8192, 170 < 9 * 19, 291 * 16 < 31 * 152, and '
        '2^(h/32) >= 2^(9/2) (9 + 2h) at h = 8192 and from there on',
        3 * 2**128 + 1 < 2**8192
        and 2 * 19 + 12 * 11 == 170
        and 170 < 9 * 19
        and 12 * 97 == 4 * 291
        and 19 * 32 == 4 * 152
        and 291 * 16 < 31 * 152
        and 2**512 >= 2**9 * (9 + 2 * 8192) ** 2
        and Fraction(1, 32) * ln2_low > Fraction(2, 9 + 2 * 8192),
    )
    checker.check(
        'Lemma 6.1: 9 < 2^4, so eta < 2^-10 K^-2; Lemma 6.2: 5^2 < 2^5, so '
        'log2(5/2) + 1/2 < 2',
        9 < 2**4 and 5**2 < 2**5,
    )
    checker.check(
        'Lemma 6.6: 18 * 8192 - 258 > 31 * 4748, 5 * 4748 > 258, and '
        '57 + 7 * 4748 < 2^4748',
        18 * 8192 - 258 > 31 * 4748 and 5 * 4748 > 258 and 57 + 7 * 4748 < 2**4748,
    )
    checker.check(
        'Lemma 6.7: ln 2 > 8 * 2^-10, (ln 2)^2 > 12/25 > 16 * 2^-10, and 192^2 < 34^3',
        ln2_low > Fraction(8, 2**10)
        and ln2_low**2 > Fraction(12, 25) > Fraction(16, 2**10)
        and 192**2 < 34**3,
    )
    checker.check(
        '221 * 125 < 1152 * 24, so (17/18)(13/64) < 24/125', 221 * 125 < 1152 * 24
    )
    checker.check('12^24 < 2^125, so 12^(24/125) < 2', 12**24 < 2**125)
    checker.check(
        'Proposition 6.8: 34 * 3 * 8 = 816; the end: 816^125 < 2^(20 * 125 - 53 * 24), '
        '(31/6)(24/125) = 124/125, (24/125)/64 = 3/1000 and 1/125 - 3/1000 = 1/200',
        34 * 3 * 8 == 816
        and 816**125 < 2 ** (20 * 125 - 53 * 24)
        and Fraction(31, 6) * Fraction(24, 125) == Fraction(124, 125)
        and Fraction(24, 125) / 64 == Fraction(3, 1000)
        and Fraction(1, 125) - Fraction(3, 1000) == Fraction(1, 200),
    )
    checker.check(
        'the end: 2^(h/200) >= 2^20 (57 + 7 h) at h = 8192, and from there on',
        2**8192 >= (2**20 * (57 + 7 * 8192)) ** 200
        and Fraction(1, 200) * ln2_low > Fraction(7, 57 + 7 * 8192),
    )


def true_predecessor(
    q: int, points: tuple[int, ...], first: int, second: int, m: int
) -> tuple[int, int, int, int] | None:
    """Return (m', c', index, index') before the pair state of two odd points.

    The points are given by their indices in the cycle, and the result
    names the new pair in the order of its state, or None when the
    exponents give m + f - e = 2.
    """
    count = len(points)
    before, other = (first - 1) % count, (second - 1) % count
    e = odd_step(points[before], q)[1]
    f = odd_step(points[other], q)[1]
    m_next = m + f - e
    if m_next == 2:
        return None
    if m_next < 0:
        return 1, points[before] - 2 * points[other], other, before
    return m_next, points[other] - 2**m_next * points[before], before, other


def true_chain(
    q: int, points: tuple[int, ...], x: int, other: int, steps: int
) -> list[tuple[int, int, int, int]] | None:
    """Return the pair states (m, c, index, index') met going back from (x, other).

    The chain starts at the state (1, other - 2x) and has steps + 1 states,
    or it is None when some step back has m + f - e = 2.
    """
    chain = [(1, other - 2 * x, points.index(x), points.index(other))]
    for _step in range(steps):
        m, _c, first, second = chain[-1]
        truth = true_predecessor(q, points, first, second, m)
        if truth is None:
            return None
        chain.append(truth)
    return chain


def chain_in_tree(
    q: int,
    points: tuple[int, ...],
    chain: list[tuple[int, int, int, int]],
    slack: Fraction,
) -> bool:
    """Return whether every state of a chain is in the tree grown from its root."""
    least = points[0]
    level = [(1, chain[0][1], Fraction(1), Fraction(5, 2))]
    for m, c, first, _second in chain:
        place = Fraction(points[first], least)
        if not any(
            (m, c) == (m_found, c_found) and a <= place <= b
            for m_found, c_found, a, b in level
        ):
            return False
        following: set[State] = set()
        for found in level:
            following.update(pair_predecessors(found, q, slack))
        level = sorted(following)
    return True


def chain_followed(
    q: int,
    points: tuple[int, ...],
    chain: list[tuple[int, int, int, int]],
    slack: Fraction,
) -> bool:
    """Return whether one path of the tree from the root follows a chain.

    The path keeps one state of the tree at each depth, with the pair
    (m, c) of the chain and an interval that contains the true position,
    so the levels are not listed in full.
    """
    least = points[0]
    state = (1, chain[0][1], Fraction(1), Fraction(5, 2))
    for m, c, first, _second in chain[1:]:
        place = Fraction(points[first], least)
        following = [
            found
            for found in pair_predecessors(state, q, slack)
            if (m, c) == found[:2] and found[2] <= place <= found[3]
        ]
        if not following:
            return False
        state = following[0]
    return True


def check_pairs(
    checker: Checker, tests: list[tuple[int, tuple[int, ...]]], bound: int, longest: int
) -> None:
    """Check 6: the pair states of section 7 and the first certificate."""
    formula = True
    kept = True
    chains_kept = True
    steps = 0
    chains = 0
    for q, points in tests:
        least = points[0]
        if least <= 4 * abs(q):
            continue
        count = len(points)
        for first, second, m in product(range(count), range(count), (0, 1)):
            c = points[second] - 2**m * points[first]
            if first == second or c == 0 or abs(c) > PAIR_RATIO * abs(q):
                continue
            steps += 1
            truth = true_predecessor(q, points, first, second, m)
            if truth is None:
                formula = False
                continue
            m_new, c_new, new_first, _new_second = truth
            slack = Fraction(5 * abs(q), 2 * least)
            place = Fraction(points[first], least)
            allowed = pair_predecessors((m, c, place, place), q, slack)
            new_place = Fraction(points[new_first], least)
            kept = kept and any(
                (m_new, c_new) == (m_found, c_found) and a <= new_place <= b
                for m_found, c_found, a, b in allowed
            )
        for x, other in tight_pairs(q, points):
            # follow the true chain for three laps, then compare with the tree
            chains += 1
            chain = true_chain(q, points, x, other, 3 * count)
            if chain is None:
                chains_kept = False
                continue
            widest = max(abs(c) for _m, c, _first, _second in chain)
            slack = Fraction(5 * max(abs(q), widest), 2 * least)
            chains_kept = chains_kept and chain_in_tree(q, points, chain, slack)
    checker.check(
        'Lemma 7.1: on every narrow test cycle with z > 4|q|, no pair state with '
        '|c| <= 2|q| has m + f - e = 2',
        formula,
    )
    checker.check(
        'Lemmas 7.1 and 7.2: the tree step, with the tolerance 5|q|/(2z), keeps the '
        'true predecessor of every such pair state, with its position',
        kept,
    )
    checker.check(
        'from every tight pair of a test cycle with z > 4|q| the true chain of '
        'pair states is in the tree at every depth, for three laps',
        chains_kept,
    )
    found = (steps, chains)
    checker.check(
        'the numbers of pair states and of chains checked are the pinned ones',
        found == PAIR_STEPS[longest],
        str(found),
    )
    deepest = 0
    total = 0
    empty = True
    small = True
    for q in offsets(bound):
        levels = pair_tree(q, PAIR_SLACK, PAIR_CAP)
        empty = empty and not levels[-1]
        deepest = max(deepest, len(levels) - 1)
        total += sum(len(level) for level in levels)
        small = small and all(
            abs(c) <= PAIR_RATIO * abs(q) for level in levels for _m, c, _a, _b in level
        )
    checker.check(
        f'the certificate of section 7: for every q with |q| <= {bound} the tree of '
        'pair states with the tolerance 2^-10 becomes empty',
        empty,
    )
    checker.check(
        'every state of those trees has |c| <= 2|q|',
        small,
    )
    checker.check(
        'the greatest first empty depth and the number of states are the pinned ones',
        (deepest, total) == PAIR_TREE[bound],
        str((deepest, total)),
    )
    checker.check(
        'the tolerance covers the least elements from 2^12 |q| on: 5/(2 * 2^12) '
        '<= 2^-10',
        Fraction(5, 2 * 2**12) <= PAIR_SLACK,
    )


def check_doubled(
    checker: Checker,
    logs: tuple[Fraction, ...],
    tests: list[tuple[int, tuple[int, ...]]],
    quick: bool,
) -> None:
    """Check 6, second part: the doubled cycles and Proposition 7.4."""
    ln2_low, ln2_high, ln3_low, ln3_high = logs
    cycles = True
    structure = True
    formula = True
    heights = True
    followed = True
    lemma_used = []
    high = 0
    witness = None
    doubled = []
    for reduced_period, reduced_count in QUICK_DOUBLED if quick else DOUBLED:
        # the toll 1 at the index of the first half whose rank is nearest to 4K'/25
        target = max(1, 4 * reduced_count // 25)
        index = min(
            free_indices(reduced_period, reduced_count, 1, 0),
            key=lambda i: abs(i * reduced_period % reduced_count - target),
        )
        cycle = cycle_of_word(rotation_word(reduced_period, reduced_count, 2, {index}))
        if cycle is None:
            cycles = False
            continue
        q, points = cycle
        least = points[0]
        doubled.append(cycle)
        cycles = (
            cycles
            and q % 2 == 1
            and q % 3 != 0
            and fate(least, q) == points
            and len(points) == 2 * reduced_count
            and sum(exponents(points, q)) == 2 * reduced_period
            and gcd(least, abs(q)) == 1
        )
        pairs = tight_pairs(q, points)
        formula = formula and any(
            (other - 2 * x) * (2**reduced_period + 3**reduced_count)
            == q * 3 ** (reduced_count - 1)
            for x, other in pairs
        )
        heights = (
            heights
            and (abs(q).bit_length(), least // abs(q))
            == DOUBLED[reduced_period, reduced_count]
        )
        high += least > 2**12 * abs(q)
        # the true chain from the tight pair, for three laps
        chain = (
            true_chain(q, points, *pairs[0], 3 * len(points))
            if len(pairs) == 1
            else None
        )
        followed = (
            followed
            and chain is not None
            and chain[len(points)] == chain[0]
            and all(5 * abs(c) < abs(q) for _m, c, _first, _second in chain)
            and chain_followed(
                q, points, chain, max(PAIR_SLACK, Fraction(5 * abs(q), 2 * least))
            )
        )
        data = cluster_data(q, points)
        lemma_used.append(data is not None)
        if data is not None:
            differ = [
                i
                for i in range(reduced_count)
                if data['tolls'][i] != data['tolls'][i + reduced_count]
            ]
            structure = (
                structure
                and cluster_structure(data)
                and data['common'] == 2
                and len(differ) == 1
                and (
                    2 * reduced_count * max(points).bit_length() > POSITION_BITS
                    or cluster_positions(data)
                )
            )
        if (reduced_period, reduced_count) == (84, 53):
            witness = (q, points, pairs)
    checker.check(
        "for each convergent n'/K' of the list, the word of 2K' exponents of the "
        "rotation with one toll 1 gives a narrow primitive cycle of U_q with 2K' odd "
        "points and 2n' elements, and the path of z returns to z",
        cycles,
    )
    checker.check(
        'Lemma 6.2 holds on each of them that satisfies its hypothesis, with '
        "gcd(n, K) = 2 and tolls that differ at one index below K'; the "
        'hypothesis fails at 65/41 only',
        structure
        and lemma_used
        == [key != (65, 41) for key in (QUICK_DOUBLED if quick else DOUBLED)],
        str(lemma_used),
    )
    checker.check(
        'Proposition 7.4: each of them has a tight pair with '
        "c (2^n' + 3^K') = q 3^(K' - 1)",
        formula,
    )
    checker.check(
        'the number of binary digits of |q| and floor(z / |q|) on those cycles are '
        'the pinned numbers, and the cycles from 84/53 on have z > 2^12 |q|',
        heights and high == len(doubled) - 3,
        str([(abs(q).bit_length(), points[0] // abs(q)) for q, points in doubled]),
    )
    law = True
    for q, points in tests + doubled:
        least, count, size = points[0], len(points), abs(q)
        if 3 * least <= size:
            continue
        period = sum(exponents(points, q))
        sign = 1 if q > 0 else -1
        lower = sign * (period * (ln2_low if q > 0 else ln2_high)) - sign * (
            count * (ln3_high if q > 0 else ln3_low)
        )
        upper = sign * (period * (ln2_high if q > 0 else ln2_low)) - sign * (
            count * (ln3_low if q > 0 else ln3_high)
        )
        law = (
            law
            and 0 < lower <= upper
            and Fraction(2, 15) * (count / lower - 1) <= Fraction(least, size)
            and Fraction(least, size) < count / (3 * upper) + Fraction(1, 3)
        )
    checker.check(
        'on every narrow test cycle and doubled cycle with 3z > |q|: '
        '(2/15)(K/|Lambda| - 1) <= z/|q| < K/(3 |Lambda|) + 1/3',
        law,
    )
    checker.check(
        'each of them has one tight pair; the true chain of pair states from that '
        "pair returns to its first state after 2K' steps, has 5|c| < |q| for three "
        'laps, and is followed to that depth by a path of the tree of pair states '
        'with the tolerance 2^-10, or 5|q|/(2z) when that is larger',
        followed,
    )
    checker.check(
        'the doubled cycle at 84/53 is the pinned one, with 106 odd points and '
        '5|q|/(2z) < 2^-10',
        witness is not None
        and len(witness[1]) == 106
        and (witness[0], witness[1][0], witness[2][0][0]) == DOUBLED_WITNESS
        and Fraction(5 * abs(witness[0]), 2 * witness[1][0]) < PAIR_SLACK,
    )


def check_classification(
    checker: Checker,
    logs: tuple[Fraction, ...],
    listed: list[tuple[int, tuple[int, ...]]],
    bound: int,
    quick: bool,
) -> None:
    """Check 7: the comparisons of section 8 and the second certificate."""
    ln2_low, _ln2_high, _ln3_low, _ln3_high = logs
    checker.check(
        'every |q| of the range is below 2^11, and 2000^64 < 2^8192',
        bound < 2**11 and OFFSET_BOUND**64 < 2**8192,
    )
    checker.check('2^55 < 11^16, so 2^(39/16) < 11/2', 2**55 < 11**16)
    checker.check('28^13 < 2^64, so 28^(13/64) < 2', 28**13 < 2**64)
    checker.check(
        '2 + (12/19)(6 + L + 2h) = (110 + 12 L + 24 h)/19',
        2 * 19 + 12 * 6 == 110,
    )
    checker.check(
        'step 1: 2^(19 h / 32) >= (11/4)(194 + 12 L + 24 h) 2^(13 L / 64) at '
        'L = 11 and h = 48, and from there on',
        2 ** (64 * 19 * 48 // 32 - 13 * 11) * 4**64
        >= (11 * (194 + 132 + 24 * 48)) ** 64
        and Fraction(19, 32) * ln2_low > Fraction(24, 194 + 132 + 24 * 48),
    )
    checker.check(
        'step 2: 2^(19 h / 32) >= (110 + 12 L + 24 h) 2^(13 L / 64) at L = 11 and '
        'h = 20, and from there on',
        2 ** (64 * 19 * 20 // 32 - 13 * 11) >= (110 + 132 + 24 * 20) ** 64
        and Fraction(19, 32) * ln2_low > Fraction(24, 110 + 132 + 24 * 20),
    )
    checker.check(
        '28 * 2^40 < 2^45 and 2^20 * 2000 < 2^45',
        28 * 2**40 < 2**45 and 2**20 * OFFSET_BOUND < 2**45,
    )
    in_tree = True
    in_small = True
    are_cycles = True
    last_other = 0
    widest = 0
    rows = 0
    found_cycles: dict[int, list[tuple[int, ...]]] = {}
    for q in offsets(bound):
        size = abs(q)
        predicted = expected(q)
        levels = tree_levels(q, 4 * size + 1, size << TREE_SHIFT, TREE_CAP)
        final = members(levels[-1]) if len(levels) == TREE_CAP + 1 else []
        in_tree = in_tree and final == [c[0] for c in predicted if c[0] > 4 * size]
        widest = max(widest, max(len(level) for level in levels))
        rows += sum(len(level) for level in levels)
        other = [
            d for d, level in enumerate(levels) if member_count(level) > len(final)
        ]
        last_other = max(last_other, other[-1] if other else 0)
        cycles = []
        for z in range(1, 4 * size + 1, 2):
            after = odd_step(z, q)[0]
            if after < z or 2 * after > 5 * z:
                continue
            points = fate(z, q)
            if points:
                cycles.append(points)
        in_small = in_small and cycles == [c for c in predicted if c[0] <= 4 * size]
        for z in final:
            points = fate(z, q)
            are_cycles = are_cycles and bool(points)
            if points:
                cycles.append(points)
        are_cycles = are_cycles and cycles == predicted
        found_cycles[q] = cycles
    checker.check(
        f'the certificate of section 8: for every q with |q| <= {bound}, the odd z '
        f'with 4|q| < z < 2^{TREE_SHIFT} |q| whose path is confined for {TREE_CAP} '
        'steps are the least elements above 4|q| of the listed cycles and of '
        'their multiples',
        in_tree,
    )
    checker.check(
        'for every such q, direct iteration from the odd z <= 4|q| finds the least '
        'elements at most 4|q| of the listed cycles and of their multiples, and no '
        'other narrow cycle',
        in_small,
    )
    checker.check(
        'every member of a tree at the last depth is the least element of a narrow '
        'cycle, and the narrow cycles found are the listed ones and their multiples',
        are_cycles,
    )
    primitive_found = sorted(
        (q, points)
        for q, cycles in found_cycles.items()
        for points in cycles
        if gcd(points[0], abs(q)) == 1
    )
    checker.check(
        'the primitive ones among them are the listed cycles, and on each cycle '
        'found the common factor with q is the same at every element',
        primitive_found == sorted(listed)
        and all(
            len({gcd(x, abs(q)) for x in elements(points, q)}) == 1
            for q, cycles in found_cycles.items()
            for points in cycles
        ),
    )
    found = (last_other, widest, rows)
    checker.check(
        'the last depth at which a tree has another member, the widest level and '
        'the number of rows are the pinned ones',
        found == TREE[bound],
        str(found),
    )
    limit = QUICK_DIRECT_BOUND if quick else DIRECT_BOUND
    direct = True
    for q in offsets(bound):
        cycles = []
        for z in range(1, limit, 2):
            after = odd_step(z, q)[0]
            if after < z or 2 * after > 5 * z:
                continue
            points = fate(z, q)
            direct = direct and points is not None
            if points:
                cycles.append(points)
        direct = direct and cycles == [c for c in expected(q) if c[0] < limit]
    checker.check(
        f'a direct search of the odd z < 2^{limit.bit_length() - 1} for every q of '
        'the range finds the same narrow cycles, and no path that is confined for '
        'ever without returning',
        direct,
    )
    agree = True
    for q in offsets(AGREE_OFFSETS):
        low = 4 * abs(q) + 1
        levels = tree_levels(q, low, AGREE_BOUND, TREE_CAP)
        levels += [[] for _ in range(TREE_CAP + 1 - len(levels))]
        by_depth: dict[int, list[int]] = {}
        for z in range(low, AGREE_BOUND, 2):
            by_depth.setdefault(confined_depth(q, z, TREE_CAP), []).append(z)
        alive: set[int] = set()
        for depth in range(TREE_CAP, -1, -1):
            alive.update(by_depth.get(depth, []))
            agree = agree and set(members(levels[depth])) == alive
    checker.check(
        f'for |q| <= {AGREE_OFFSETS} and 4|q| < z < 2^'
        f'{AGREE_BOUND.bit_length() - 1} the tree agrees with direct iteration at '
        f'every depth up to {TREE_CAP}',
        agree,
    )


def check_controls(checker: Checker, quick: bool) -> None:
    """Check 8: the controls."""
    limit = 2**45 if quick else 2**53
    name = f'2^{limit.bit_length() - 1}'
    levels = tree_levels(-1, 3, limit, 96)
    counts = [member_count(rows) for rows in levels]
    depth = next(d for d, total in enumerate(counts) if total <= 1)
    sizes = [len(rows) for rows in levels[: depth + 1]]
    checker.check(
        f'q = -1 below {name}: the tree gives the numbers on file in L14721, and '
        'its one member from that depth on is 5',
        (depth, max(sizes), sum(sizes)) == TREE_MINUS[limit]
        and all(members(rows) == [5] for rows in levels[depth:]),
        str((depth, max(sizes), sum(sizes))),
    )
    levels = tree_levels(1, 3, limit, 96)
    sizes = [len(rows) for rows in levels]
    checker.check(
        f'q = 1 below {name}: the tree gives the numbers on file in L13505: first '
        'empty depth, widest level and rows',
        (len(levels) - 1, max(sizes), sum(sizes)) == TREE_PLUS[limit],
        str((len(levels) - 1, max(sizes), sum(sizes))),
    )
    checker.check(
        'q = 1 and q = -1: the list has the cycle through 1, and for q = -1 the '
        'cycle through 5 and 7, and no other',
        PRIMITIVE[1] == ((1,),) and PRIMITIVE[-1] == ((1,), (5, 7)),
    )
    offset, least, greatest = CONTROL
    count = len(CONTROL_WORD)
    x = least
    points = []
    words = []
    for _index in range(count):
        points.append(x)
        x, e = odd_step(x, offset)
        words.append(e)
    data = rank_data(offset, tuple(points))
    checker.check(
        'q = -7153: the word of the control of L14721 gives a cycle of 12 odd '
        'points with least element 1416233 and greatest odd element 3366799, '
        'narrow and primitive',
        offset == 2 ** sum(CONTROL_WORD) - 3**count
        and x == least
        and tuple(words) == CONTROL_WORD
        and min(points) == least
        and max(points) == greatest
        and 2 * greatest <= 5 * least
        and gcd(least, -offset) == 1,
    )
    checker.check(
        'that cycle has z > 4|q|, no tight pair, rotating ranks and '
        'K <= (k_0 + 1) 2^((k_0 + 1)/2)',
        least > 4 * abs(offset)
        and not tight_pairs(offset, tuple(points))
        and increasing(data)
        and rotates(data)
        and count**2
        <= (clock_for(2 * least) + 1) ** 2 * 2 ** (clock_for(2 * least) + 1),
    )
    offset, points, pair = TIGHT
    data = rank_data(offset, points)
    checker.check(
        'q = -17: the cycle through 73 has the tight pair (73, 143), with '
        '143 = 2 * 73 - 3; 3y + q t does not increase, the ranks do not rotate, '
        'and (n, K) = (6, 4)',
        fate(points[0], offset) == points
        and tight_pairs(offset, points) == [pair]
        and not increasing(data)
        and not rotates(data)
        and (data['period'], data['count']) == (6, 4),
    )
    checker.check(
        'q = -17: with the tolerance 2^-10 the tree of pair states is empty, and '
        'the least element 73 is below 2^12 * 17',
        not pair_tree(offset, PAIR_SLACK, PAIR_CAP)[-1] and points[0] < 2**12 * 17,
    )
    powers = [2**m - 3 for m in range(1, 11)]
    checker.check(
        'for q = 2^m - 3 with 1 <= m <= 10 the list has the cycle through 1, with '
        'm elements, and no other listed cycle has K = 1',
        all(
            (1,) in PRIMITIVE[q] and len(elements((1,), q)) == m
            for m, q in enumerate(powers, start=1)
        )
        and sum(1 for cycles in PRIMITIVE.values() for c in cycles if len(c) == 1)
        == len(powers),
    )
    checker.check(
        'the comparison of step 2 of section 8 does not yet fail at L = 11 and h = 19',
        2 ** (2 * 19 * 19 - 13 * 11) < (110 + 132 + 24 * 19) ** 64,
    )
    checker.check(
        'the last comparison of section 6 does not yet fail at h = 4096',
        2**4096 < (2**20 * (57 + 7 * 4096)) ** 200,
    )
    checker.check(
        'the comparison of clause (b) does not yet fail at L = 0 and h = 20',
        2 ** (7 * 20 - 97) * 19**19 < (194 + 24 * 20) ** 19,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    logs = log_enclosures(LOG_BITS)
    bound = QUICK_OFFSET_BOUND if args.quick else OFFSET_BOUND
    longest = QUICK_WORD_LENGTH if args.quick else WORD_LENGTH
    listed = check_list(checker, logs, bound)
    from_words, sound = word_cycles(longest)
    checker.check(
        'every word gives a cycle of U_q for q = 2^n - 3^K with the exponents of '
        'the word, and one common factor with q at all its odd points',
        sound,
    )
    checker.check(
        f'the words give narrow primitive cycles with every K from 1 to {longest}',
        {len(points) for _q, points in from_words} == set(range(1, longest + 1)),
    )
    tests = sorted(set(from_words) | set(listed))
    check_crude_count(checker, logs, tests)
    rotating, _numbers = check_order(checker, tests, longest)
    check_first_count(checker, logs, rotating)
    check_clusters(checker, logs, tests, longest, args.quick)
    check_pairs(checker, tests, bound, longest)
    check_doubled(checker, logs, tests, args.quick)
    check_classification(checker, logs, listed, bound, args.quick)
    check_controls(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
