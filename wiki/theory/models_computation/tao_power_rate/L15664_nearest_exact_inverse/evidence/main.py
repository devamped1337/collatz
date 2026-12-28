"""Test carries, delayed odd steps and displacements for the shortcut.

Run at the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15664_nearest_exact_inverse/evidence/main.py
Add --quick for shorter ranges. Both modes use exact arithmetic and
take a few seconds or less. The repository tools are required.
"""

from fractions import Fraction
from itertools import combinations

from tools import Checker, evidence_parser


def walk(x, steps):
    ones = []
    for i in range(steps):
        if x % 2:
            ones.append(i)
            x = (3 * x + 1) // 2
        else:
            x //= 2
    return x, tuple(ones)


def carry(ones):
    value = 0
    for i in ones:
        value = 3 * value + (1 << i)
    return value


def check_words(check, limit):
    for j in range(1, limit + 1):
        matches = 0
        for r in range(1, j + 1):
            modulus = 3**r
            factor = pow(2**j, -1, modulus)
            for ones in combinations(range(j), r):
                c = carry(ones)
                n = (c * factor) % modulus
                x, rem = divmod((n << j) - c, modulus)
                if not rem and x > 0 and walk(x, j) == (n, ones):
                    matches += 1
        check.check(f'positive lifts at date {j}', matches == 2**j - 1, str(matches))


def small_carries(r, limit):
    for ones in combinations(range(limit.bit_length()), r):
        c = carry(ones)
        if c <= limit:
            yield c


def check_boundary(check, limit):
    for r in range(1, limit + 1):
        modulus = 3**r
        matches = 0
        for w in (
            0,
            Fraction(1, 5),
            Fraction(1, 4),
            1,
            Fraction(13, 10),
            4,
            Fraction(3, 2) ** r,
        ):
            bound = int(modulus + 2**r * w)
            expected = {c % modulus for c in small_carries(r, bound)}
            q = max(i for i in range(1, r + 1) if 3**i <= (2 + w) * 2**i)
            base = modulus - 2 ** (r - q) * 3**q
            actual = {
                (base + (c << (r - q))) % modulus
                for c in small_carries(q, int(3**q + 2**q * w))
            }
            if w < Fraction(1, 4) and expected != {
                modulus - 2**r,
                modulus - 2 ** (r - 1),
            }:
                continue
            if w == 1 and r >= 2 and len(expected) != 4:
                continue
            matches += actual == expected
        check.check(f'suffix reduction and transition at r={r}', matches == 7)


def remainder(k, u, r):
    """Evaluate k-u/3^r until the rth odd departure, keeping a reduced numerator."""
    d = 3**r
    x = k * d - u
    while d > 1:
        if x % 2:
            d //= 3
            x = (x + d) // 2
        else:
            x //= 2
    return x


def check_displacements(check, limit):
    for r in range(1, limit + 1):
        modulus = 3**r
        observed = {
            (u, k, z)
            for u in range(1, modulus)
            if u % 3
            for k in range(-2, 3)
            if (z := remainder(k, u, r)) <= 0
        }
        expected = set()
        bound = 3 * modulus
        for ones in combinations(range(bound.bit_length()), r):
            c = carry(ones)
            scale = 2 ** (ones[-1] + 1)
            for d in range((bound - 1 - c) // scale + 1):
                multiple, u = divmod(c + scale * d, modulus)
                if u % 3:
                    expected.add((u, -multiple, -d))
        check.check(
            f'nonpositive remainders at r={r}', observed == expected, str(len(observed))
        )


def check_mergers(check, quick):
    for x, radius, half in [(37, 1, 5), (2660, 2, 8)]:
        d = 2 * half
        width = 3 if quick else 6
        count = 0
        for lift in range(1 << width):
            center = x + (lift << d)
            target, word = walk(center, d)
            n, suffix = walk(target, width)
            offsets = range(center - radius, center + radius + 1)
            merged = {(y, len(bits)) for y, bits in (walk(z, half) for z in offsets)}
            final = {
                (y, len(bits)) for y, bits in (walk(z, d + width) for z in offsets)
            }
            composed = 3 ** len(suffix) * carry(word) + (carry(suffix) << d)
            r = half + len(suffix)
            if (
                len(merged) == 1
                and final == {(n, r)}
                and composed == (n << (d + width)) - 3**r * center
            ):
                count += 1
        check.check(f'common prefix and suffix at radius {radius}', count == 1 << width)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    check_words(check, 7 if args.quick else 11)
    check_boundary(check, 5 if args.quick else 9)
    check_displacements(check, 4 if args.quick else 7)
    check_mergers(check, args.quick)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
