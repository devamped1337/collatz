"""Check the rational slopes, cap, calibration, and site derivatives.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16041_marked_plateau_and_response/evidence/main.py
Uses integers and exact fractions, the standard library, and tools.
Allow a few seconds. Quick mode reduces the start range and the lengths
of the trial lists. No asymptotic claim or full start sum is tested.
"""

from __future__ import annotations

from fractions import Fraction
from functools import cache
from itertools import combinations
from math import comb

from tools import Checker, evidence_parser

DEN = 17920
RHO = 3619


def jump(x: int, changed: bool) -> tuple[int, int]:
    """Return the gap and the next odd site."""
    z = 3 * x + (35 if changed and x == 1201 else 1)
    power = z & -z
    return power.bit_length() - 1, z // power


@cache
def losses(x: int, changed: bool) -> tuple[int, int]:
    """Maximize over all relevant gap prefixes, in units of 1/32."""
    total = small = large = 0
    for k in range(1, 80 * x.bit_length() + 1):
        if x == 1:
            break
        gap, x = jump(x, changed)
        total += 32 * gap
        small = max(small, total - 56 * k)
        large = max(large, total - 63 * k)
    return small, large


@cache
def table(x: int, changed: bool) -> tuple[int, int]:
    """Return the probability numerator and the loss difference in gap units."""
    if x == 1:
        return DEN // 2, 0
    gap, y = jump(x, changed)
    d, e = losses(y, changed)
    rise = max(0, 63 - 32 * gap - e) - max(0, 56 - 32 * gap - d)
    a, b = losses(x, changed)
    return 517 * rise, a - b


@cache
def potential(x: int, changed: bool, a: int, b: int) -> Fraction:
    """Return 2**((b-a)*Q) from the tilted minimum at tilt a/b."""
    least = x**b
    elapsed = 0
    y = x
    while a * elapsed < b * x.bit_length():
        gap, y = jump(y, changed)
        elapsed += gap
        least = min(least, y**b << (a * elapsed))
    return Fraction(least, x**a)


def check_path(check: Checker, start: int, changed: bool, depth: int) -> None:
    """Check the exact mean at every prefix, including trials after one."""
    initial = table(start, changed)[1]
    x = start
    total = fair = 0
    for m in range(1, depth + 1):
        num, _ = table(x, changed)
        total += num
        fair += x == 1
        check.check('rational probability', 0 <= 200 * num <= 179 * DEN)
        if num:
            check.check('head support', potential(x, changed, 53, 256) == x**203)
        _, x = jump(x, changed)
        correction = 517 * (table(x, changed)[1] - initial)
        check.check(
            'prefix mean',
            total == m * RHO + correction + fair * (DEN // 2 - RHO),
        )


def check_cap(check: Checker, x: int, changed: bool) -> None:
    """Compare powers of two directly for several integral cap heights."""
    gap, y = jump(x, changed)
    qx = potential(x, changed, 53, 256)
    qy = potential(y, changed, 53, 256)
    old = potential(x, changed, 1, 16) == x**15
    for n in (20, 30, 40, 520):
        cap = 1 << (203 * 3 * n // 10)
        # This is 2**203 raised to t*c(x) + B(Ux) - B(x).
        scale = Fraction(y << gap, x) ** 53 * min(qy, cap) / min(qx, cap)
        check.check('dominates old table', scale**4 >= (1 << 203 if old else 1))
        if qx < cap:
            check.check('probability cap', scale**5 <= 1 << (203 * 6))
            check.check('support after clipping', scale == 1 or qx == x**203)


def check_cycle(check: Checker) -> None:
    """Compute a full lap and calibrate a nonintegral number of laps."""
    x = 1201
    sites = []
    for _ in range(41):
        sites.append(x)
        _, x = jump(x, True)
    check.check('period and return', x == 1201 and len(set(sites)) == 41)
    nums = [table(x, True)[0] for x in sites]
    check.check('mean on the cycle', sum(nums) == 41 * RHO)
    check.check('center dates', sum(losses(x, True)[0] == 0 for x in sites) == 10)
    for x in sites:
        check_cap(check, x, True)
    length = 513
    raw = [nums[i % 41] for i in range(length)]
    factor = Fraction(length * RHO, sum(raw))
    check.check('multiplier before the cap', factor == Fraction(57, 59))
    probs = [factor * x / DEN for x in raw]
    check.check('admissible', max(probs) <= Fraction(47, 50))
    check.check('calibrated mean', sum(probs) == Fraction(length * 517, 2560))
    # Use only the distinct sites in the first lap for the weighted change.
    variance = [p * (1 - p) for p in probs[:41] if p]
    delta = [v / 32 for v in variance]
    cost = sum(d * d / v for d, v in zip(delta, variance, strict=True))
    check.check('weighted cost attained', sum(delta) ** 2 == cost * sum(variance))


def integral(word: tuple[int, ...], rank: int) -> Fraction:
    """Integrate the probability of rank successes with affine trial probabilities."""
    if rank < 0 or rank > len(word):
        return Fraction()
    result = Fraction()
    for wins in combinations(range(len(word)), rank):
        coeffs = [1]
        for i, site in enumerate(word):
            constant, slope = (1, 1 + site)
            if i not in wins:
                constant, slope = 8 - constant, -slope
            row = [0] * (len(coeffs) + 1)
            for k, value in enumerate(coeffs):
                row[k] += value * constant
                row[k + 1] += value * slope
            coeffs = row
        result += sum(Fraction(x, k + 1) for k, x in enumerate(coeffs))
    return result / 8 ** len(word)


def terminal(nums: list[int], rank: int) -> int:
    """Compute the last-trial probability numerator by multiplying factors."""
    row = [1] + [0] * (rank - 1)
    for p in nums[:-1]:
        for k in range(rank - 1, 0, -1):
            row[k] = row[k] * (8 - p) + row[k - 1] * p
        row[0] *= 8 - p
    return row[-1] * nums[-1]


def check_derivative(check: Checker, word: tuple[int, ...], rank: int) -> None:
    """Compare with changing earlier probabilities in a uniform random order."""
    m = len(word)
    cumulative = [Fraction() for _ in range(3)]
    for size, sign in ((m, 1), (m - 1, -1)):
        for i, site in enumerate(word[:size]):
            other = word[:i] + word[i + 1 : size]
            cumulative[site] += sign * (1 + site) * integral(other, rank - 1) / 8
    direct = [Fraction() for _ in range(3)]
    for i, site in enumerate(word):
        others = [k for k in range(m) if k != i]
        for count in range(m):
            for earlier in combinations(others, count):
                nums = [1] * m
                for k in earlier:
                    nums[k] += 1 + word[k]
                before = terminal(nums, rank)
                nums[i] += 1 + site
                gain = terminal(nums, rank) - before
                direct[site] += Fraction(gain, m * comb(m - 1, count) * 8**m)
    check.check(f'integrated site measure at rank {rank}', cumulative == direct)
    change = terminal([2 + s for s in word], rank) - terminal([1] * m, rank)
    check.check('total change', sum(direct) == Fraction(change, 8**m))


def main() -> int:
    """Run the path, cycle, and derivative tests."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    last, depth, width = (31, 8, 5) if args.quick else (127, 24, 8)
    print(f'Odd starts through {last}, depth {depth}, trial lists through {width}.')
    for changed in (False, True):
        for start in range(1, last + 1, 2):
            check_path(check, start, changed, depth)
            if start > 1:
                check_cap(check, start, changed)
    check_path(check, 1201, True, 82)
    check_cycle(check)
    for m in range(3, width + 1):
        for rank in range(1, m + 1):
            check_derivative(check, tuple(i % 3 for i in range(m)), rank)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
