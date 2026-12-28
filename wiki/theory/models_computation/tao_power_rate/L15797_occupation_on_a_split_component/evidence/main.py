"""Check affine restarts, switched profiles, reflection and occupation.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15797_occupation_on_a_split_component/evidence/main.py
at repository root. Allow several seconds for the exact calculations.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb

from tools import Checker, evidence_parser


def track(x: int, n: int) -> tuple[int, int, int]:
    """Start at x/9 and return nine times site, count and word numerator."""
    j = offset = 0
    for t in range(n):
        if x & 1:
            x = 3 * x + 9
            j += 1
            offset = 3 * offset + (1 << t)
        x //= 2
    return x, j, offset


def restarts(checker: Checker, n: int) -> None:
    """Read all binary prefixes and compare the four lifts through two more bits."""
    tested = ties = merged = 0
    for a, b in [(0, 9), (1, 0), (-2, 0), (-1, -4), (2, 7)]:
        slope = 3 ** (a + 2)
        signed = offsets = 0
        for w in range(1 << n):
            x, j, p = track(9 * w, n)
            y, k, q = track(slope * w + b, n)
            d = a + k - j
            ratio = Fraction(3) ** d
            intercept = (y - ratio * x) / 9
            expected = (Fraction(3**k * b, 9) + q - ratio * p) / (1 << n)
            if intercept != expected:
                raise ArithmeticError((w, a, b, d, intercept, expected))
            ordered = intercept if d >= 0 else -(3 ** (-d)) * intercept
            if (b * 3**k) % 9 == 0 and ordered.denominator != 1:
                raise ArithmeticError((w, a, b, d, ordered))
            signed += d
            offsets += q
            ties += d == 0 and x != y
            merged += d == 0 and x == y
            suffixes = set()
            for z in range(4):
                u = w + (z << n)
                v, j1, _ = track(9 * u, n)
                v1, k1, _ = track(slope * u + b, n)
                if (j1, k1, v1) != (j, k, ratio * v + 9 * intercept):
                    raise ArithmeticError((w, a, b, z, v, v1))
                suffixes.add((v // 9) % 4)
                x2, j2, _ = track(9 * u, n + 2)
                y2, k2, _ = track(slope * u + b, n + 2)
                if d == 0 and x == y and (x2, j2) != (y2, k2 + a):
                    raise ArithmeticError((w, a, b, z, x2, y2))
                tested += 1
            if len(suffixes) != 4:
                raise ArithmeticError((w, suffixes))
        checker.check(f'signed gap at {(a, b)}', signed == a << n)
        checker.check(f'offset mean at {(a, b)}', 4 * offsets == n << (2 * n))
    checker.check('ties and mergers', ties > 0 and merged > 0)
    print(f'{tested} lifts, {ties} unmerged ties, {merged} mergers')


def switches(checker: Checker, n: int) -> None:
    """Try profiles with all possible interiors and both orientations."""
    tested = 0
    for bits in product((0, 1), repeat=n):

        def label(j: int, profile: tuple[int, ...] = bits) -> int:
            return profile[j] if 0 <= j < n else int(j >= n)

        b = sum(bits) - n
        levels = range(-2 * n, 3 * n + 1)
        changes = sum(label(j) != label(j - 1) for j in levels)
        deviations = sum(label(j) != (j + b >= 0) for j in levels)
        for d in range(-n, n + 1):
            if sum(label(j + d) - int(j >= 0) for j in levels) != b + d:
                raise ArithmeticError((bits, d))
            for i in (0, 1):
                ideal = {
                    j
                    for j in levels
                    if (-d <= j + b < 0 if i == 0 else 0 <= j + b < -d)
                }
                actual = {j for j in levels if label(j) == i and label(j + d) != i}
                bound = min(2 * deviations, abs(d) * (1 + changes))
                if len(ideal ^ actual) > bound or len(ideal) != max(0, (-1) ** i * d):
                    raise ArithmeticError((bits, d, i))
                tested += 1
    checker.check('profile comparisons', tested == 2 * (2 * n + 1) * 2**n)
    print(f'{tested} oriented profile comparisons')


def reflection(checker: Checker, n: int) -> None:
    """Compare the killed walk with the sum over a reflected interval."""
    tested = 0
    for t in range(1, n + 1):
        free = Counter({2 * j - t: comb(t, j) for j in range(t + 1)})
        for a in range(1, n + 1):
            alive = Counter({a: 1})
            for _ in range(t):
                step = Counter()
                for x, count in alive.items():
                    step[x + 1] += count
                    if x > 1:
                        step[x - 1] += count
                alive = step
            for z in range(t + a + 1):
                tail = sum(count for x, count in alive.items() if x > z)
                interval = sum(free[z - j] + free[z + j + 1] for j in range(a))
                if tail != interval:
                    raise ArithmeticError((a, t, z, tail, interval))
                tested += 1
    checker.check('reflected interval comparisons', tested == n**2 * (n + 2))
    print(f'{tested} reflected tails')


def occupation(checker: Checker, n: int) -> None:
    """Count visits before each lazy step and compare with the running minimum."""
    totals = Counter()
    for increments in product((-1, 0, 0, 1), repeat=n):
        x = low = visits = 0
        for step in increments:
            visits += x == low
            x += step
            low = min(low, x)
        totals['regulator'] -= low
        totals['visits'] += visits
    checker.check(
        'lazy reflection factor', totals['visits'] == 4 * totals['regulator'] > 0
    )
    print(f'{totals["visits"]} visits, {totals["regulator"]} units of regulation')


def main() -> int:
    """Run the four finite comparisons."""
    n = 5 if evidence_parser(__doc__).parse_args().quick else 8
    checker = Checker()
    restarts(checker, n + 1)
    switches(checker, n)
    reflection(checker, 2 * n)
    occupation(checker, n)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
