"""Compare inverse lists, their forced prefixes, and signed visit sums.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15874_prescribed_inverse_gaps_at_one_depth/evidence/main.py
Use integers and exact fractions for lists through n=9 at odds through
511 and first visits through time 12 at odds through 31. Quick uses n=6,
127, 8, and 15. Runs take a few seconds or less. No limit is checked.
"""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import comb

from tools import Checker, evidence_parser


def path(x, t):
    d = peak = 0
    weight = Q(1)
    positions = []
    for i in range(t):
        if x % 2:
            positions.append(i)
            weight *= Q(3 * x, 3 * x + 1)
            x = (3 * x + 1) // 2
            d += 1
            peak = max(peak, d)
        else:
            x //= 2
            d -= 1
    return x, peak, d, weight, positions


def lists(n, bound, check):
    modulus = 3**n
    duration = 2 * n - 1
    inverse = set()
    prefixes = 0
    for initial in combinations(range(1, duration), n - 1):
        positions = initial + (duration,)
        if any(t > 2 * i - 1 for i, t in enumerate(positions, 1)):
            continue
        residue = sum(3**i * pow(2, -t, modulus) for i, t in enumerate(positions))
        for y in range(residue % modulus, bound + 1, modulus):
            if y % 2 == 0:
                continue
            z, prev = y, 0
            for t in positions:
                z, rem = divmod(2 ** (t - prev) * z - 1, 3)
                check.check(
                    f'inversion {y}, {positions}, {t}',
                    rem == 0 and z > 0 and z % 2 == 1,
                )
                prev = t
            offsets = tuple(duration - t for t in reversed(positions))
            inverse.add((y, z, offsets))
            shift = 0
            for p, j in enumerate(offsets, 1):
                length = j + 1
                shift = 3 * shift + 2**j
                h = 1 + length - 2 * p
                u = path(z, length)[0]
                end, peak, excess, weight, _ = path(u, duration - length)
                check.check(
                    f'prefix {n}, {y}, {z}, {length}',
                    end == y
                    and peak == excess == h
                    and weight / u == Q(3 ** (n - p), y * 2 ** (duration - length))
                    and (2**length * u - shift - 3**p * (z % 9)) % 3 ** (p + 2) == 0,
                )
                prefixes += 1
    direct = set()
    for z in range(1, bound * 2**duration // modulus + 1, 2):
        y, peak, excess, weight, offsets = path(z, duration)
        if y % 2 and y <= bound and peak == excess == 1:
            check.check(
                f'list weight {n}, {y}, {z}', weight / z == Q(2 * modulus, 4**n * y)
            )
            direct.add((y, z, tuple(offsets)))
    check.check(f'complete lists at depth {n}', inverse == direct)
    return len(direct), prefixes


def probability(t, d):
    if abs(d) > t or (t - d) % 2:
        return Q(0)
    return Q(comb(t, (t - d) // 2), 2**t)


def first_visits(y, depth, e, a, check):
    """Expand odd predecessor weights after canceling the even branch."""
    source = defaultdict(Q)
    source[0, a] = Q(1, y)
    row = [y]
    for t in range(depth + 1):
        direct = defaultdict(Q)
        children = []
        for u in row:
            end, peak, d, product, _ = path(u, t)
            check.check(f'visit from {u} at {t}', end == y)
            children.append(2 * u)
            odd, rem = divmod(2 * u - 1, 3)
            legal = rem == 0 and odd != y
            if legal:
                children.append(odd)
            r = d + a
            if r >= peak:
                weight = product**e / u
                direct[r] += weight
                source[t + 1, r + 1] -= weight / 2
                if legal:
                    source[t + 1, r + 1] += weight * Q(u, odd) * Q(3 * odd, 2 * u) ** e
        for h in range(t + a + 1):
            predicted = sum(
                weight * (probability(t - l, r - h) - probability(t - l, r + h + 2))
                for (l, r), weight in source.items()
                if l <= t
            )
            check.check(f'walk sum {y}, {t}, {h}, {a}, {e}', predicted == direct[h])
        row = children


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    size, bound, depth, last = (6, 127, 8, 15) if args.quick else (9, 511, 12, 31)
    rows = [lists(n, bound, check) for n in range(1, size + 1)]
    print(
        'Depth, largest target, lists, prefixes', (size, bound, *map(sum, zip(*rows)))
    )
    for y in range(1, last + 1, 2):
        for e in (0, 1):
            for a in range(5):
                first_visits(y, depth, e, a, check)
    print('First-visit depth and largest target', (depth, last))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
