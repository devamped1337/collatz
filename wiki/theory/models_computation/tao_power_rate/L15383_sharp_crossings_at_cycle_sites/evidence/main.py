"""Check the rational crossings and finite profile calculations of L15383.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15383_sharp_crossings_at_cycle_sites/evidence/main.py
from the repository root. Allow ten CPU seconds with tools and exact integer
and rational arithmetic. The full check covers all gaps with total at most
8n through depth four and total at most 16 through depth eight. Quick mode
stops the full-cutoff check at depth three. No limit is tested.
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Iterator
from fractions import Fraction
from itertools import combinations, pairwise
from math import comb, isqrt

from tools import Checker, evidence_parser, syr_step

BOUND = Fraction(29, 20)


def require(ok: bool, message: str) -> None:
    """Enforce a finite identity in either Python optimization mode."""
    if not ok:
        raise ValueError(message)


def lifts(n: int, cap: int) -> Iterator[tuple[int, int, int, int]]:
    """Yield the scaled offset, scale, least odd lift and original start."""
    q = 3**n
    for ends in combinations(range(1, cap + 1), n):
        scale = 1 << ends[-1]
        top = sum(3**i << (ends[-1] - t) for i, t in enumerate(ends))
        y = top * pow(scale, -1, q) % q
        if y % 2 == 0:
            y += q
        x, rem = divmod(scale * y - top, q)
        require(rem == 0 and 0 < x < 2 * scale and x % 2 == 1, 'positive odd precursor')
        yield top, scale, y, x


def check_jumps(checker: Checker, depth: int) -> None:
    """Recover the ordinary transition from all inverse words, including ties."""
    for n in range(1, depth + 1):
        lap = Fraction(4, 3) ** n
        count = 0
        arrivals = []
        for top, scale, y, x in lifts(n, 8 * n):
            z, duration = x, 0
            for _ in range(n):
                z, gap = syr_step(z)
                duration += gap
            require(z == y and 1 << duration == scale, 'forward recovery')
            # The next product for a second lift must be below the threshold.
            larger = y + 2 * 3**n
            require(
                20 * (3 * larger + 1) * scale < 87 * (larger * scale - top),
                'second lift',
            )
            if y == 1:
                arrivals.append((Fraction(scale, scale - top) / lap, Fraction(1, x)))
            else:
                require(
                    20 * (3 * y + 1) * scale < 87 * (y * scale - top),
                    'unexpected crossing away from one',
                )
            count += 1
        require(count == comb(8 * n, n), 'incomplete duration range')
        # For R = (4/3)^n u in the transition, use every breakpoint
        # and one interior value on either side of it.
        jumps = {
            Fraction(1 << g, (1 << g) - 1): Fraction(3, (1 << g) - 1)
            for g in range(4, 6 * n + 3, 2)
        }
        edges = sorted([Fraction(1), *jumps, Fraction(4, 3)])
        tests = list(jumps) + [(left + right) / 2 for left, right in pairwise(edges)]
        for u in tests:
            actual = sum(mass for a, mass in arrivals if a <= u < 4 * a / 3)
            expected = 1 + sum(mass for s, mass in jumps.items() if u < s)
            require(actual == expected, 'ordinary transition or tie')
        checker.check(
            f'n={n}, {count} full-cutoff words, {len(tests)} transition tests',
            len(jumps) == 3 * n and len(tests) == 6 * n + 1,
        )


def series(x: Fraction, r: int) -> Fraction:
    """Evaluate the rational correction series by nested multiplication."""
    value = Fraction()
    for j in range(r, 0, -1):
        value = x * (Fraction(1, j) + value)
    return value


def check_windows(checker: Checker, cap: int) -> None:
    """Compare the four measures from compressed words and direct trajectories."""
    observed: Counter[tuple[int, int, str]] = Counter()
    expected: Counter[tuple[int, int, str]] = Counter()
    depth = cap // 2
    forward = Counter()
    for n in range(1, depth + 1):
        r = isqrt(n)
        for top, scale, y, _ in lifts(n, cap):
            v = y * scale - top
            if n <= 3 and y * scale < 2 * v:
                observed[n, y, 'low rectangle'] += Fraction(2 * 3**n, (3 * y + 1) * v)
            if 20 * (3 * y + 1) * scale <= 87 * v:
                continue
            mass = Fraction(3**n, v)
            u = Fraction(v, y * scale)
            w = Fraction(3 * v, (3 * y + 1) * scale)
            for threshold in (BOUND, Fraction(2)):
                if w < 1 / threshold <= u:
                    observed[n, y, f'sharp {threshold}'] += mass
            overlap = min(u, 1 / BOUND) - max(w, 1 / (2 * BOUND))
            observed[n, y, 'smooth'] += mass * 2 * BOUND * max(0, overlap)
            j = (y * scale // v).bit_length() - 1
            d = series(Fraction(1, 3 * y + 1), r) / series(Fraction(1, 2), r)
            if r <= j < 2 * r:
                observed[n, y, 'rectangle'] += mass * d / r
            observed[n, y, 'tent'] += mass * d * max(0, r - abs(j - 2 * r)) / r**2

    # Every word of total l has exactly one representative x < 2^(l+1).
    # Form the product from its individual factors, independently of the offset.
    for x in range(1, 2 << cap, 2):
        y, duration = x, 0
        numerator, denominator = 1, 1
        for n in range(1, depth + 1):
            z, gap = syr_step(y)
            duration += gap
            if duration > cap:
                break
            numerator *= 3 * y + 1
            denominator *= 3 * y
            y = z
            if x >= 2 << duration:
                continue
            forward[n] += 1
            if n <= 3 and numerator < 2 * denominator:
                expected[n, y, 'low rectangle'] += series(Fraction(1, 3 * y + 1), 1) / (
                    x * series(Fraction(1, 2), 1)
                )
            if 20 * numerator * (3 * y + 1) <= 29 * denominator * 3 * y:
                continue
            start = Fraction(numerator, denominator)
            end = start * Fraction(3 * y + 1, 3 * y)
            for threshold in (BOUND, Fraction(2)):
                if start <= threshold < end:
                    expected[n, y, f'sharp {threshold}'] += Fraction(1, x)
            # Integrate 2 exp(-u) from the first to the second clipped log ratio.
            left = max(BOUND, min(start, 2 * BOUND))
            right = max(BOUND, min(end, 2 * BOUND))
            expected[n, y, 'smooth'] += 2 * BOUND * (1 / left - 1 / right) / x
            r = isqrt(n)
            d = sum(Fraction(1, j * (3 * y + 1) ** j) for j in range(1, r + 1))
            d /= sum(Fraction(1, j * 2**j) for j in range(1, r + 1))
            if 2**r <= start < 2 ** (2 * r):
                expected[n, y, 'rectangle'] += d / (x * r)
            steps = sum(2**j <= start for j in range(1, 3 * r + 1))
            expected[n, y, 'tent'] += (
                d * max(0, min(steps - r, 3 * r - steps)) / (x * r**2)
            )
    checker.check(
        f'inverse and forward measures at depths 1 to {depth}, duration at most {cap}',
        observed == expected
        and all(forward[n] == comb(cap, n) for n in range(1, depth + 1))
        and {key for (_, _, key), v in expected.items() if v}
        == {'sharp 29/20', 'sharp 2', 'smooth', 'rectangle', 'low rectangle', 'tent'},
    )


def check_phases(checker: Checker) -> None:
    """Exercise the circle partition on a separate three-site orbit."""
    # For 3x+5 the odd cycle 19,31,49 has three different correction factors.
    cycle = [19, 31, 49]
    factors = [Fraction(3 * x + 5, 3 * x) for x in cycle]
    lap = Fraction(1)
    gaps = 0
    for i, x in enumerate(cycle):
        y, g = syr_step(x, b=5)
        require(y == cycle[(i + 1) % 3], 'auxiliary lap')
        gaps += g
        lap *= factors[i]
    require(lap == Fraction(1 << gaps, 27), 'lap cost')
    tested = 0
    for phase in range(3):
        # First arrival products in the three possible starting phases.
        marks = {}
        cost = Fraction(1)
        for j in range(3):
            i = (phase + j) % 3
            marks[i] = cost
            cost *= factors[i]
        for index, first in marks.items():
            for turn in range(-3, 4):
                for scalar in (Fraction(1), (1 + factors[index]) / 2):
                    t = first * lap**turn * scalar
                    hits = [
                        i
                        for i, mark in marks.items()
                        for j in range(-4, 5)
                        if mark * lap**j <= t < mark * lap**j * factors[i]
                    ]
                    require(hits == [index], 'unique arc and correct side of tie')
                    tested += 1
    checker.check(f'{tested} auxiliary arc partitions', tested == 126)


def main() -> int:
    """Select the word bounds and run the finite checks."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    check_jumps(checker, 3 if args.quick else 4)
    check_windows(checker, 16)
    check_phases(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
