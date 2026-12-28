"""Check L15595 local losses and finite codes with integer and rational arithmetic.

Run uv run --no-sync python wiki/theory/g0_cycles/L15595_pointwise_mixing_of_parity_numerators/evidence/main.py
from the repository root. Both modes certify the entire two-zone
estimate in a few seconds using Python and tools. Quick mode samples
fewer small moduli for the code examples. The asymptotics need the proof.
"""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterator
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, pairwise, product
from math import comb, factorial, lcm, prod

from tools import Checker, evidence_parser

SCALE = 10**7
PI_LO = Q(314159, 100000)
LOG_HI = Q(693148, 10**6)


def bounds(checker: Checker) -> None:
    """Check strict rational enclosures for the trigonometric estimates."""

    def series(t: int, n: int) -> Q:
        return sum(Q((-1) ** j, (2 * j + 1) * t ** (2 * j + 1)) for j in range(n))

    checker.check('Machin lower', 16 * series(5, 6) - 4 * series(239, 1) > PI_LO)
    checker.check('Machin upper', 16 * series(5, 7) - 4 * series(239, 2) < Q(22, 7))
    lower = 2 * sum(Q(1, (2 * j + 1) * 3 ** (2 * j + 1)) for j in range(8))
    checker.check(
        'logarithm', Q(69, 100) < lower < lower + Q(9, 4 * 17 * 3**17) < LOG_HI
    )


def numerator(bits: tuple[int, ...]) -> int:
    """The input runs from right to left."""
    total = 0
    for j, bit in enumerate(reversed(bits)):
        if bit:
            total = 3 * total + 2**j
    return total


def classes(size: int, left: int) -> Iterator[tuple]:
    """Record the probability exponents and the offset differences."""
    groups = defaultdict(list)
    for bits in product(range(2), repeat=size):
        if size == 4:
            groups[sum(bits), None, ((sum(bits), bits.count(0)),)].append(
                numerator(bits)
            )
            continue
        for right in range(2):
            path = (left, *bits, right)
            edges = list(pairwise(path))
            powers = (
                (edges.count((0, 1)), edges.count((0, 0))),
                (edges.count((1, 0)), edges.count((1, 1))),
            )
            groups[sum(bits), right, powers].append(numerator(bits))
    for (_, _, powers), values in groups.items():
        if len(values) > 1:
            yield powers, len(values), [abs(x - y) for x, y in combinations(values, 2)]


@cache
def bernstein(a: int, b: int, degree: int, start: int, index: int) -> Q:
    """Coefficient for t^a (1-t)^b on [start/8,(start+1)/8]."""
    factors = [(start, start + 1)] * a + [(8 - start, 7 - start)] * b
    factors += [(8, 8)] * (degree - a - b)
    if len(factors) != degree:
        raise ValueError('uncertified degree')
    poly = [1]
    for x, y in factors:
        poly = [x * u + y * v for u, v in zip([*poly, 0], [0, *poly])]
    return Q(poly[index], comb(degree, index) * 8**degree)


def tables(size: int, groups: list) -> tuple[int, list[list[int]]]:
    """Clear common denominators of all coefficient rows."""
    axes = list(product(range(2, 6), range(size + 1)))
    matrix = []
    for point in product(axes, repeat=1 if size == 4 else 2):
        row = []
        for powers, count, _ in groups:
            row.append(
                count
                * prod(
                    bernstein(*pair, size, *coord) for pair, coord in zip(powers, point)
                )
            )
        matrix.append(row)
    den = lcm(*(x.denominator for row in matrix for x in row))
    return den, [[int(den * x) for x in row] for row in matrix]


@cache
def sine_bound(t: Q) -> int:
    """Lower bound on SCALE sin²(pi t) for 0 <= t <= 1/2."""
    a = int(2 * PI_LO * t * SCALE)
    s = sum(
        (-1) ** j
        * a ** (2 * j)
        * SCALE ** (20 - 2 * j)
        * (factorial(20) // factorial(2 * j))
        for j in range(11)
    )
    unit = factorial(20) * SCALE**20
    return max(0, SCALE * (unit - s) // (2 * unit))


def loss_vector(left: Q, right: Q, r: Q, groups: list) -> list[int]:
    """Enclose the reduction of each class multiplier from below."""

    @cache
    def sine(m: int) -> int:
        a, b = m * left, m * right
        if int(a) != int(b):
            return 0
        return sine_bound(min(a - int(a), int(a) + 1 - b))

    losses = []
    for _, count, diffs in groups:
        x = Q(4 * sum(map(sine, diffs)), count**2 * SCALE)
        if not 0 <= x <= 1:
            raise ValueError('loss range')
        term = r * x
        total = term
        for j in range(1, 6):
            term *= x * (j - r) / (j + 1)
            total += term
        losses.append(int(SCALE * total))
    return losses


def certify(size: int, p: Q, mu: Q, lo: Q, hi: Q, charge: int) -> int:
    """Cover every branch in a zone, bisecting only if needed."""
    data = []
    for bit in range(1 if size == 4 else 2):
        groups = list(classes(size, bit))
        if len(groups) != (3 if size == 4 else 19):
            raise ValueError('class count')
        data.append((groups, *tables(size, groups)))

    def visit(a: Q, b: Q, depth: int) -> int:
        for groups, den, matrix in data:
            losses = loss_vector(a, b, p / 2, groups)
            lower = Q(
                min(sum(u * v for u, v in zip(row, losses)) for row in matrix),
                SCALE * den,
            )
            if sum(lower**i / i for i in range(1, 6)) <= charge * p * mu * LOG_HI:
                if not depth:
                    raise ValueError((size, a, b, lower))
                mid = (a + b) / 2
                return visit(a, mid, depth - 1) + visit(mid, b, depth - 1)
        return 1

    branches = 2 ** (size - 2)
    parts = 64 if size == 4 else 8
    step = (hi - lo) / (parts * branches)
    return sum(
        visit((lo + j) / branches + i * step, (lo + j) / branches + (i + 1) * step, 5)
        for j in range(branches)
        for i in range(parts)
    )


def check_code(bits: tuple[int, ...], d: int) -> int:
    """Test the implicit terminal rule and the telescoping relation."""
    b = (d - 1).bit_length()
    cap = b + b // (b - 1).bit_length()
    length = cap + ((b - 1).bit_length() + 1) // 2 + 4
    codes = set()
    stops = 0
    for start in range(-(d // 2), d // 2 + 1):
        if start == 0:
            continue
        y = [start]
        for bit in bits[:length]:
            y.append((y[-1] * 3**bit * ((d + 1) // 2) + d // 2) % d - d // 2)
        code = []
        h = 0
        while h < b:
            t = min(cap, h + (y[h] & -y[h]).bit_length() - 1)
            j = max(
                i
                for i in range(h, t + 1)
                if y[i] * 2 ** (i - h) == y[h] * 3 ** sum(bits[h:i])
            )
            if j == cap:
                if h < cap - b + 2:
                    raise ValueError('short stop')
                stops += 1
                break
            k, rem = divmod(2 * y[j + 1] - 3 ** bits[j] * y[j], d)
            if rem or abs(k) != (1 if j == t else 2):
                raise ValueError('correction')
            if (
                2 ** (j - h + 1) * y[j + 1] - 3 ** sum(bits[h : j + 1]) * y[h]
                != 2 ** (j - h) * k * d
            ):
                raise ValueError('endpoint')
            code.append((j + 1 - h, k))
            h = j + 1
        codes.add(tuple(code))
    if len(codes) != d - 1:
        raise ValueError('collision')
    return stops


def main() -> int:
    """Run the two local certificates and short code tests."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    bounds(checker)
    for size, p, mu, tau, charge in [
        (4, Q(7, 6), Q(33, 500), Q(127, 1000), 4),
        (6, Q(11, 10), Q(7, 250), Q(27, 250), 7),
    ]:
        mid = (1 - 3 * tau) / 2
        for i, (a, b) in enumerate(((tau, mid), (mid, Q(1, 2)))):
            leaves = certify(size, p, mu, a, b, charge + i)
            checker.check(
                f'{size} sites zone {i + 1}, {leaves} intervals',
                leaves == {4: [256, 256], 6: [145, 129]}[size][i],
            )
    moduli = [31, 127] if args.quick else [13, 31, 35, 65, 127, 257, 509, 511]
    words = [bits * 8 for bits in product(range(2), repeat=3)]
    stops = sum(check_code(bits, d) for bits in words for d in moduli)
    checker.check(f'{len(moduli)} moduli, {stops} implicit stops', stops > 0)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
