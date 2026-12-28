"""Check ranks and divisors of localized cycle sums in L15391.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L15391_cycle_denominators_from_short_sums/evidence/main.py

Allow a few seconds for Python integers, fractions, and the shared tools.
The small lap enumeration ends at length six, five in quick mode.
Both modes include repeated and primitive examples of intermediate rank.
The checks establish no asymptotic estimates.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import accumulate, combinations, pairwise
from math import gcd, lcm, prod
from typing import NamedTuple

from tools import Checker, evidence_parser

Poly = list[Fraction]
Matrix = list[list[int]]


def divide(a: Poly, b: Poly) -> tuple[Poly, Poly]:
    """Divide in ascending powers, using an empty list for zero."""
    rem = a.copy()
    quot = [Fraction()] * (len(a) - len(b) + 1)
    while rem and not rem[-1]:
        rem.pop()
    while len(rem) >= len(b):
        j = len(rem) - len(b)
        quot[j] = rem[-1] / b[-1]
        for i, coefficient in enumerate(b):
            rem[i + j] -= quot[j] * coefficient
        while rem and not rem[-1]:
            rem.pop()
    return quot, rem


def factors(f: Poly, z: Poly) -> tuple[list[int], list[int]]:
    """Recover the killed factor by polynomial gcd, then divide it out."""
    a, b = f, z.copy()
    while b and not b[-1]:
        b.pop()
    while b:
        a, b = b, divide(a, b)[1]
    scale = lcm(*(c.denominator for c in a))
    integers = [int(c * scale) for c in a]
    content = gcd(*integers) * (1 if a[-1] > 0 else -1)
    killed = [c // content for c in integers]
    divisor = list(map(Fraction, killed))
    active, rem = divide(f, divisor)
    if rem or any(c.denominator != 1 for c in active) or divide(z, divisor)[1]:
        raise ArithmeticError('polynomial factorization')
    return killed, list(map(int, active))


def multiplication(f: Poly, z: Poly, p: int, total: int) -> Matrix:
    """Reduce ordinary monomials first, then change basis."""
    n = len(f) - 1
    scales = [Fraction(3 ** (j * p // n), 2 ** (j * total // n)) for j in range(n)]
    matrix = [[0] * n for _ in range(n)]
    for col, scale in enumerate(scales):
        _, residue = divide([Fraction()] * col + z, f)
        for row, c in enumerate(residue):
            entry = c * scale / scales[row]
            if entry.denominator != 1:
                raise ArithmeticError('nonintegral matrix entry')
            matrix[row][col] = entry.numerator
    return matrix


def rank(matrix: Matrix) -> int:
    """Reduce the rows with integer cross products."""
    rows = [row.copy() for row in matrix]
    t = 0
    for j in range(len(rows)):
        i = next((i for i in range(t, len(rows)) if rows[i][j]), None)
        if i is None:
            continue
        rows[t], rows[i] = rows[i], rows[t]
        pivot = rows[t]
        for i in range(t + 1, len(rows)):
            row = rows[i]
            rows[i] = [pivot[j] * a - row[j] * b for a, b in zip(row, pivot)]
        t += 1
    return t


def determinant(matrix: Matrix) -> int:
    """Expand along the first row of a small principal minor."""
    if not matrix:
        return 1
    return sum(
        (-1) ** j * entry * determinant([r[:j] + r[j + 1 :] for r in matrix[1:]])
        for j, entry in enumerate(matrix[0])
        if entry
    )


class Result(NamedTuple):
    """Rank, denominator, factor values, additive order, and norm gcd."""

    rank: int
    q: int
    killed: int
    active: int
    reduced: int
    norm_gcd: int


def check_sum(
    positions: list[int],
    step: int,
    pieces: list[tuple[int, int]],
    n: int,
    sigma: int = 0,
) -> Result:
    """Compare the polynomial and matrix representations of a localized sum."""
    p = len(positions) - 1
    total = positions[-1]
    g = gcd(p, total)
    base = p // g
    delta = abs(2**total - 3**p)
    if gcd(step, p) != 1 or (g * step - total) % p:
        raise ArithmeticError('inadmissible lift')
    shift = (g * step - total) // p
    if min(p * x - i * total for i, x in enumerate(positions)) != 0 or any(
        y <= x for x, y in pairwise(positions)
    ):
        raise ArithmeticError('invalid lap')
    source = sum(3 ** (p - 1 - i) << x for i, x in enumerate(positions[:-1]))
    q = delta // gcd(source, delta)
    depth = [0] * p
    for i, x in enumerate(positions[:-1]):
        depth[-i * step % p] = (p * x - i * total) // p
    periods = [qj for _, qj in pieces]
    cuts = [0] + [end for end, _ in pieces]
    if cuts[-1] != p or not set(range(0, p, base)).issubset(cuts):
        raise ArithmeticError('missing cut')
    for left, (right, period) in zip(cuts, pieces):
        if left >= right or any(
            depth[j] != depth[j - period] for j in range(left + period, right)
        ):
            raise ArithmeticError('invalid piece')
    distinct = sorted(set(periods))
    width = sum(distinct)
    if width >= p:
        raise ArithmeticError('stencil too long')
    row = [
        Fraction(2) ** (depth[u % p] - u // base)
        for u in range(-sigma, p + width - sigma)
    ]
    for period in distinct:
        row = [b - a for a, b in zip(row, row[period:])]

    possible = {(cut + sigma - j) % p for cut in cuts for j in range(1, width + 1)}
    support = {u for u, c in enumerate(row) if c}
    if not support <= possible:
        raise ArithmeticError('coefficient away from the cuts')
    bound = 2 ** (max(depth) + len(distinct) + 1)
    if any((c * 2 ** (2 * g)).denominator != 1 or abs(c) > bound for c in row):
        raise ArithmeticError('coefficient size or denominator')
    # Check the signed lift directly modulo the whole difference.
    inv = pow(step, -1, p)
    tau = (
        pow(3, inv, delta) * pow(2, shift * inv - g * (inv * step // p), delta) % delta
    )
    if (pow(tau, p, delta) - 2**g) % delta or (
        pow(tau, step, delta) - 3 * pow(2, shift, delta)
    ) % delta:
        raise ArithmeticError('lift congruences')
    loss = prod(pow(tau, -d, delta) - 1 for d in distinct)
    # A = 4 gives L = p/(2N). Use nearest integers, rounding ties up.
    power = (p + n - 1) // n + 3 * g + 4
    z = [Fraction()] * (n + 1)
    for u, c in enumerate(row):
        if c:
            j = inv * u % p
            nu = (j * total - g * u) // p
            r = (2 * n * j + p) // (2 * p)
            z[r] += c * 6**power * 3**j * Fraction(2) ** (-nu)
    value = sum(z, Fraction())
    if gcd(value.denominator, 6 ** (total + power)) != value.denominator:
        raise ArithmeticError('unexpected denominator')
    observed = value.numerator * pow(value.denominator, -1, delta) % delta
    predicted = pow(6, power, delta) * tau**sigma * loss * pow(3, 1 - p, delta) * source
    reduced = delta // gcd(delta, observed)
    if (
        (observed - predicted) % delta
        or reduced * gcd(q, loss) != q
        or q > reduced << (g * width)
    ):
        raise ArithmeticError('localized value or loss')

    f = [Fraction(-(2**total)), *([Fraction()] * (n - 1)), Fraction(3**p)]
    killed, active = factors(f, z)
    matrix = multiplication(f, z, p, total)
    t = rank(matrix)
    if len(active) - 1 != t or g * t % n or (q > 2 ** (g * width) and not t):
        raise ArithmeticError('rank quantization')
    for factor in (killed, active):
        j = len(factor) - 1
        if factor[-1] ** n != 3 ** (p * j) or abs(factor[0]) ** n != 2 ** (total * j):
            raise ArithmeticError('outer coefficients')

    # The coefficient of degree N-t, up to sign, sums the principal t-minors.
    product = sum(
        determinant([[matrix[i][j] for j in ids] for i in ids])
        for ids in combinations(range(n), t)
    )
    v0, v1 = abs(sum(killed)), abs(sum(active))
    norm = max(sum(map(abs, r)) for r in matrix)
    m = len(pieces)
    # Raise the bound 2^B_* to N to avoid logarithms and fractional exponents.
    cost = min(p, m * width) ** n << (5 * p + n * (12 * sum(periods) + 19))
    common = gcd(v1, observed)
    if (
        not product
        or abs(product) > norm**t
        or norm**n > cost
        or v0 * v1 != delta
        or value.numerator % v0
        or v1 % reduced
        or product % gcd(v1, delta // q)
        or product % common
        or reduced % (v1 // common)
    ):
        raise ArithmeticError('norm or factor divisibility')
    u_max = max(2**total, 3**p)
    if (
        v0**n > u_max ** (n - t) << (n * (n - t))
        or v1**n > u_max**t << (n * t)
        or q**n > u_max**t << (n * (t + g * width))
        or q**n * cost**t * u_max ** (n - t) << (n * (n - t)) < delta**n
    ):
        raise ArithmeticError('factor and denominator bounds')
    if g == sigma == width == 1:
        changes = {0} | {i for i in range(1, p) if depth[i] != depth[i - 1]}
        if support != changes or reduced != q or (q > 1 and t != n):
            raise ArithmeticError('shifted constant pieces')
        if m == 1 and (row[0] != -1 or q != delta):
            raise ArithmeticError('single constant piece')
        if m >= 2 and q > 1 and n <= 4 ** (m - 1) and delta > q * cost:
            raise ArithmeticError('constant-piece denominator bound')
    return Result(t, q, v0, v1, reduced, gcd(product, delta))


def small(limit: int) -> tuple[int, int, int, int]:
    """Take all positive compositions based at a minimum and one lift per class."""
    cases = repeated = intermediate = shifted = 0
    for p in range(2, limit + 1):
        for total in range(p + 1, 2 * p):
            g = gcd(p, total)
            for internal in combinations(range(1, total), p - 1):
                if any(p * x < i * total for i, x in enumerate(internal, 1)):
                    continue
                pos = [0, *internal, total]
                gaps = [y - x for x, y in pairwise(pos)]
                repeat = any(gaps == gaps[i:] + gaps[:i] for i in range(1, p))
                for step in range(1, p):
                    if gcd(p, step) != 1 or (step * g - total) % p:
                        continue
                    for n in (2, 3, 4):
                        result = check_sum(pos, step, [(i + 1, 1) for i in range(p)], n)
                        cases += 1
                        repeated += repeat
                        intermediate += 0 < result.rank < n
                    if g == 1:
                        # Read the depths in phase order, cutting exactly where they change.
                        phases = sorted(
                            (-step * i % p, x - (total * i + p - 1) // p)
                            for i, x in enumerate(pos[:-1])
                        )
                        pieces = [
                            (j, 1) for (_, a), (j, b) in pairwise(phases) if a != b
                        ]
                        pieces.append((p, 1))
                        check_sum(
                            pos, step, pieces, 4 if len(pieces) > 1 else 1, sigma=1
                        )
                        shifted += 1
    return cases, repeated, intermediate, shifted


def four_layers(prime: int) -> bool:
    """Use the nearest odd lift and test the primitive four-layer example."""
    a = next(j for j in range(1, prime, 2) if 2 ** (prime + j + 1) > 3**prime)
    p = 4 * prime
    total = 4 * (prime + a)
    pos = [
        (i * total + p - 1) // p + int(-i * a % p >= 2 * prime) for i in range(p + 1)
    ]
    gaps = [y - x for x, y in pairwise(pos)]
    if any(gaps == gaps[j:] + gaps[:j] for j in range(1, p)):
        return False
    pieces = [(j * prime, 1) for j in range(1, 5)]
    for sigma in (0, 1):
        result = check_sum(pos, a, pieces, 4, sigma)
        if (
            result.rank != 3
            or result.killed != 2 ** (prime + a) + 3**prime
            or result.active != result.q
            or result.reduced != result.q
        ):
            return False
    return True


def near_critical(r: int, ell: int) -> bool:
    """Build a primitive double lap from two types of gap words."""
    half = 3 * r + 4 * ell
    total = 4 * r + 7 * ell
    p = 2 * half
    gaps = []
    state = 0
    for j in range(2 * (r + ell)):
        switch = j * ell % (r + ell) >= r
        token = ('1114', '3112') if switch else ('121', '211')
        gaps.extend(map(int, token[state]))
        state ^= switch
    if len(gaps) != p or any(gaps == gaps[j:] + gaps[:j] for j in range(1, p)):
        return False
    pos = list(accumulate(gaps, initial=0))
    # Compare the entrances before rotating to a minimum.
    numerators = [0]
    for x in pos[:-1]:
        numerators.append(3 * numerators[-1] + 2**x)
    initial = Fraction(numerators[p], 2 ** pos[p] - 3**p)
    middle = (3**half * initial + numerators[half]) / 2 ** pos[half]
    if initial - middle != Fraction(6, 11):
        return False
    origin = min(range(p), key=lambda i: half * pos[i] - total * i)
    pos = list(accumulate(gaps[origin:] + gaps[:origin], initial=0))

    d = abs(2**total - 3**half)
    for step, period, limit in ((total, 5, 14), (total + half, 10, 28)):
        # Within each mandatory layer take the longest available periodic piece.
        depth = [0] * p
        for i, x in enumerate(pos[:-1]):
            depth[-step * i % p] = x - (total * i + half - 1) // half
        pieces = []
        start = 0
        for i in range(1, p):
            if i == half or (i >= start + period and depth[i] != depth[i - period]):
                pieces.append((i, period))
                start = i
        pieces.append((p, period))
        result = check_sum(pos, step, pieces, 4)
        if (
            len(pieces) > limit
            or result.rank != 2
            or result.q != 11 * d
            or result.reduced != d
            or result.active != d
        ):
            return False
    return True


def main() -> int:
    """Check every small example and the specified longer families."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    cases, repeated, intermediate, shifted = small(5 if args.quick else 6)
    checker.check(
        f'{cases} small matrices including {repeated} repetitions and {intermediate} intermediate ranks',
        (cases, repeated, intermediate)
        == ((123, 6, 4) if args.quick else (405, 21, 12)),
    )
    checker.check(
        f'{shifted} coprime laps with shifted differences on maximal constant pieces',
        shifted == (35 if args.quick else 78),
    )
    # The primitive factors share a prime when evaluated at one.
    for p, total, n, step, expected in (
        (25, 35, 5, 2, 115),
        (35, 45, 5, 9, 1675),
        (35, 65, 5, 13, 6005),
        (56, 91, 7, 5, 1631),
        (121, 198, 11, 7, 84997),
    ):
        pos = [(i * total + p - 1) // p for i in range(p + 1)]
        result = check_sum(pos, step, [(j * p // n, 1) for j in range(1, n + 1)], n)
        checker.check(
            f'{n} copies with totals {p}, {total}',
            result.rank == 1
            and result.q == result.active == expected
            and gcd(result.killed, result.active) == n
            and result.norm_gcd % n == 0,
        )
    pos = [0, 2, 4, 5, 7, 8, 10, 12, 13, 15, 16, 17]
    checker.check(
        'shared prime at full rank',
        check_sum(pos, 17, [(i, 1) for i in range(1, 12)], 5)
        == Result(5, 485, 1, 46075, 485, 475),
    )
    pos = [(i * 9 + 6) // 7 for i in range(8)]
    result = check_sum(pos, 9, [(7, 4)], 3)
    checker.check(
        'one factor of five lost by the stencil',
        result.q == 1675 and result.reduced == 335,
    )
    primes = (5, 13) if args.quick else (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
    checker.check(
        f'rank three on {len(primes)} primitive four-layer laps',
        all(map(four_layers, primes)),
    )
    checker.check(
        'rank two and exact loss of eleven on two near-critical primitive laps',
        near_critical(20, 23) and near_critical(22, 25),
    )
    depth = [0, 1] * 2 + [0, 1, 1] * 2 + [0] * 7
    pos = [(27 * i + 16) // 17 + depth[-27 * i % 17] for i in range(18)]
    checker.check(
        'negative lift and periods two, three, one',
        all(
            check_sum(pos, -7, [(4, 2), (10, 3), (17, 1)], n)[:4]
            == (n, 1015513, 1, 5077565)
            for n in (1, 3, 5)
        ),
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
