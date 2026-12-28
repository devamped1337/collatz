"""Verify the constants, envelope, and odd-mark histograms of L15910.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L15910_odd_marks_and_residue_peaks/evidence/main.py
Allow a minute for full mode. Use --quick for the envelope through
200 and the first three histograms. The infinite bounds use the proof.
"""

from __future__ import annotations

from fractions import Fraction as F
from math import comb, gcd, lcm

from tools import Checker, evidence_parser

RHO = F(3**12, 19_800_000)
C = 12 / RHO**2


def series(x: F) -> tuple[F, F]:
    """Bound ln x on [1,2] by 20 odd terms and a geometric tail."""
    if not 1 <= x <= 2:
        raise ValueError(x)
    z = (x - 1) / (x + 1)
    low = 2 * sum(z**i / i for i in range(1, 41, 2))
    return low, low + 2 * z**41 / (41 * (1 - z**2))


def bounds(x: F | int) -> tuple[F, F]:
    """Reduce x >= 1 to the first octave."""
    x = F(x)
    shift = x.numerator.bit_length() - x.denominator.bit_length()
    if x < 1 << shift:
        shift -= 1
    low, high = series(x / (1 << shift))
    a, b = series(F(2))
    return low + shift * a, high + shift * b


def separation(checker: Checker) -> None:
    """Test the lcm bounds, interval mesh, and coefficient estimate."""
    terms = [2, 3, 7, 43, 1807, 3_263_443]
    bound = sum(bounds(t)[1] / t for t in terms)
    last = terms[-1]
    upper = bounds(last)[1]
    gap = F(13, 1000)
    checker.check('Sylvester tail', bound + upper / last < bounds(F(74, 25))[0])
    checker.check('log gap', bounds(F(75, 74))[0] > gap)
    checker.check('first anchor', 5 * bounds(5)[1] + 10 * bounds(8000)[1] < 8000 * gap)
    checker.check('second anchor', 6 * upper**2 < last * gap and 12 * upper < last * gap)
    multiple = power = 1
    failures = []
    for n in range(1, 8001):
        multiple = lcm(multiple, n)
        power *= 3
        if multiple >= power:
            failures.append(n)
    checker.check('lcm through 8000', not failures)
    b = 4000
    worst = (F(0), 0)
    for j in range(2 * b, 4 * b):
        top = (j + 1 - 2 * b) ** 6 * max(abs(j - 3 * b), abs(j + 1 - 3 * b)) ** 9
        top *= (4 * b - j) ** 6 * max(abs(5 * j - 12 * b), abs(5 * j + 5 - 12 * b)) ** 2
        worst = max(worst, (F(19_800_000 * top, b**12 * j**11), j))
    checker.check('mesh through 4', worst[0] < F(9978, 10000) and worst[1] == 8807)
    r = F(14, 5)
    saddle = (r + 2) ** 6 * (r + 3) ** 9 * (r + 4) ** 6 * (5 * r + 12) ** 2 / r**11
    checker.check('coefficient', (3**12 * saddle) ** 2 * RHO**25 < 1)
    checker.check('one run crossover', (2**282 - 1) ** 2 > 17**2 * (282 * C) ** 25)
    checker.check('one run growth', 4 * 282**25 > 283**25)
    failures = []
    for k in range(2, 283):
        s = (3**k).bit_length()
        if 2**s - 3**k <= 2 ** (s - k) - 1:
            failures.append(k)
    checker.check('one run through 282', not failures)


def entropy(checker: Checker) -> None:
    """Enclose the entropy by monotonicity, then check the ratio tail."""
    l2, u2 = bounds(2)
    l3, u3 = bounds(3)
    lo, hi = F(15849625007, 10**10), F(15849625008, 10**10)
    checker.check('slope', lo * u2 < l3 and u3 < hi * l2)
    g = (lo * bounds(lo)[0] + (lo - 1) * bounds(1 / (lo - 1))[0]) / u2
    h = (hi * bounds(hi)[1] + (hi - 1) * bounds(1 / (hi - 1))[1]) / l2
    checker.check('entropy', F(1505643, 10**6) < g <= h < F(1505644, 10**6))
    checker.check('gap', lo - h > F(793, 10000) and 20 * h < 19 * lo)
    checker.check('derivative', (lo / (lo - 1)) ** 2 < 8 and hi < 2)
    rate = bounds(F(1000, 947))
    checker.check('binomial base', hi * bounds(F(271, 100))[1] + rate[1] < bounds(F(513, 100))[0])
    checker.check('prefactor', bounds(F(5, 4))[0] > F(1, 5) and 85 < 56 * lo)
    checker.check('decrease', rate[0] > F(35, 750))
    checker.check('tail at 4100', 14**6 * C**75 * 4100**70 * F(947, 1000) ** 24600 < F(6, 13) ** 6)


# (k, S, size, peak, first peak residue, sum of squared sizes)
ROWS = [
    (5, 8, 30, 4, 3, 84),
    (8, 13, 784, 3, 287, 1076),
    (10, 16, 4960, 5, 1455, 8730),
    (13, 21, 125957, 4, 12851, 152467),
    (15, 24, 817140, 5, 25486, 1068518),
    (17, 27, 5311718, 13, 2031026, 10586754),
]


def envelope(checker: Checker, quick: bool) -> None:
    """Sweep all eligible exponents with the product of (3x+1)/x."""
    top = bottom = power = 1
    pairs, ties, small = 0, [], []
    for k in range(1, (200 if quick else 4100) + 1):
        x = 3 * k + 2 - ((k - 1) % 2)
        top *= 3 * x + 1
        bottom *= x
        power *= 3
        s = power.bit_length()
        while bottom << s <= top:
            pairs += 1
            if k <= 17:
                small.append((k, s))
            count = comb(s - 1, k - 1)
            scale = k * (2**s - power)
            if 13 * count == 7 * scale:
                ties.append((k, s))
            elif 13 * count >= 6 * scale:
                raise ValueError(f'excess at {(k, s)}')
            s += 1
    checker.check('envelope coverage', pairs == (136 if quick else 4723))
    checker.check('unique equality', ties == [(5, 8)])
    checker.check('eligible through 17', small == [row[:2] for row in ROWS])


def histogram(k: int, s: int) -> bytearray:
    """Mark position zero, choose the other ones, and test circular periods."""
    modulus = abs(2**s - 3**k)
    bins = bytearray(modulus)
    periods = [s // d for d in range(2, gcd(k, s) + 1) if gcd(k, s) % d == 0]
    mask = (1 << s) - 1

    def extend(position: int, left: int, bits: int, numerator: int) -> None:
        if left:
            for i in range(position, s - left + 1):
                bit = 1 << i
                extend(i + 1, left - 1, bits + bit, 3 * numerator + bit)
            return
        double = bits | (bits << s)
        if (bits & ~(double >> 1)).bit_count() < 2:
            return
        for period in periods:
            if (double >> period) & mask == bits:
                return
        bins[numerator % modulus] += 1

    extend(1, k - 1, 1, 1)
    return bins


def fold(bins: bytearray, modulus: int) -> list[int]:
    """Collect all classes above a divisor."""
    if len(bins) % modulus:
        raise ValueError(modulus)
    return [sum(bins[i::modulus]) for i in range(modulus)]


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    separation(checker)
    entropy(checker)
    envelope(checker, args.quick)
    for k, s, size, peak, first, squares in ROWS[:3] if args.quick else ROWS:
        bins = histogram(k, s)
        checker.check(f'{k} marks', sum(bins) == size and bins[0] == 0)
        checker.check(f'{k} peak', max(bins) == peak and bins.index(peak) == first)
        checker.check(f'{k} moment', sum(t * t for t in bins) == squares)
        if k == 8:
            reduced = fold(bins, 233)
            checker.check('nonzero peak', reduced[0] == 0 and reduced[217] == max(reduced) == 8)
        if k == 17:
            reduced = fold(bins, 1015513)
            checker.check('offset five', reduced[0] == max(reduced) == 34)
    for k, s, modulus, peak in [(7, 11, 139, 7), (3, 5, 1, 3), (2, 7, 7, 2)]:
        reduced = fold(histogram(k, s), modulus)
        checker.check(f'control {(k, s)}', reduced[0] == max(reduced) == peak)
    for k in (3, 5, 7):
        bins = histogram(k, k + 2)
        checker.check(f'two extra steps {k}', max(bins) == 1 and sum(bins) == comb(k, 2))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
