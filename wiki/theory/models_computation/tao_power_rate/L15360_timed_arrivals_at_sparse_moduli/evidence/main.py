"""Check the line identities, signed lifts and deadline margins of L15360.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15360_timed_arrivals_at_sparse_moduli/evidence/main.py
from the repository root. Both modes use integers, rationals and tools.
Allow a few seconds for small complete boxes and selected large exponents.
These tests do not reach the limiting laws or the progression comparison.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import combinations, pairwise
from math import gcd, isqrt

from tools import Checker, collatz_t, evidence_parser, log2_enclosure, prefix_affine, v2


def check_lines(checker: Checker, base: int, size: int) -> None:
    """Invert each pair of lines using the two real strips and the congruence."""
    scale = base * size
    indices = range((size + 1) // 2, 2 * size + 1)
    points = range((scale + 1) // 2, 5 * scale + 1)
    count = (scale + 7) // 8
    total = 0
    for v, w in combinations(indices, 2):
        gap = w - v
        image = {
            (b * v + c, b * w + c) for b in range(base, 2 * base) for c in range(count)
        }
        recovered = {
            (u, z)
            for u in points
            for z in range(u + base * gap, min(u + 2 * base * gap, points.stop), gap)
            if 0 <= 8 * (w * u - v * z) < gap * scale
        }
        if image != recovered or len(image) != count * base:
            raise ArithmeticError((base, size, v, w))
        total += len(recovered)
    checker.check(
        f'line lattices B={base} V={size}',
        total == len(indices) * (len(indices) - 1) // 2 * base * count > 0,
    )


def check_energy(checker: Checker, base: int, size: int) -> None:
    """Group roots by exact order and sum their contributions by differences."""
    scale = base * size
    frequencies = Counter(
        Fraction(a, d) for d in range(1, 2 * size + 1) for a in range(d)
    )
    ordered = [*sorted(frequencies), Fraction(1)]
    checker.check(
        f'circle and multiplicities V={size}',
        all(y - x >= Fraction(1, 4 * size**2) for x, y in pairwise(ordered))
        and all(k == 2 * size // x.denominator for x, k in frequencies.items()),
    )

    bound = 1
    while bound < 2 * size:
        block = [x for x in ordered if bound < x.denominator <= 2 * bound]
        if block:
            circle = [*block, 1 + block[0]]
            if any(y - x < Fraction(1, 4 * bound**2) for x, y in pairwise(circle)):
                raise ArithmeticError((base, size, bound))
        bound *= 2

    # The Ramanujan sum at a difference t is the complete root sum
    # minus contributions from all proper divisors of the order.
    row = [((u**2 + 3 * u) % 11) - 5 for u in range(scale // 2, 2 * scale)]
    pairs = Counter()
    for i, x in enumerate(row):
        for j, y in enumerate(row):
            pairs[abs(i - j)] += x * y
    primitive = {}
    total = 0
    weighted = 0
    for h in range(1, 2 * size + 1):
        primitive[h] = {
            t: h * (t % h == 0)
            - sum(primitive[d][t] for d in range(1, h) if h % d == 0)
            for t in pairs
        }
        energy = sum(pairs[t] * primitive[h][t] for t in pairs)
        if energy < 0:
            raise ArithmeticError((size, h))
        weighted += energy * (2 * size // h)
        total += h * sum(sum(row[a::h]) ** 2 for a in range(h))
    checker.check(f'folded and primitive energies V={size}', weighted == total > 0)


def check_classes(checker: Checker, n: int, depth: int, b: int) -> None:
    """Enumerate the whole octave of each intercept, retaining its actual index."""
    size = 2**n
    q = (b << depth) - 1
    scale = b * size
    label = f'n={n} q={q}'
    residues = set()
    excluded = 0
    columns = {}
    for c in range(scale // 8):
        shift = c << depth
        residue = shift % q
        residues.add(residue)
        reduced = gcd(c, q) == 1
        excluded += not reduced
        if reduced != (gcd(q, residue) == 1):
            raise ArithmeticError((q, c))
        first = size - shift // q
        starts = range(q * size + residue, 2 * q * size, q)
        if not (
            len(starts) == size
            and size // 2 <= first <= size
            and first + size >= 3 * size // 2
        ):
            raise ArithmeticError((q, c, first))
        for v, x in enumerate(starts, start=first):
            bits, j, offset = prefix_affine(v, depth, b=-1)
            reflected, rem = divmod(3**j * v + offset, 2**depth)
            if rem or not 1 <= reflected <= (3**j * v) >> depth:
                raise ArithmeticError((q, v, reflected))
            y = x
            for bit in bits:
                if y % 2 != bit or 4 * y <= scale:
                    raise ArithmeticError((q, v, c, y))
                y = collatz_t(y)
            columns[v, c] = y
            if y != 3**j * (b * v + c) - reflected or 4 * y <= scale:
                raise ArithmeticError((q, v, c, y))
    checker.check(f'octaves and lifts {label}', len(residues) == scale // 8)

    # The inner half stays in the sample for every c. A binary part
    # of the c stride is removed by advancing its fixed prefix.
    for v in range(size, 3 * size // 2):
        j = prefix_affine(v, depth, b=-1)[1]
        for stride in (1, 2, 6, 12):
            shift = v2(stride)
            for start in range(min(stride, scale // 8)):
                images = []
                for c in range(start, scale // 8, stride):
                    y = columns[v, c]
                    for _ in range(shift):
                        y = collatz_t(y)
                    images.append(y)
                i = prefix_affine(columns[v, start], shift)[1]
                step = 3 ** (i + j) * (stride >> shift)
                if images != list(range(images[0], images[-1] + 1, step)):
                    raise ArithmeticError((q, v, stride, start))
    checker.check(f'fixed prefix on columns {label}', len(columns) == size * scale // 8)

    # A prime exponent can have a composite Mersenne number.
    p = q.bit_length()
    if q == 2**p - 1:
        factors = [a for a in range(2, isqrt(q) + 1) if q % a == 0]
        primes = {a for d in factors for a in (d, q // d)}
        checker.check(
            f'reduced Mersenne classes n={n} p={p}',
            gcd(q, 6) == 1
            and len(primes) == 2
            and all(len({pow(2, i, a) for i in range(p)}) == p for a in primes)
            and 0 < excluded <= sum(1 + (scale // 8 - 1) // a for a in primes),
        )


def check_margins(checker: Checker) -> None:
    """Use directed logarithm bounds and store long binary scales by exponent."""
    lo, hi = log2_enclosure(3, 64)
    gamma = 1 - hi / 2
    for constant in (2**27, 2**200):
        a = 16 * (constant + 1)
        for n in (32, 128):
            depth = 16 * n
            # Largest possible p with floor(p/A) = n. No primality needed.
            p = a * (n + 1) - 1
            checker.check(
                f'unconditional scales C=2^{constant.bit_length() - 1} n={n}',
                a * n - depth >= constant * depth
                and p + n + 1 <= 2 * (a + 1) * (n + 1)
                and 8 * hi * 24 * 12**6 < 7 * constant
                and gamma * (depth - 4 * n) > Fraction(5 * n, 4) + 3,
            )

    # Use the lower bound theta*j >= D-n-1 on the whole copied prefix.
    # log X <= D+log R+2. The tilt adds 16r dates after an early hit.
    for depth in (4096, 65536):
        for delta in (Fraction(1, 32), Fraction(1, 8), Fraction(3, 16)):
            n = int((gamma - delta) * depth)
            s = delta * depth / 2
            r = min(Fraction(n, 4), s / 4)
            bits = (n - 1).bit_length()
            length = depth + bits + n
            lower = 1 / (2 - lo / 2 - delta)
            upper = 1 / (1 + gamma - delta)
            checker.check(
                f'conditional slack and exponent D={depth} delta={delta}',
                n == int((1 - lo / 2 - delta) * depth)
                and gamma * (depth - 16 * r) > n + s + 3
                and Fraction(depth + bits + 1, length)
                <= lower + Fraction(bits + 2, depth)
                and Fraction(depth - 1, depth + n + 1) >= upper - Fraction(3, depth),
            )


def main() -> int:
    """Run all finite cases in both modes."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for base, size in ((3, 5), (5, 8), (9, 4)):
        check_lines(checker, base, size)
        check_energy(checker, base, size)
    for n, depth, b in ((4, 7, 16), (6, 20, 8), (4, 23, 1), (4, 64, 5), (5, 80, 7)):
        check_classes(checker, n, depth, b)
    check_margins(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
