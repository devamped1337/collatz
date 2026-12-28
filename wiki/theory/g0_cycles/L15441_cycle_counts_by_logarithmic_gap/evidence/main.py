"""Check rational returns, truncated counts and the four-bit crossing example.

Run at the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/evidence/main.py
Both modes use exact integers and fractions, the standard library and the
repository tools. Allow a few seconds. The quick mode reduces the word
length and the range of ceiling rows. Neither mode verifies the external
logarithm bounds, L15440 or a claim about all cycles.
"""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import pairwise, product
from math import gcd

from tools import Checker, evidence_parser


def orbit(x, n, offset=1):
    """Return n departures and the final state on integer numerators."""
    states = [x]
    for _ in range(n):
        x = (3 * x + offset) // 2 if x % 2 else x // 2
        states.append(x)
    return states


def returns(check, maximum):
    """Evaluate every nonzero word and follow its actual numerator orbit."""
    cycles = {}
    for p in range(1, maximum + 1):
        valid = True
        for word in product((0, 1), repeat=p):
            k = sum(word)
            if k == 0:
                continue
            numerator = sum(2**i * 3 ** sum(word[i + 1 :]) for i in range(p) if word[i])
            denominator = 2**p - 3**k
            x = Q(numerator, denominator)
            q = x.denominator
            states = orbit(x.numerator, p, q)
            valid &= q == abs(denominator) // gcd(numerator, denominator)
            valid &= gcd(q, 6) == 1 and all(gcd(y, q) == 1 for y in states)
            valid &= all(y > 0 for y in states) or all(y <= -q for y in states)
            valid &= tuple(y % 2 for y in states[:-1]) == word
            valid &= states[0] == states[-1]
            period = states.index(states[0], 1)
            lap = states[:period]
            odd = sum(y % 2 for y in lap)
            valid &= len(set(lap)) == period and states[:-1] == lap * (p // period)
            valid &= p * odd == k * period
            cycles[q, min(lap)] = period, odd, lap
        check.check(f'word returns and least laps at length {p}', valid)

    valid = True
    for q, start in ((5, 187), (5, 347)):
        states = orbit(start, 27, q)
        lap = states[:-1]
        valid &= states[-1] == start and len(set(lap)) == 27
        valid &= sum(y % 2 for y in lap) == 17 and min(lap) == start
        valid &= all(gcd(y, q) == 1 for y in lap)
        cycles[q, start] = 27, 17, lap
    check.check('two denominator-five cycles at the same least pair', valid)
    return cycles


def clipped_counts(check, cycles):
    """Compare site weights with their integral for each denominator."""
    total = defaultdict(list)
    for (q, _), (p, k, lap) in cycles.items():
        total[q].append((p, k, lap))
    for j in (2, 4, 8, 16, 32, 64):
        valid = True
        for q, rows in total.items():
            count = 0
            sites = set()
            for p, k, lap in rows:
                valid &= sites.isdisjoint(lap)
                sites.update(lap)
                # A ratio >= j/(j-1) certifies |A| >= 1/j.
                if max(2**p, 3**k) * (j - 1) >= min(2**p, 3**k) * j:
                    count += 1
                    valid &= sum(min(1, Q(j * q, 2 * abs(y))) for y in lap) >= 1
            bound = sum(min(1, Q(j * q, 2 * abs(y))) for y in sites)
            previous = 0
            integral = 0
            for rank, y in enumerate(sorted(sites, key=abs, reverse=True)):
                end = min(1, Q(j * q, 2 * abs(y)))
                integral += (end - previous) * (len(sites) - rank)
                previous = end
            valid &= count <= integral == bound
        check.check(f'truncation by denominator at gap 1/{j}', valid)


def threshold(p, k, q=1):
    """Compute floor(q X) by the defining power inequality."""
    low, high = 0, 1
    while (3 * high + q) ** k > 2**p * high**k:
        high *= 2
    while high - low > 1:
        mid = (high + low) // 2
        if (3 * mid + q) ** k > 2**p * mid**k:
            low = mid
        else:
            high = mid
    return low


def four_bits(y, p, k, q=1):
    """Return the final numerator, missing odd count and floor difference."""
    states = orbit(y, p - 4, q)
    a = k - sum(x % 2 for x in states[:-1])
    if a < 0 or a > 4:
        return states[-1], a, None
    return states[-1], a, (4 * y) // (q * 3**a) - states[-1] // (4 * q)


def crossings(check, maximum):
    """Enumerate the complete four-bit test on the stated ceiling rows."""
    found = []
    for k in range(2, maximum + 1):
        p = (3**k).bit_length()
        if p >= 2 * k:
            continue
        limit = threshold(p, k)
        window = (p**4 - 1).bit_length()
        for x in range(1, limit + 1, 2):
            y = (3 * x + 1) // 2
            if y <= limit or four_bits(y, p, k)[2] not in (0, 1):
                continue
            states = orbit(y, window)
            if min(states) * 3 * (2**p - 3**k) < 3**k:
                continue
            later = (b for a, b in pairwise(states) if a <= limit < b)
            if all(four_bits(b, p, k)[2] in (0, 1) for b in later):
                found.append((p, k, y))
    check.check(
        f'four-bit survivors through odd count {maximum}',
        found == [(10, 6, 8), (12, 7, 5), (64, 40, 47), (67, 42, 47), (67, 42, 62)],
    )
    states = orbit(47, 67)
    check.check(
        'coprime ceiling row and a closer upper approximation',
        gcd(67, 42) == 1
        and 3**42 < 2**67 < 2 * 3**42
        and 65 * 42 < 67 * 41
        and 2**65 > 3**41
        and (3 * 46 + 1) ** 42 > 2**67 * 46**42
        and (3 * 47 + 1) ** 42 < 2**67 * 47**42
        and 3 * (2**67 - 3**42) > 3**42,
    )
    check.check(
        'both survivors at 67 steps',
        four_bits(47, 67, 42) == (8, 4, 0)
        and four_bits(62, 67, 42) == (10, 4, 1)
        and (67**4 - 1).bit_length() == 25
        and min(states[:26]) == 47
        and states[-1] == 2
        and orbit(62, 25) == [62, 31] + states[:24],
    )
    edge = threshold(27, 17, 5)
    controls = []
    for start in (187, 347):
        lap = orbit(start, 27, 5)
        for x, y in pairwise(lap):
            if x <= edge < y:
                controls.append((y, *four_bits(y, 27, 17, 5)))
    check.check(
        'the six scaled crossings of two denominator-five cycles',
        controls
        == [
            (967, 187, 4, 0),
            (883, 1562, 2, 0),
            (787, 461, 3, 0),
            (1003, 1777, 2, 1),
            (814, 1436, 2, 1),
            (922, 541, 3, 0),
        ],
    )


def finite_ranges(check, quick):
    """Check all endpoints and compute shortcut delays for the direct ranges."""
    holder = 46645791847966786687
    rows = [
        (106, 147, 84, 53, 149, 94, 2**12),
        (147, 306, 84, 53, 401, 253, 2**15),
        (306, 1636, 1054, 665, 1539, 971, 2**19),
        (1636, 10781274, 16785921, 10590737, 301994, 190537, 2**40),
        (1636, 6586818670, 9809721694, 6189245291, 630138897, 397573379, holder),
    ]

    # The omitted tail for ln((s+1)/(s-1)) is bounded by a geometric sum.
    log2, log3 = [sum(Q(2, i * s**i) for i in range(1, 101, 2)) for s in (3, 2)]
    err = Q(2, 101 * 2**101) * Q(4, 3)
    check.check(
        'lower bound for the crossing threshold',
        Q(2, 3) < log2 and log2 + err < Q('0.7') and Q(1060, 21) - Q(1, 3) > 50,
    )
    for low, high, u, v, upper, n, bound in rows:
        check.check(
            f'Farey bounds on [{low},{high})',
            v + n == high
            and upper * v - u * n == 1
            and u * (log2 + err) < v * log3
            and 3 * bound * (upper * log2 - n * (log3 + err)) > n,
        )
    delay = [0, 0]
    for row, maximum in zip(rows[:3], (150, 194, 295), strict=True):
        low, high, *_, limit = row
        if quick and limit > 2**12:
            break
        for x in range(len(delay), limit):
            y, steps = x, 0
            while y >= x and steps <= maximum:
                y = (3 * y + 1) // 2 if y % 2 else y // 2
                steps += 1
            delay.append(steps + delay[y] if y < x else steps)
        check.check(
            f'first 1 before the crossing test ends on [{low},{high})',
            max(delay) == maximum < (3**low).bit_length() - 3,
        )
    y, steps = holder, 0
    while y != 1 and steps <= 2480:
        y = 3 * y + 1 if y % 2 else y // 2
        steps += 1
    check.check(
        'thresholds under the two additional hypotheses',
        507 < 1636 - 3 and steps == 2480 < (3**1636).bit_length() - 3 and y == 1,
    )


def constants(check):
    """Check the integer comparisons behind the explicit and limiting powers."""
    check.check(
        'entropy and heavy words',
        3**306 < 2**485
        and 3**12 > 2**19
        and 485 ** (20 * 485) < 2 ** (19 * 485) * 306 ** (20 * 306) * 179 ** (20 * 179)
        and 3**12 > 2**17
        and 2**3 * 3**4 > 5**4
        and 12**24 < 2**19 * 7**24,
    )
    check.check(
        'set aside and integral constants',
        3 + 25 / (Q('2.7') * Q(2, 3)) < 17
        and Q(100, 3) + Q('2.1') * 17 < 70
        and 20 / (1 - Q('0.95')) == 400
        and 3**3 > 2**4
        and 100**20 * 2 ** (53 * 19) < 2 ** (57 * 20)
        and 100**20 * Q(8230 * 3, 2) ** 19 < 2 ** (20 * 20),
    )
    a = Q('0.905947')
    w = Q('7.275656') / Q('1.422') - 1
    check.check(
        'exceptional lengths with cutoff',
        Q('0.02') + a / 2 == Q('0.4729735')
        and (1 + Q('0.95')) / 100 + Q('0.95') / 2 == Q('0.4945')
        and (Q('0.4946') - Q('0.4945')) * 100000 == 10
        and 2**10 > 70 + 800,
    )
    check.check(
        'reduced rows without cutoff',
        a / (1 + a) == Q(905947, 1905947)
        and (a + Q('0.02')) / (1 + a) == Q(925947, 1905947),
    )
    check.check(
        'conditional multiplicity and interval exponents',
        w == Q(731707, 177750)
        and a * w == Q(662887761529, 177750000000) < Q('3.729327')
        and w / (w + 1 + 1 / a) == Q(662887761529, 1001669840779) < Q('0.661783'),
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    constants(check)
    cycles = returns(check, 6 if args.quick else 10)
    clipped_counts(check, cycles)
    crossings(check, 42 if args.quick else 105)
    finite_ranges(check, args.quick)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
