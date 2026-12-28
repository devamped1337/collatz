"""Check finite arithmetic for L15377.

Run at the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15377_local_marks_in_cycles/evidence/main.py
Both modes take a few seconds or less with tools and python-flint.
Use exact integers and rationals on signed cycles of period through
seven, on prefix eliminations and on parameter comparisons. No example
of a nontrivial positive integer cycle is known. No external theorem
or asymptotic bound is certified by this program.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import accumulate, combinations, pairwise
from math import gcd, lcm

from flint import fmpz_mat

from tools import Checker, evidence_parser, v2_fraction, vp


def check_lap(checker: Checker, gaps: tuple[int, ...]) -> None:
    """Solve the affine lap, then run it forward after clearing denominators."""
    period = len(gaps)
    total = sum(gaps)
    dates = range(period)
    bits = (2 * period - 1).bit_length()
    offset = 0
    power = 1
    for gap in gaps:
        offset = 3 * offset + power
        power <<= gap
    start = F(offset, power - 3**period)
    q = start.denominator
    sites = [start.numerator]
    for gap in gaps:
        value, remainder = divmod(3 * sites[-1] + q, 2**gap)
        if remainder or value % 2 == 0:
            raise ValueError(f'inexact gap at {gaps}')
        sites.append(value)
    end = sites.pop()
    checker.check(
        f'primitive lap {gaps}',
        end == sites[0]
        and len(set(sites)) == period
        and all(gcd(x, 6 * q) == 1 for x in sites),
    )

    prefix = list(accumulate(gaps * 2, initial=0))
    heights = [period * prefix[i] - total * i for i in dates]
    floor = min(heights)
    depth, residue = zip(*(divmod(y - floor, period) for y in heights), strict=True)
    high = max(depth)
    clock = [gaps[i] - depth[(i + 1) % period] + depth[i] for i in dates]
    checker.check(
        f'depths and clock {gaps}',
        set(depth) == set(range(high + 1))
        and set(clock) == {1, 2}
        and all(
            period * clock[i] == total + residue[(i + 1) % period] - residue[i]
            for i in dates
        ),
    )

    counts = {}
    for lag in range(1, period):
        base, phase = divmod(lag * total, period)
        # Mark directly by summing the actual gaps.
        delta = [prefix[i + lag] - prefix[i] - base for i in dates]
        counts[lag] = sum(d != 0 for d in delta)
        a = [depth[(i + lag) % period] + (residue[i] < phase) for i in dates]
        forcing = [2 ** a[i] - 2 ** depth[i] for i in dates]
        labels = [
            2 ** a[i] * sites[(i + lag) % period] - 2 ** depth[i] * sites[i]
            for i in dates
        ]
        checker.check(
            f'transfer at {gaps}, lag {lag}',
            counts[lag] > 0
            and all(
                a[i] - depth[i] == delta[i]
                and 0 < abs(labels[i]) <= q * 2 ** (high + 32 * bits)
                and 2 ** clock[i] * labels[(i + 1) % period]
                == 3 * labels[i] + q * forcing[i]
                for i in dates
            ),
        )
        for i in dates:
            if delta[i]:
                continue
            elapsed = 0
            for length in range(1, period + 1):
                j = (i + length) % period
                elapsed += clock[j - 1]
                if delta[j]:
                    break
            checker.check(
                f'free stretch at {gaps}, lag {lag}, date {i}',
                labels[i] % (2**elapsed) == 0
                and labels[j] % (3**length) == 0
                and 2**elapsed * labels[j] == 3**length * labels[i],
            )

    common = gcd(period, total)
    lag = period // common if common > 1 else pow(total, -1, period)
    for origin in dates:
        order = sorted(dates, key=lambda i: (residue[i], (i - origin) % period))
        runs = 1 + sum(depth[i] != depth[j] for i, j in pairwise(order))
        checker.check(
            f'linear runs at {gaps}, origin {origin}',
            runs > high
            and (counts[lag] == runs if common == 1 else counts[lag] <= 2 * runs)
            and period <= 2 * runs * (runs + 32 * bits + q.bit_length()),
        )


def check_cycles(checker: Checker) -> None:
    """Take the strict minimum of each primitive rotation class."""
    positive = negative = 0
    for period in range(2, 8):
        for total in range(period + 1, 2 * period):
            for cuts in combinations(range(1, total), period - 1):
                gaps = tuple(b - a for a, b in pairwise((0, *cuts, total)))
                if any(gaps >= gaps[i:] + gaps[:i] for i in range(1, period)):
                    continue
                check_lap(checker, gaps)
                if 2**total > 3**period:
                    positive += 1
                else:
                    negative += 1
    checker.check('rotation classes by sign', (positive, negative) == (288, 69))


def check_prefix(checker: Checker, length: int) -> None:
    """Delete successive initial coordinates of a two-periodic recurrence."""
    # Labels 2,3 with clocks 1,2 and forcing 0,-1. At date 2j+2
    # the two signed summands have powers of two 3j+1 and 3j+2.
    dates = [0]
    values = [F(2)]
    signs = [1]
    for j in range(length):
        dates.extend([2 * j + 2] * 2)
        values.extend(F(2**i, 3 ** (2 * j + 2)) for i in (3 * j + 1, 3 * j + 2))
        signs.extend([1, -1])
    endpoint = F(2 ** (3 * length + 1), 3 ** (2 * length))
    for first, retained in enumerate(values):
        # Substitute each discarded value using the first surviving coordinate.
        factors = [x / retained for x in values[:first]]
        scale = lcm(*(x.denominator for x in factors))
        rank = len(values) - first
        rows = [[int(scale * c)] + [0] * (rank - 1) for c in factors]
        rows.extend([[scale * int(i == j) for j in range(rank)] for i in range(rank)])
        final = [
            sum(s * x for s, x in zip(signs, col, strict=True))
            for col in zip(*rows, strict=True)
        ]
        checker.check(
            f'endpoint at L={length}, deletion {first}',
            sum(x * y for x, y in zip(final, values[first:], strict=True))
            == scale * endpoint,
        )
        if 4 * dates[first] < length:
            # Expand the determinant at the replaced coordinate.
            saving = v2_fraction(scale * endpoint) - v2_fraction(retained)
            checker.check(
                f'binary frame at L={length}, deletion {first}',
                final[0] != 0
                and (saving >= length + 1 if first == 0 else 2 * saving >= length),
            )
        else:
            # Greedy selection here replaces just the first survivor by W.
            excess = 0
            for t in range(2 * length):
                early = [row for row, z in zip(rows, dates, strict=True) if z <= t]
                excess += fmpz_mat(early).rank() - sum(z <= t for z in dates[first:])
            saving = vp(2 * scale, 3) + dates[first]
            checker.check(
                f'ternary frame at L={length}, deletion {first}',
                rows[0][0] != 0
                and saving >= excess == dates[first]
                and 4 * excess >= length,
            )


def check_thresholds(checker: Checker) -> None:
    """Compare the two quantitative thresholds without forming L."""
    # Use e < 11/4 to allow the common denominator loss of L/64.
    checker.check(
        'local margins at both primes',
        2**32 * 4**17 > 11**17 and 3**16 * 4**17 > 11**17,
    )
    for k in range(16, 65):
        exponent = (16 * (4 * k + 1)) ** (3 * k + 70) * 2**7 * 128**6 * 9**7
        checker.check(
            f'provisional effective bound at k={k}',
            exponent <= k ** (80 * k)
            and exponent + 16 * k**2 + (32 * k).bit_length() < k ** (100 * k)
            and 2 * 4**k * (k + 1) ** 2 <= 2 ** (4 * k),
        )
        checker.check(
            f'descent and Witt bound at k={k}',
            8 * k * (k + 1) <= 16 * k**2
            and 2 + 2 ** (4 * k) <= 2 ** (8 * k)
            and 16 * k**2 < 2**180 * k**12 * (k.bit_length() - 1),
        )
    checker.check(
        'Witt inversion at P=2^256 and splice below it',
        2**256 > 256 * (16 * 2**16) ** 12
        and 2**181 * 2**11 == 2 ** (16 * 12)
        and 260 * 2**11 < 2**20
        and 16**2 * 2 * 2**16 <= 2**40,
    )
    checker.check(
        'effective inversion at log2 P=2^32 and splice below it',
        2**32 >= 16 * 256 * 32
        and 100 * 2 < 256
        and 3**2 > 2**3
        and 9 > 2 * 4
        and 260 * 2**17 < 2**80,
    )


def main() -> int:
    """Run the complete finite check in both modes."""
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    check_cycles(checker)
    for length in (8, 12, 16):
        check_prefix(checker, length)
    check_thresholds(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
