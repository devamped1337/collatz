"""Check positive lifts, the loss at each endpoint and the first real moment.

Run from the repository root with uv run --no-sync python and this file.
Both modes use only integer and rational arithmetic on finite samples.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb

from tools import Checker, evidence_parser


def step(x):
    t = 3 * x + 1
    g = (t & -t).bit_length() - 1
    return t >> g, g


def positive_lifts(times):
    """Compare a congruence inversion with two actual positive odd paths."""
    h = times[-1]
    modulus = 3 ** len(times)
    offset = sum(3**i << (h - t) for i, t in enumerate(times))
    r = offset * pow(1 << h, -1, modulus) % modulus
    if not r % 2:
        r += modulus
    if not (1 <= r < 2 * modulus and offset < r << h):
        return False
    for y in (r, r + 2 * modulus):
        x = y
        for j, t in enumerate(times):
            gap = t - (times[j - 1] if j else 0)
            x, remainder = divmod((x << gap) - 1, 3)
            if remainder or x <= 0 or not x % 2:
                return False
        if modulus * x + offset != y << h:
            return False
        z = x
        numerator = denominator = 1
        for i in range(len(times) - 1, -1, -1):
            numerator *= 3 * z
            denominator *= 3 * z + 1
            z, gap = step(z)
            if gap != times[i] - (times[i - 1] if i else 0):
                return False
        if z != y or (denominator - numerator) * (y << h) != denominator * offset:
            return False
        # Clear denominators in the two expressions for (1-q_n)/x.
        if (denominator - numerator) * (y << h) * ((y << h) - offset) != (
            denominator * x * modulus * offset
        ):
            return False
    return True


def compare_losses(limit, depth, check):
    """Sum the total loss by source and independently charge each departure."""
    direct = [Counter() for _ in range(depth + 1)]
    charges = [Counter() for _ in range(depth)]
    for x in range(1, limit + 1, 2):
        y, elapsed, product = x, 0, Fraction(1)
        for j in range(depth):
            charges[j][y] += Fraction(3**j, (y * (3 * y + 1)) << elapsed)
            product *= Fraction(3 * y, 3 * y + 1)
            y, gap = step(y)
            elapsed += gap
            direct[j + 1][y] += (1 - product) / x
    charged = [Counter() for _ in range(depth + 1)]
    for j, row in enumerate(charges):
        for u, weight in row.items():
            y = u
            for n in range(j + 1, depth + 1):
                y, _ = step(y)
                charged[n][y] += weight
    for n in range(1, depth + 1):
        check.check(f'loss at all endpoints at depth {n}', direct[n] == charged[n])


def finite_moments(depth, check):
    """Compare all words with the branch recursion at every ternary residue."""
    # A pair stores 3^j and 2^t Y_w. Append one bit at the source end.
    words = [(1, 0)]
    mass = [1]
    moment = [0]
    for t in range(1, depth + 1):
        words = [
            (slope * 3**bit, 2 * offset + bit * slope)
            for slope, offset in words
            for bit in (0, 1)
        ]
        total = 3**t
        # Clear 2^t from the mass and 4^t from the first moment.
        weights = [0] * total
        marks = [0] * total
        for y in range(total):
            for slope, offset in words:
                if ((y << t) - offset) % slope == 0:
                    weights[y] += slope
                    marks[y] += slope * offset
        for y in range(total):
            even = 2 * y % len(mass)
            weight, mark = mass[even], moment[even]
            if y % 3 == 2:
                odd = ((2 * y - 1) // 3) % len(mass)
                weight += 3 * mass[odd]
                mark += 9 * moment[odd] + (3 * mass[odd] << (t - 1))
            if (weight, mark) != (weights[y], marks[y]):
                check.check('two branch terms', False, str((t, y)))
                return
        check.check(f'mean mass at length {t}', sum(weights) == total << t)
        check.check(
            f'mean first moment at length {t}', 4 * sum(marks) == t * total * 4**t
        )
        mass, moment = weights, marks


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    gaps, limit, depth, bits = (3, 63, 8, 5) if args.quick else (4, 255, 16, 7)
    for n in range(1, gaps + 1):
        count = sum(
            positive_lifts(times) for times in combinations(range(1, 8 * n + 1), n)
        )
        check.check(f'both lifts on {count} words of {n} gaps', count == comb(8 * n, n))
    compare_losses(limit, depth, check)
    finite_moments(bits, check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
