"""Certify the constants and the levels in the count of one dyadic block.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L14636_level_counts_below_the_entropy_rate/evidence/main.py
Allow half a minute; --quick takes a few seconds.

Every comparison that the proof uses is decided with integers and
fractions. The logarithms come from exact enclosures to base two, and the
number 3^(-h) from a rational bracket that is tested by such enclosures.
The program checks:

- the enclosures of h, C* and C* 2^h, and h < 0.94996;
- the sign of f_p(j) = (1 - h) j - p log2 j - log2(C* 2^h) at the levels
  641, 642 (p = 3) and 861, 862 (p = 4), and at every level in a range;
- the levels 16866, 16867 for the exponent 0.9502 and 82, 83 for the
  comparison with the size of the block;
- the levels at which the count of L4706 meets 2^j / j^3 and 2^j / j^4,
  the level at which the census used by L651 meets 2^j / j^4, the levels
  that L6000 and the constant 10 of L14150 give, and the exponent s_0 of
  L14150, all quoted on the card.

No divergent orbit is known, so no instance of the claim can be tested.
The last part counts the visits of finite segments of distinct values to
each block and compares the counts with the bound. L980 does not speak of
finite segments, so this is a consistency check and not an instance.
"""

from __future__ import annotations

import random
from fractions import Fraction

from tools import Checker, evidence_parser
from tools.core.exactlog import log2_enclosure

PRECISION = 96

Interval = tuple[Fraction, Fraction]


def log2(x: Fraction) -> Interval:
    """Enclose the binary logarithm of a positive rational."""
    top = log2_enclosure(x.numerator, PRECISION)
    bottom = log2_enclosure(x.denominator, PRECISION)
    return (top[0] - bottom[1], top[1] - bottom[0])


def log2_of(x: Interval) -> Interval:
    """Enclose the binary logarithm of a positive interval."""
    return (log2(x[0])[0], log2(x[1])[1])


def product(x: Interval, y: Interval) -> Interval:
    """Multiply two intervals."""
    ends = [a * b for a in x for b in y]
    return (min(ends), max(ends))


def constants() -> tuple[Interval, Interval, Interval, bool]:
    """Enclose h, log2 C* and log2(C* 2^h), and test the bracket of 3^(-h)."""
    ell = log2_enclosure(3, PRECISION)
    less = (ell[0] - 1, ell[1] - 1)
    log_ell, log_less = log2_of(ell), log2_of(less)
    # h = log2(l) - (1 - 1/l) log2(l - 1) with l = log2 3
    share = (1 - 1 / ell[0], 1 - 1 / ell[1])
    part = product(share, log_less)
    h = (log_ell[0] - part[1], log_ell[1] - part[0])
    # a rational bracket u of 3^(-h) = 2^(-h l), tested by its logarithms
    target = product(h, ell)
    target = (-target[1], -target[0])
    centre = Fraction(2.0 ** float(target[0]))
    u = (centre - Fraction(1, 10**12), centre + Fraction(1, 10**12))
    bracket = log2(u[0])[1] <= target[0] and target[1] <= log2(u[1])[0]
    # C* = 2 z^2 / (1 - 3^(-h)) with z = 1 / (l - 1)
    rest = log2_of((1 - u[1], 1 - u[0]))
    c_star = (1 - 2 * log_less[1] - rest[1], 1 - 2 * log_less[0] - rest[0])
    return h, c_star, (c_star[0] + h[0], c_star[1] + h[1]), bracket


def slack(j: int, p: int, h: Interval, big: Interval) -> Interval:
    """Enclose f_p(j) = (1 - h) j - p log2 j - log2(C* 2^h)."""
    size = log2(Fraction(j))
    return (
        (1 - h[1]) * j - p * size[1] - big[1],
        (1 - h[0]) * j - p * size[0] - big[0],
    )


def check_constants(chk: Checker, h: Interval, c_star: Interval, big: Interval) -> None:
    """Compare the enclosures with the displayed decimals."""
    chk.check(
        'h lies in (0.9499555, 0.9499556)',
        Fraction(9499555, 10**7) < h[0] and h[1] < Fraction(9499556, 10**7),
    )
    chk.check('h < 0.94996', h[1] < Fraction(94996, 10**5))
    chk.check(
        'C* lies in (9.0222, 9.0223)',
        log2(Fraction(90222, 10**4))[1] < c_star[0]
        and c_star[1] < log2(Fraction(90223, 10**4))[0],
    )
    chk.check(
        'C* 2^h lies in (17.4293, 17.4294), below 17.43',
        log2(Fraction(174293, 10**4))[1] < big[0]
        and big[1] < log2(Fraction(174294, 10**4))[0],
    )
    chk.check(
        'log2(C* 2^h) lies in (4.1234, 4.1235), below 4.13',
        Fraction(41234, 10**4) < big[0] and big[1] < Fraction(41235, 10**4),
    )


def check_levels(chk: Checker, h: Interval, big: Interval, top: int) -> None:
    """Decide the sign of the slack around and beyond each level."""
    for p, first in ((3, 642), (4, 862)):
        before, after = slack(first - 1, p, h, big), slack(first, p, h, big)
        print(f'  p = {p}: f({first - 1}) = {float(before[1]):.5f},', end=' ')
        print(f'f({first}) = {float(after[0]):.5f}')
        chk.check(f'p = {p}: the slack is negative at {first - 1}', before[1] < 0)
        chk.check(f'p = {p}: the slack is positive at {first}', after[0] > 0)
        chk.check(
            f'p = {p}: negative at every level from 1 to {first - 1}',
            all(slack(j, p, h, big)[1] < 0 for j in range(1, first)),
        )
        chk.check(
            f'p = {p}: positive at every level from {first} to {top}',
            all(slack(j, p, h, big)[0] > 0 for j in range(first, top + 1)),
        )
    gap = (Fraction(9502, 10**4) - h[1], Fraction(9502, 10**4) - h[0])
    chk.check('(0.9502 - h) 16866 < log2(C* 2^h)', gap[1] * 16866 < big[0])
    chk.check('(0.9502 - h) 16867 > log2(C* 2^h)', gap[0] * 16867 > big[1])
    chk.check(
        'the bound is above 2^j at j = 82 and below it at j = 83',
        slack(82, 0, h, big)[1] < 0 < slack(83, 0, h, big)[0],
    )


def check_context(chk: Checker, h: Interval) -> None:
    """Check the numbers quoted from other claims."""
    # (j + 3) 2^(49 j / 50) <= 2^j / j^p, raised to the power 50
    for p, first in ((3, 2224), (4, 2873)):
        chk.check(
            f'the count of L4706 meets 2^j/j^{p} at {first}, not from 98 to {first - 1}',
            all(
                (2**j >= ((j + 3) * j**p) ** 50) == (j == first)
                for j in range(98, first + 1)
            ),
        )
    # 4 * 2^(39 (j + 1) / 40) <= 2^j / j^p, raised to the power 40
    for p, first in ((3, 1370), (4, 1857)):
        chk.check(
            f'the count of L6000 meets 2^j/j^{p} at {first}, not from 2 to {first - 1}',
            all(
                (2**j >= 2**119 * j ** (40 * p)) == (j == first)
                for j in range(2, first + 1)
            ),
        )
    # 8 (j + 1) 2^(139 j / 140) <= 2^j / j^4, raised to the power 140
    meets = [2**j >= (8 * (j + 1) * j**4) ** 140 for j in (9689, 9690)]
    chk.check(
        'the census of L651 meets 2^j/j^4 at 9690, not 9689', meets == [False, True]
    )
    # the comparison of clause (b) with 10 in place of C*
    ten = log2(Fraction(10))
    larger = (ten[0] + h[0], ten[1] + h[1])
    for p, first in ((3, 645), (4, 866)):
        chk.check(
            f'the constant 10 of L14150 meets 2^j/j^{p} at {first}, not {first - 1}',
            slack(first - 1, p, h, larger)[1] < 0 < slack(first, p, h, larger)[0],
        )
    ell = log2_enclosure(3, PRECISION)
    first = log2(Fraction(2307770049, 625000000))
    second = log2(Fraction(41, 25))
    s_0 = (
        Fraction(12, 13) * first[0] - Fraction(24, 13) * second[1] / ell[0],
        Fraction(12, 13) * first[1] - Fraction(24, 13) * second[0] / ell[1],
    )
    chk.check(
        's_0 of L14150 lies in (0.9082, 0.9083)',
        Fraction(9082, 10**4) < s_0[0] and s_0[1] < Fraction(9083, 10**4),
    )


def visits(x: int) -> dict[int, int]:
    """Count the visits to each block before the first repeated value."""
    seen: set[int] = set()
    counts: dict[int, int] = {}
    while x not in seen:
        seen.add(x)
        level = x.bit_length() - 1
        counts[level] = counts.get(level, 0) + 1
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return counts


def check_segments(chk: Checker, starts: int, runs: int) -> None:
    """Compare finite segments with 17 * 2^(0.9499 j), below the bound."""
    witness = visits(27)
    chk.check(
        'the segment from 27 has 71 values, 8 of them in [64, 128)',
        sum(witness.values()) == 71 and witness[6] == 8,
        f'{sum(witness.values())} values, {witness.get(6)} in the block',
    )
    draw = random.Random(20)
    pool = list(range(1, starts)) + [draw.getrandbits(400) | 1 for _ in range(runs)]
    largest: dict[int, int] = {}
    for x in pool:
        for level, count in visits(x).items():
            largest[level] = max(largest.get(level, 0), count)
    chk.check(
        f'visits stay within the bound on {len(pool)} finite segments',
        all(
            count**10000 <= 17**10000 * 2 ** (9499 * level)
            for level, count in largest.items()
        ),
    )
    # without distinct values the count has no bound: the cycle 1 <-> 2
    laps = [1, 2] * 50
    chk.check(
        'fifty laps of the cycle 1, 2 visit [2, 4) more than 17.43 * 2 times',
        sum(2 <= x < 4 for x in laps) * 100 > 1743 * 2,
    )


def main() -> int:
    """Run every check and return a nonzero exit code on failure."""
    args = evidence_parser(__doc__ or 'Check the level counts.').parse_args()
    chk = Checker()
    h, c_star, big, bracket = constants()
    chk.check('the rational bracket of 3^(-h) is certified', bracket)
    check_constants(chk, h, c_star, big)
    check_levels(chk, h, big, 1000 if args.quick else 3000)
    check_context(chk, h)
    check_segments(chk, 2**10 if args.quick else 2**16, 20 if args.quick else 200)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
