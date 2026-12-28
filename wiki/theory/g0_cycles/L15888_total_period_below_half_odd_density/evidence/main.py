"""Check periodic sites, shifted windows, and lower rows in L15888.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15888_total_period_below_half_odd_density/evidence/main.py
Use the repository environment. Allow a few seconds for lengths through 12,
or 8 with --quick. Use integers and fractions for words with 0 < p <= 5/8,
testing the window argument for p < 1/2. These are finite tests only.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, pairwise
from math import comb, gcd, lcm

from tools import Checker, evidence_parser


def windows(word, start, check):
    """Scale E by eight, with beta=5/8 and g=8/5."""
    n = len(word)
    height = []
    for i in range(n):
        past = word[i:] + word[:i]
        height.append(max(8 * sum(past[j:]) - 5 * (n - j) for j in range(n + 1)))
    zero = [i for i in range(n) if height[i] == 0]
    check.check('positive share of zero sites', 5 * len(zero) >= 5 * n - 8 * sum(word))
    x = start
    for i, bit in enumerate(word):
        after = height[(i + 1) % n]
        check.check(
            'past maximum and reflection', after == max(0, height[i] + 8 * bit - 5)
        )
        check.check('height from the past', x**8 <= 128**8 * 3 ** height[i])
        x = (3**bit * x + bit) / 2

    # At a=1/3 the cost slope is one. Use fifteen times the signed deficit.
    total = inside = 0
    for t in range(1, n + 2):
        signed = []
        for i in range(n):
            bits = (word * 2)[i : i + t]
            levels = (height * 3)[i : i + t + 1]
            cost = 15 * sum(bits) - 5 * t
            deficit = 15 - cost - 3 * (levels[0] - levels[-1])
            signed.append(deficit)
            if 0 in levels:
                j = t - levels[::-1].index(0)
                suffix = 8 * sum(bits[j:]) - 5 * (t - j)
                check.check('last zero, including both ends', levels[-1] == suffix)
            else:
                inside += 1
                check.check(
                    'interior cost', deficit == 15 - cost + 3 * (8 * sum(bits) - 5 * t)
                )
        check.check('lap average', sum(signed) == 15 * n - t * (15 * sum(word) - 5 * n))
        if 3 * sum(word) <= n:
            check.check('signed lower bound', sum(signed) >= 15 * n)

        for left, right in pairwise(zero + [zero[0] + n]):
            count = right - left - t - 1
            if count <= 0:
                continue
            bits = (word * 2)[left + 1 : right - 1]
            zeros = bits.count(0)
            small = min(count, t)
            weights = [sum(bits[i : i + t]) for i in range(count)]
            covered = count * t - sum(weights)
            lower = zeros**2 if zeros <= 2 * small else 4 * small * (zeros - small)
            by_position = sum(
                min(i, count, t, count + t - i)
                for i, bit in enumerate(bits, 1)
                if not bit
            )
            check.check(
                'overlapping zeros', by_position == covered and 4 * covered >= lower
            )
            error = abs(8 * zeros - 3 * (count + t))
            check.check(
                'rounding the zero count',
                64 * covered + 8 * small * error >= 9 * count * t,
            )
            check.check(
                'initial prefix is heavy', 8 * sum((word * 2)[left : left + t]) > 5 * t
            )
            observed = sum(signed[i % n] for i in range(left + 1, right - t))
            check.check(
                'signed excursion',
                observed == 15 * count + 9 * sum(weights) - 10 * t * count,
            )
            total += count
    check.check('partition of interior windows', inside == total)
    return inside


def rows(n, k, groups, check):
    """Compare a row of distinct sites to its least laps, allowing cancellation."""
    denominator = 2**n - 3**k
    sites = set()
    cycles = set()
    exact = repeats = interior = 0
    for ones in combinations(range(n), k):
        word = tuple(int(i in ones) for i in range(n))
        numerator = sum(2**i * 3 ** (k - j) for j, i in enumerate(ones, 1))
        start = Fraction(numerator, denominator)
        sites.add(start)
        x = start
        lap = []
        while x not in lap and len(lap) < n:
            lap.append(x)
            bit = x.numerator % 2
            x = (3**bit * x + bit) / 2
        length = len(lap)
        check.check('first return', x == start and n % length == 0)
        repeated = tuple(y.numerator % 2 for y in lap) * (n // length)
        check.check('assigned bits', repeated == word)
        check.check(
            'denominator on rotation',
            all(y.denominator == start.denominator for y in lap),
        )
        minimum = min(lap)
        cycles.add((minimum, length))
        if gcd(numerator, denominator) == 1:
            exact += 1
            if denominator > 2 ** (n // 2):
                check.check('exact denominator forces full period', length == n)
        if length < n:
            repeats += 1
        if 2 * k < n:
            for t in (3, 5):
                groups[(word * 2)[:t]].add(start)
            if length == n and start == minimum:
                interior += windows(word, start, check)

    check.check('distinct marked starts', len(sites) == comb(n, k))
    check.check(
        'each cycle supplies its least period', sum(m for _, m in cycles) == len(sites)
    )
    check.check(
        'exact sites', exact == sum(x.denominator == denominator for x in sites)
    )
    return len(sites), exact, repeats, interior


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    maximum = 8 if args.quick else 12
    check.check('height constant', 3**5 * 128**8 < 255**8)
    check.check('endpoint margin', 3**29 < 2**46 and 29**4 > 8 * 17**4)
    groups = defaultdict(set)
    counts = [
        rows(n, k, groups, check)
        for n in range(2, maximum + 1)
        for k in range(1, 5 * n // 8 + 1)
    ]
    for prefix, starts in groups.items():
        for x, y in pairwise(sorted(starts)):
            common = lcm(x.denominator, y.denominator)
            stride = 2 ** len(prefix)
            check.check('common denominator', (y - x) * common % stride == 0)
            check.check(
                'separate denominators',
                (y - x) * x.denominator * y.denominator >= stride,
            )
    totals = tuple(map(sum, zip(*counts, strict=True)))
    print('Marked, exact, repeated, interior windows on lower least laps', totals)
    expected = (397, 343, 17, 51) if args.quick else (6411, 5619, 96, 1734)
    check.check('full grid including repeats and cancellation', totals == expected)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
