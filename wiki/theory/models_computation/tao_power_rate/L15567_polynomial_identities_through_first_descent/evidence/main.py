"""Check the profile, root product and grouping estimates.

uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15567_polynomial_identities_through_first_descent/evidence/main.py
The finite cases use signed odd offsets, arbitrary small moduli
and exact integers and fractions. Quick mode uses fewer cases.
No check proves a limiting assertion. Both modes take a few
seconds or less on an ordinary laptop.
"""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import gcd, prod

from tools import Checker, evidence_parser


def trace(x, q, length):
    word = j = c = 0
    for i in range(length):
        e = x % 2
        x = (3**e * x + q * e) // 2
        word += e * 2**i
        j += e
        c = 3**e * c + e * 2**i
    return x, word, j, c


def residue_check(limit):
    for q in (-15, -9, -1, 1, 3, 7, 15):
        for a in (-(2**73) + 9, -5, 11, 2**127):
            for length in range(1, limit + 1):
                words = set()
                for j in range(2**length):
                    x = a + abs(q) * j
                    z, w, k, c = trace(x, q, length)
                    if (
                        z * 2**length != 3**k * x + q * c
                        or not 0 <= c <= 3**length - 2**length
                        or (z * 2**length - 3**k * a) % abs(q)
                    ):
                        return False
                    words.add(w)
                if len(words) != 2**length:
                    return False
    return True


def check_fibers(full):
    total = common = 0
    for q in (-9, 1, 3, 5, 15) if full else (1, 3):
        for length in (4, 6) if full else (4,):
            fibers = defaultdict(list)
            for y in range(-192, 193):
                z, _, j, c = trace(y, q, length)
                fibers[z, j].append((y, c))
            for rows in fibers.values():
                r = len(rows)
                if r < 3:
                    continue
                vandermonde = prod(
                    abs(c - d) for i, (_, c) in enumerate(rows) for _, d in rows[:i]
                )
                if not vandermonde:
                    return False, total, common
                for m in (8, 12, 17, 27, 45, 125, 210) if full else (12, 17, 27):
                    g = gcd(q, m)
                    for a, b, c in product(range(-1, 2), repeat=3):
                        if not (a or b) or gcd(a, b, c, m) != 1:
                            continue
                        d = 2 if a else 1
                        lhs = prod(gcd(m, a * y * y + b * y + c) for y, _ in rows)
                        rhs = m**d * g ** (d * r) * vandermonde
                        total += 1
                        common += int(g > 1)
                        if lhs > rhs:
                            return False, total, common
    return total > 0 and common > 0, total, common


def grouping():
    # Use lengths much larger than a machine word to test the floor.
    for m in (1, 2, 3, 9):
        top = 5 * 2 ** (512 * m) + 111
        lengths = [top // 2**i for i in range(512 * m + 1)]
        for gaps in (
            [],
            [1] * (m - 1),
            [top // 2 ** (480 * i + 7) for i in range(m - 1)],
            [top // (i + 3) + 1 for i in range(m - 1)],
        ):
            costs = [Q(sum(g for g in gaps if g < L), L) for L in lengths]
            if sum(costs) > 2 * (m - 1) or min(costs) > Q(1, 256):
                return False
    return True


def endpoint():
    # For M=q^d-1 use U^d-1. For M=q^d use U^d.
    for q in (3, 5, 9, 101):
        for d in range(1, 5):
            for a in (0, 1):
                m = q**d - a
                if m <= 1 or (q**d - a) % m or q**d == a or (a and gcd(m, q) != 1):
                    return False
    return True


def main():
    args = evidence_parser(__doc__).parse_args()
    c = Checker()
    c.check(
        'Parity periods and offset residues on translated progressions',
        residue_check(6 if args.quick else 9),
    )
    ok, n, h = check_fibers(not args.quick)
    c.check(
        f'Root product on {n} fibers and tests including {h} with common factors', ok
    )
    c.check('Geometric grouping with truncated lengths', grouping())
    c.check('Failure at and above the offset threshold', endpoint())
    return c.finish()


if __name__ == '__main__':
    raise SystemExit(main())
