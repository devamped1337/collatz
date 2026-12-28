"""Test run endpoints, prefix valuations, group ranks and the search cutoff.

Run uv run --no-sync python wiki/theory/g1_tower/L15911_smooth_endpoints_at_fixed_lag/evidence/main.py
from the repository root. Allow ten seconds. Use --quick for fewer starts and lags.
All examples use exact arithmetic. The two imported theorems are not tested.
"""

from __future__ import annotations

from fractions import Fraction
from math import lcm, prod

from tools import Checker, evidence_parser


def valuation(x: Fraction, p: int) -> int:
    """Compute the signed order of a nonzero rational."""
    if not x:
        raise ValueError('Unexpected zero in a valuation')
    a, b = x.numerator, x.denominator
    order = 0
    while a % p == 0:
        a //= p
        order += 1
    while b % p == 0:
        b //= p
        order -= 1
    return order


def run(x: int) -> tuple[int, int, int]:
    """Count odd and even steps directly to the next odd-run start."""
    k = ell = 0
    while x % 2:
        x = (3 * x + 1) // 2
        k += 1
    while x % 2 == 0:
        x //= 2
        ell += 1
    return k, ell, x


def segment(start: int, h: int) -> bool:
    """Compare direct runs with (2), (3) and (5) for a fixed segment."""
    x = start
    k, ell, end = run(x)
    terms = [Fraction(3**k * ((x + 1) >> k)), Fraction(2**ell)]
    gaps = [ell]
    d = u = 0
    for j in range(1, h + 1):
        x = end
        k, ell, end = run(x)
        gaps.append(k)
        d += gaps[-2] + k
        if j < h:
            u += k
            terms.extend([Fraction(-(2**d), 3**u), Fraction(2 ** (d + ell), 3**u)])
            gaps.append(ell)
    t = (x + 1) >> k
    terms.append(Fraction(-(2**d) * t, 3**u))
    if sum(terms) != 1 or -terms[-1] / terms[-2] != x + 1:
        return False
    if h <= 3:
        totals = [Fraction(0)]
        for term in terms:
            totals += [value + term for value in totals]
        if totals.count(0) != 1:
            return False

    first = terms[0]
    prefix = Fraction(1)
    den = 1
    previous = 0
    for gap, term in zip(gaps, terms[1:], strict=True):
        height = max(abs(prefix * den), den)
        if valuation(prefix, 2) or height >= len(terms) * 6**previous:
            return False
        if 3**previous < den or (prefix * den).denominator != 1:
            return False
        v = valuation(term, 2)
        if v - previous != gap or valuation(first / prefix - 1, 2) != v:
            return False
        previous = v
        den = lcm(den, term.denominator)
        prefix -= term
    last = prefix + terms[-1]
    if last > -1 or first - last != Fraction(2**d * t, 3**u):
        return False
    if not start < first < 2**d * t:
        return False
    for p in (3, 5, 7, 11, 13):
        order = valuation(first / last - 1, p) + valuation(last, p)
        if order + (u if p == 3 else 0) != valuation(t, p):
            return False
    if start == 8153 and h == 2:
        return (x, t, last, u, valuation(first / last - 1, 3)) == (215, 27, -57, 2, 0)
    return True


def pivots(h: int, primes: tuple[int, ...], lap: bool) -> bool:
    """Recover the identity on the generators by successive valuations."""
    n = 2 * h + 1
    front = primes if lap else tuple(sorted(set(primes) | {3}))
    back = () if lap else primes
    rank = n - 1 + len(front) + len(back)
    generators = []
    for i in range(1, n):
        factor = Fraction(2, 3) if i % 2 == 0 and i < n - 1 else Fraction(2)
        row = [Fraction(1)] * i + [factor] * (n - i)
        if lap and i == n - 1:
            row[0] = Fraction(3)
        generators.append(row)
    for p in front:
        generators.append(
            [Fraction(p)] + [Fraction(1)] * (n - 2) + [Fraction(p if lap else 1)]
        )
    for p in back:
        generators.append([Fraction(1)] * (n - 1) + [Fraction(p)])
    if len(generators) != rank:
        return False
    for i, row in enumerate(generators):
        bits = [valuation(value, 2) for value in row]
        image = [b - a for a, b in zip(bits, bits[1:])]
        source = row[0] / 3 ** image[-1] if lap else row[0]
        # Undo the internal powers of three before reading the prime columns.
        terminal = row[-1] * 3 ** sum(image[1:-1:2])
        image.extend(valuation(source, p) for p in front)
        image.extend(valuation(terminal, p) for p in back)
        if image != [int(i == j) for j in range(rank)]:
            return False
    return True


def constants(primes: tuple[int, ...], n: int) -> tuple[int, int]:
    """Evaluate the integer majorants for a set already containing three."""
    m = len(primes) + 1
    y = 8 * m**4 * 48 ** (2 * m + 2) * max(primes) * prod(primes)
    c = (2 + 3 * sum(p.bit_length() for p in primes)) * (y * (n + 3)) ** (n - 1)
    return y, c


def main() -> int:
    """Check exact fixtures and run ranges."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    stop = 128 if args.quick else 1024
    depth = 3 if args.quick else 5
    for h in range(1, depth + 1):
        checker.check(
            f'odd starts below {stop} at lag {h}',
            all(segment(x, h) for x in range(1, stop, 2)),
        )
        for lap in (False, True):
            checker.check(
                f'valuation pivots at lag {h}, lap={lap}',
                all(pivots(h, primes, lap) for primes in [(), (3,), (5, 7), (3, 5, 7)]),
            )
    checker.check('unreduced exponent at three', segment(8153, 2))
    checker.check(
        'same first coordinate at different starts',
        run(5) == (1, 3, 1) and run(3) == (2, 3, 1),
    )
    units = []
    for a in range(1, 201):
        k, ell, x = run(2**a - 1)
        if (x + 1).bit_count() == 1:
            units.append((k, ell, x))
    checker.check(
        'unit endpoints through exponent 200', units == [(1, 1, 1), (2, 3, 1)]
    )
    y, c = constants((3,), 3)
    checker.check('Y and C', (y, c) == (14089640214528, 57173172875955252248331681792))
    checker.check('first successful cutoff', c * 111**2 < 2**110)
    checker.check(
        'all smaller eligible cutoffs fail',
        all(c * j**2 >= 2 ** (j - 1) for j in range(4, 111)),
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
