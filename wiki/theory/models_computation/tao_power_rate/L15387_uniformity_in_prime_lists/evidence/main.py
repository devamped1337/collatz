"""Check finite ingredients of L15387.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15387_uniformity_in_prime_lists/evidence/main.py
Both modes take a few seconds with integers, fractions, python-flint and
tools. They test moving lists, all three cutoffs, matching in two quotients,
the factorial bound, frequency products, retained bits and strict arrivals.
The asymptotic comparisons and the count of exceptional windows are outside
these checks.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction as F
from itertools import accumulate, combinations, product
from math import ceil, comb, factorial, gcd, isqrt, prod

from flint import fmpz_mat

from tools import Checker, collatz_t, evidence_parser, v2, vp


def outside(value: int, primes: tuple[int, ...]) -> int:
    """Remove all listed prime factors from a nonzero integer."""
    return abs(value) // prod(p ** vp(value, p) for p in primes)


def check_moving(checker: Checker) -> None:
    """Change the generator while keeping the same two-dimensional construction."""
    scales = [3]
    for _ in range(3):
        scales.append(4 * prod(scales) + 1)
    sparse = [(t, 2**t - 1) for t in scales]
    primes = []
    for t in range(3, 33):
        p = next(
            n
            for n in range(2**t - 1, 2, -2)
            if all(n % d for d in range(3, isqrt(n) + 1, 2))
        )
        primes.append((t, p))
    for name, family in (('sparse', sparse), ('prime', primes)):
        for scale, y in family:
            x = 2**scale
            for t, q in family:
                # At infinity use X and X-Y. At the finite places use X and Y.
                # The supported part of Y is all or nothing in either family.
                supported = gcd(q, y)
                value = F(x * (x - y), 2 ** v2(x) * supported)
                checker.check(
                    f'{name} generator at {t}, sample at {scale}',
                    gcd(q, 6) == 1
                    and v2(x) - v2(y) == scale
                    and supported == (y if t == scale else 1)
                    and (value**2 * x <= 1 if t == scale else value >= 1),
                )


def check_cutoff(checker: Checker) -> None:
    """Count the losses at eight places in one two-choice product model."""
    m = 64
    # For b=m^3 and order labels 0,1 with r=b, the masses are 1 and 1/2.
    # Place size n gives a squared loss threshold of 32 n ln 2.
    low = sum(F(1, j * 2**j) for j in range(1, 33))
    high = low + F(1, 2**32)
    losses = [0] * (m + 1)
    for n in (0, 8, 16, 24, 32, 40, 48, 64):
        bad = [0] * (m + 1)
        sign = -1 if n == m else 1
        for k in range(n + 1):
            deficit = sign * F(6 * k - 2 * n, 3)
            if deficit <= 0 or deficit**2 < 32 * n * low:
                continue
            if deficit**2 <= 32 * n * high:
                raise ArithmeticError('unresolved logarithmic comparison')
            for j in range(m - n + 1):
                bad[k + j] += comb(n, k) * comb(m - n, j)
        mass = sum(count * 2 ** (m - i) for i, count in enumerate(bad))
        checker.check(f'bad mass with {n} active blocks', 8192 * 8 * mass <= 3**m)
        losses = [a + b for a, b in zip(losses, bad, strict=True)]

    for j in range(1, m + 2):
        small = sum(comb(m, i) for i in range(j))
        large = small + comb(m, j)
        lost = sum(losses[: j + 1])
        if 64 * small > large + 640 * lost:
            break
    checker.check(
        'first common cutoff and total codimension loss',
        (j, small, large, lost) == (4, 43745, 679121, 2081)
        and 10 * lost < small
        and large <= 128 * ((small + 1) // 2),
    )


def check_association(checker: Checker) -> None:
    """Use the improved cutoff with two overlapping tests and four singletons."""
    m = 64
    t = F(1, 8)
    groups = ((0,), (1,), (2,), (3,), (4, 5), (5, 6))
    pi = t ** len(groups)
    # A bit is one with probability 1/3. Each incidence has weight 1/2.
    masses = [F(0)] * len(groups)
    passing = []
    for bits in product(range(2), repeat=7):
        mass = F(2 ** (7 - sum(bits)), 3**7)
        good = []
        for i, group in enumerate(groups):
            score = F(sum(bits[k] for k in group), 2)
            threshold = (F(1, 3) - t) * F(len(group), 2)
            good.append(score >= threshold)
            if good[-1]:
                masses[i] += mass
        if all(good):
            passing.append(tuple(i for i, bit in enumerate(bits) if bit))
    kept = sum(F(2 ** (7 - len(s)), 3**7) for s in passing)
    checker.check(
        'strict association on overlapping pairs',
        pi <= prod(masses) < kept == F(11, 2187) < F(1, 100),
    )

    # Subtract the constant part of each ordinary score before comparison.
    bad = [
        sum(q * k < q * F(m, 3) - t * m for q in (F(2, 5), F(39, 100), F(3, 8)))
        for k in range(m + 1)
    ]
    lost_mass = sum(comb(m, k) * n * 2 ** (m - k) for k, n in enumerate(bad))
    checker.check(
        'ordinary losses with equality retained',
        bad == [2, 1] + [0] * (m - 1) and F(lost_mass, 3**m) <= pi / 8192,
    )
    for j in range(1, m + 2):
        large = sum(comb(m, k) for k in range(j + 1))
        lost = sum(comb(m, k) * n for k, n in enumerate(bad[: j + 1]))
        small = sum(comb(m - 7, k) for s in passing for k in range(j - len(s)))
        if small > pi * large / 64 + 10 * lost:
            break
    checker.check(
        'first cutoff with a small fourth space',
        (j, large, small, lost) == (8, 5130659561, 1829, 66)
        and 64 * small < large
        and 4 * large <= 512 * ((small + 1) // 2) / pi,
    )

    # Model the two quotients by squarefree Taylor terms at the all-ones point.
    # The top term of each passing monomial survives already below degree j.
    supports = {
        s + extra
        for s in passing
        for k in range(j - len(s))
        for extra in combinations(range(7, m), k)
    }
    # The ordinary subspaces kill the constant and linear terms, the constant
    # alone, and nothing. Pack the 65 restrictions into one row per monomial.
    pivots = {}
    for support in supports:
        row = 2**m + sum(2**i for i in support)
        while row:
            pivot = row.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = row
                break
            row ^= pivots[pivot]
    # Rank modulo two is a lower bound over Q. Four linear columns repeat
    # the constant column, giving the matching upper bound.
    checker.check(
        'matching in the larger quotient retains independent smaller images',
        len(supports) == small
        and all(len(s) < j and s[:4] == (0, 1, 2, 3) for s in supports)
        and len(pivots) == m + 1 - 4
        and small - len(pivots) == 1768 >= small - lost > 9 * F(small, 10),
    )


def check_wide_gap(checker: Checker) -> None:
    """Count passing and total products across a rounded gap larger than one."""
    m, b = 8193, 512
    t, epsilon = F(1, 8), F(1, 2**19)
    gap = ceil(b * epsilon * m)
    discount = t / 2**gap
    # One extra test requires the first bit. At one ordinary place only
    # the all-zero word fails. The other two places have constant scores.
    slope = F(3, 8) + F(1, 8 * m)
    checker.check(
        'rounded gap and ordinary loss budget',
        gap == 9
        and 0 < slope * F(m, 3) - t * m < slope
        and F(2, 3) ** m <= discount / 8192,
    )
    # At j, add C(m,j) to J and C(m-1,j-gap-1) to K when j > gap.
    large = small = 0
    total = passing = 1
    for j in range(m + 1):
        large += total
        total = total * (m - j) // (j + 1)
        if j > gap:
            small += passing
            passing = passing * (m - j + gap) // (j - gap)
        if small > discount * large / 64 + 10:
            break
    checker.check(
        'first simultaneous cutoff above order one',
        j == 1870
        and 1 < F(j - gap, b) <= F(j, b) - epsilon * m
        and F(j, b) <= t * m
        and small <= t * large / 64 + 10
        and 4 * large <= 512 * ((small + 1) // 2) / discount,
    )


def check_local_length(checker: Checker) -> None:
    """Compute the graded quotient and both strict simplex counts in (10)."""
    # Scale the weights by eight. The equations are x-y^2, y^4-z^2,
    # z^3-w^3 and w^4. Rows are all monomial multiples at a given weight.
    equations = (
        ((1, 0, 0, 0), (0, 2, 0, 0)),
        ((0, 4, 0, 0), (0, 0, 2, 0)),
        ((0, 0, 3, 0), (0, 0, 0, 3)),
        ((0, 0, 0, 4),),
    )
    layers = []
    dimensions = []
    for degree in range(16):
        columns = {}
        for x, z, w in product(range(degree // 2 + 1), repeat=3):
            y = degree - 2 * (x + z + w)
            if y >= 0:
                columns[x, y, z, w] = len(columns)
        layers.append(columns)
        rows = []
        for k, equation in enumerate(equations, 1):
            if 2 * k > degree:
                break
            for shift in layers[degree - 2 * k]:
                row = [0] * len(columns)
                for sign, term in zip((1, -1), equation):
                    key = tuple(a + b for a, b in zip(shift, term, strict=True))
                    row[columns[key]] = sign
                rows.append(row)
        dimensions.append(len(columns) - (fmpz_mat(rows).rank() if rows else 0))
    # Two consecutive zero layers suffice since the variables have weights 1,2.
    length = sum(dimensions)
    checker.check(
        'factorial attained by the local length',
        dimensions == [1, 1, 3, 3, 5, 5, 6, 6, 5, 5, 3, 3, 1, 1, 0, 0]
        and length == F(1, 4) ** 4 * factorial(4) * prod((4, 8, 4, 4)),
    )

    counts = []
    for weights in ((2, 1, 2, 2), (2, 4, 6, 8)):
        exact = [1] + [0] * 1131
        for weight in weights:
            for i in range(weight, len(exact)):
                exact[i] += exact[i - weight]
        counts.append(list(accumulate(exact)))
    pairs = list(zip(*counts, strict=True))
    checker.check(
        'strict simplex counts first force the full length at 1132/8',
        all(a <= length * b for a, b in pairs)
        and all(a <= (length - 1) * b for a, b in pairs[:-1])
        and pairs[-1][0] > (length - 1) * pairs[-1][1],
    )


def check_frequencies(checker: Checker) -> None:
    """Evaluate the product before and after a sum replacement."""
    generators = (35, 55, 77)
    primes = (5, 7, 11)
    cases = set()
    for powers in (*product(range(2), repeat=3), (2, 3, 1)):
        common = prod(n**k for n, k in zip(generators, powers, strict=True))
        orders = [
            sum(k * vp(n, p) for n, k in zip(generators, powers, strict=True))
            for p in primes
        ]
        for tail in (1, 3, 5, 13, 65):
            q = 9 * common * tail
            for h in product((-4, -1, 0, 1, 4), repeat=3):
                terms = [(a, i) for i, a in enumerate(h, 1) if a]
                if not terms:
                    continue
                shift = 12 * terms[-1][1]
                coords = [a * q * 3**i * 2 ** (shift - 12 * i) for a, i in terms]
                nearest = (sum(coords) + 2 ** (shift - 1)) // 2**shift
                peak = max(abs(nearest) * 2**shift, *map(abs, coords))
                residual = abs(sum(coords) - nearest * 2**shift)
                row = coords + ([-nearest * 2**shift] if nearest else [])
                gap = min(
                    (abs(v2(a) - v2(b)) for a, b in combinations(row, 2)),
                    default=shift,
                )
                # Compare using the prime factorizations and the nominal weights.
                finite = prod(p ** vp(x, p) for x in row for p in (2, 3, *primes))
                actual = F(prod(map(abs, row)) * residual, peak * finite)
                nominal = F(prod(outside(x, (2, 3)) for x in row), common ** len(terms))
                bound = tail ** len(terms) * prod(abs(a) for a, _ in terms)
                bound *= max(1, abs(nearest))
                checker.check(
                    f'frequency product at {q}, {h}',
                    gap >= 10
                    and 0 < residual < 2 ** (shift - 1)
                    and prod(p**v for p, v in zip(primes, orders, strict=True))
                    == common
                    and all(
                        vp(x, p) >= order
                        for x in coords
                        for p, order in zip(primes, orders, strict=True)
                    )
                    and actual * peak <= residual * nominal <= residual * bound,
                )
                cases.add((nearest != 0, tail != 1, nominal == bound))
    checker.check('nearest integer and cofactor cases', len(cases) == 8)


def advance(x: int, steps: int) -> tuple[int, int]:
    """Return the odd count and endpoint at the given shortcut date."""
    count = 0
    for _ in range(steps):
        count += x % 2
        x = collatz_t(x)
    return count, x


def check_lifts(checker: Checker) -> None:
    """Compare joint starts on each binary fiber with the lifted classes."""
    forms = ((1, 0), (2, 3), (4, 5))
    for bits in range(6):
        step = 2**bits
        observations = {x: (x % step, advance(x, bits)[1]) for x in range(1, 258)}
        full = Counter(observations.values())
        for q in (1, 5, 15, 35):
            for a in range(q):
                sample = Counter(z for x, z in observations.items() if x % q == a)
                size = sum(sample.values())
                diff = sum(abs(size * n - 257 * sample[z]) for z, n in full.items())
                checker.check(
                    f'retained bits {bits}, class {a} mod {q}',
                    diff == 2 * size * (257 - size) and abs(q * size - 257) < q,
                )
        for x0 in range(1, step + 1):
            base = [advance(s * x0 + a, bits) for s, a in forms]
            u = min(j for j, _ in base)
            for x in range(x0, 258, step):
                z = 3**u * ((x - x0) // step)
                for (s, a), (j, y) in zip(forms, base, strict=True):
                    checker.check(
                        f'joint lift at {x} with {bits} bits and slope {s}',
                        advance(s * x + a, bits) == (j, y + s * 3 ** (j - u) * z),
                    )
                for q in (1, 5, 15, 35):
                    modulus = 3**u * q
                    checker.check(
                        f'class at {x} with {bits} bits and q={q}',
                        z % modulus == 3**u * ((x - x0) * pow(step, -1, q) % q)
                        and outside(modulus, (3, 5)) == outside(q, (3, 5)),
                    )


def check_arrivals(checker: Checker) -> None:
    """Reverse the strict guard and compare with the actual first visits."""
    for target in (1, 2, 5, 7, 11, 17, 25):
        forward = set()
        for x in range(32 * target + 1, 64 * target + 1):
            path = [x]
            while path[-1] != target and len(path) <= 24:
                path.append(collatz_t(path[-1]))
            if path[-1] != target:
                continue
            h = len(path) - 1
            if all(y**16 > target**16 * 2 ** (h - i) for i, y in enumerate(path[:-1])):
                forward.add((x, h))

        row = {target}
        reverse = set()
        for h in range(1, 25):
            parents = {2 * y for y in row}
            parents.update((2 * y - 1) // 3 for y in row if y % 3 == 2)
            row = {x for x in parents if x**16 > target**16 * 2**h}
            reverse.update((x, h) for x in row if 32 * target < x <= 64 * target)
        checker.check(
            f'strict first visits at {target}', bool(forward) and forward == reverse
        )


def main() -> int:
    """Run all finite cases in either mode."""
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    check_moving(checker)
    check_cutoff(checker)
    check_association(checker)
    check_wide_gap(checker)
    check_local_length(checker)
    check_frequencies(checker)
    check_lifts(checker)
    check_arrivals(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
