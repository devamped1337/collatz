"""Check lag recovery and two-row arithmetic for L15375.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L15375_multiplicative_rank_at_every_lag/evidence/main.py

Allow a few seconds using integers, fractions, and tools. The full test
compares four-gap words, quick compares three. The asymptotic rank and
coset estimates are on paper. No extra positive integer cycle is tested.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import accumulate, combinations, pairwise, product
from math import gcd, prod

from tools import Checker, evidence_parser, syracuse, v2, v2_fraction, vp

Word = tuple[int, ...]


def coordinates(gaps: Word) -> tuple[list[int], list[Fraction], list[Fraction]]:
    """Return the gap sums, inverse slopes, and additive terms at each date."""
    times = list(accumulate(gaps, initial=0))
    a = [Fraction(2**t, 3**i) for i, t in enumerate(times)]
    u = list(accumulate((x / 3 for x in a[:-1]), initial=Fraction(0)))
    return times, a, u


def split(length: int) -> int:
    """Check valuation order above and below the diagonal in each shift class."""
    words = [coordinates(g) for g in product((1, 2, 3), repeat=length)]
    count = 0
    for (a, _, u), (b, slopes, v) in product(words, repeat=2):
        shifts = [x - y for x, y in zip(a, b)]
        values = [Fraction(2) ** d * v[i] - u[i] for i, d in enumerate(shifts)]
        for d in set(shifts):
            group = [i for i, s in enumerate(shifts) if s == d]
            if len(group) < 2:
                continue
            for i, j in combinations(group, 2):
                delta = values[j] - values[i]
                if delta:
                    count += 1
                    if not a[i] < v2_fraction(delta) < a[j]:
                        raise ArithmeticError('binary separation')
            anchors = {values[i] for i in group} | {
                Fraction(0),
                Fraction(-11, 6),
                Fraction(4, 9),
            }
            for anchor in anchors:
                last = {}
                for i in group:
                    diff = values[i] - anchor
                    if not diff:
                        continue
                    below = v2_fraction(diff) < a[i]
                    level = v2_fraction(slopes[i] * diff)
                    if below in last and last[below] >= level:
                        raise ArithmeticError('unordered valuation class')
                    last[below] = level
    return count


def expansion(
    xs: list[Fraction], ys: list[Fraction], left: Word, right: Word
) -> set[int]:
    """Expand signed products, dividing common factors before reduction."""
    _, a, u = coordinates(left)
    _, b, v = coordinates(right)
    x, y = xs[0].numerator, ys[0].numerator
    q = xs[0].denominator
    z = [t / s for s, t in zip(xs, ys)]
    w = []
    groups: dict[Fraction, list[int]] = {}
    for i, (g, h) in enumerate(zip(left, right)):
        ratio = z[i + 1] * Fraction(2) ** (h - g)
        if ratio == z[i] or (1 - ratio) / (3 * (ratio - z[i])) != xs[i]:
            raise ArithmeticError('adjacent recovery')
        value = (1 + 1 / (3 * xs[i])) / (1 + 1 / (3 * ys[i]))
        if value != z[i] / ratio or value <= 0:
            raise ArithmeticError('change of ratio')
        numerator = a[i] * y - b[i] * x + q * (a[i] * v[i] - b[i] * u[i])
        denominator = (x + q * u[i]) * (3 * (y + q * v[i]) + q * b[i])
        if (value - 1) * denominator != q * numerator:
            raise ArithmeticError('exact increment')
        w.append(value)
        groups.setdefault(a[i] / b[i], []).append(i)

    def compare(indices: list[int], factor: Fraction, terms: list[Fraction]) -> None:
        # Alternate signs to include products on both sides of the equality.
        delta = prod(w[i] for i in indices[::2]) - prod(w[i] for i in indices[1::2])
        linear = sum(terms[i] for i in indices[::2]) - sum(
            terms[i] for i in indices[1::2]
        )
        error = 3 * x * y * delta / (q * factor) - linear
        if gcd(error.denominator, q) != 1 or error.numerator % q:
            raise ArithmeticError('division before reduction')

    n = len(left)
    compare(list(range(n)), Fraction(1), [a[i] * y - b[i] * x for i in range(n)])
    divisors = set()
    for c, indices in groups.items():
        delta = c * y - x
        divisor = gcd(delta.numerator, q)
        divisors.add(divisor)
        e = [c * v[i] - u[i] for i in range(n)]
        compare(
            indices,
            Fraction(divisor),
            [b[i] * (delta + q * e[i]) / divisor for i in range(n)],
        )
        for anchor in {e[i] for i in indices}:
            compare([i for i in indices if e[i] == anchor], delta + q * anchor, b)
    return divisors


def ranks(sites: list[Fraction]) -> list[int]:
    """Compute the rational ranks by integer elimination on prime rows."""
    primes = set()
    for x in sites:
        m = abs(x.numerator)
        d = 2
        while m > 1:
            if m % d == 0:
                primes.add(d)
                m //= d ** vp(m, d)
            d += 1
    p = len(sites)
    values = [[vp(x.numerator, d) for x in sites] for d in sorted(primes)]
    out = []
    for lag in range(1, p):
        pivots = {}
        for row in values:
            diff = [row[(i + lag) % p] - row[i] for i in range(p)]
            for j, x in enumerate(diff):
                if x:
                    if j not in pivots:
                        pivots[j] = diff
                        break
                    v = pivots[j]
                    diff[:] = [a * v[j] - b * x for a, b in zip(diff, v)]
        out.append(len(pivots))
    return out


def lap(gaps: Word) -> tuple[int, set[int], list[int]]:
    """Check every nonzero lag and every four-edge block of one lap."""
    p = len(gaps)
    _, a, u = coordinates(gaps)
    x = u[-1] / (a[-1] - 1)
    q = x.denominator
    sites = [(x + v) / b for b, v in zip(a[:-1], u[:-1])]
    if len(set(sites)) != p or any(t.denominator != q for t in sites):
        raise ArithmeticError('lap labels')
    divisors = set()
    for i in range(p):
        for lag in range(1, p):
            j = (i + lag) % p
            g = (gaps * 2)[i : i + lag]
            correction, clock = 0, 0
            for cost in g:
                correction = 3 * correction + 2**clock
                clock += cost
            common = gcd(sites[i].numerator, sites[j].numerator)
            if correction % common or not 0 < correction <= 3**clock - 2**clock:
                raise ArithmeticError('witnessed correction')
            divisors.update(
                expansion(
                    (sites * 2)[i : i + 5],
                    (sites * 2)[j : j + 5],
                    (gaps * 2)[i : i + 4],
                    (gaps * 2)[j : j + 4],
                )
            )
    return q, divisors, ranks(sites)


def large_block(xs: list[Fraction], ys: list[Fraction]) -> bool:
    """Check the hypothesis and all subset products without logarithms."""
    products = {Fraction(1)}
    t = 1
    for row in (xs, ys):
        for x, y in pairwise(row):
            ratio = (3 * x + 1) / y
            g = v2_fraction(ratio)
            if ratio != 2**g or g < 1:
                return False
            t += g
    if max(xs[0].denominator, min(abs(xs[0]), abs(ys[0]))) <= 2 ** (100 * t):
        return False
    for x, y in zip(xs[:-1], ys[:-1]):
        w = (1 + 1 / (3 * x)) / (1 + 1 / (3 * y))
        products |= {z * w for z in products}
    return len(products) == 2 ** (len(xs) - 1)


def alternating(m: int) -> bool:
    """Follow the native paths and locate the singleton ratio."""
    x, y = 5 * (8 ** (m + 1) - 1), 7 * (8 ** (m + 1) - 1)
    rows = []
    for i in range(2 * m + 1):
        if x == y or (7 * x == 5 * y) != (i % 2 == 0):
            return False
        rows.append((x, y))
        if i < 2 * m:
            if (v2(3 * x + 1), v2(3 * y + 1)) != (1 + i % 2, 2 - i % 2):
                return False
            x, y = syracuse(x), syracuse(y)
    return all(len(set(row)) == len(rows) for row in zip(*rows))


def main() -> int:
    """Run the finite separation, recovery, and product tests."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    count = split(3 if args.quick else 4)
    checker.check(
        f'{count} unequal offsets and valuation splits',
        count == (294 if args.quick else 5508),
    )
    # The last list has repeated ratios at distance two.
    for gaps, q, g, expected in (
        ((1, 1, 2, 4), 175, 5, [3, 2, 3]),
        ((1, 1, 1, 1, 3), 115, 5, [4, 4, 4, 4]),
        ((1, 1, 1, 1, 4), 13, 13, [4, 4, 4, 4]),
        ((1, 1, 1, 1, 2, 2), 473, 11, [5, 4, 3, 4, 5]),
        ((1, 1, 2, 2, 1, 1, 3, 3), 11, 11, [6, 5, 6, 4, 6, 5, 6]),
    ):
        checker.check(
            f'all blocks and lag ranks of {gaps}',
            lap(gaps) == (q, {1, g}, expected),
        )
    p = 1200
    q = 2 ** (2 * p - 1) - 3**p
    positive = [1 + Fraction(3**i * 2 ** (2 * p - 1 - 2 * i), q) for i in range(7)]
    q = 3**p - 2 ** (p + 1)
    negative = [-1 - Fraction(3**i * 2 ** (p - i), q) for i in range(7)]
    checker.check(
        'positive denominator block', large_block(positive[:-1], positive[1:])
    )
    checker.check(
        'negative denominator block', large_block(negative[:-1], negative[1:])
    )
    large = [Fraction(2 ** (1200 - i) * 3**i - 1) for i in range(7)]
    checker.check('large real block', large_block(large[:-1], large[1:]))
    checker.check('alternating ratio', all(alternating(m) for m in range(1, 25)))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
