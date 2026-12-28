"""Check the trace test, coefficient isolation and square control of L15583.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L15583_ranks_of_ratios_and_peak_sites/evidence/main.py

Allow a few seconds for either mode, using Python integers and tools.
Quick mode uses shorter laps and fewer exponent lists. The general
rank estimates are on paper. No extra positive integer cycle is tested.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import accumulate, combinations, product
from math import comb, factorial, gcd, isqrt, prod

from tools import Checker, evidence_parser, v2


def factors(x: int) -> dict[int, int]:
    """Factor a small positive integer."""
    powers = {}
    p = 2
    while p * p <= x:
        while x % p == 0:
            powers[p] = powers.get(p, 0) + 1
            x //= p
        p += 1
    if x > 1:
        powers[x] = 1
    return powers


def rank(rows: list[list[int]]) -> int:
    """Eliminate one pivot at a time over the rationals."""
    pivots: dict[int, list[int]] = {}
    for row in rows:
        for j in range(len(row)):
            if not row[j]:
                continue
            if j not in pivots:
                pivots[j] = row
                break
            other = pivots[j]
            row = [other[j] * a - row[j] * b for a, b in zip(row, other, strict=True)]
    return len(pivots)


def trace(ratios: list[Fraction]) -> bool:
    """Exponentiate the trace inequality, taking the true largest row norm."""
    coords = [(factors(r.numerator), factors(r.denominator)) for r in ratios]
    primes = sorted({p for pair in coords for part in pair for p in part})
    rows = [[a.get(p, 0) - b.get(p, 0) for p in primes] for a, b in coords]
    bound = max(r.numerator * r.denominator for r in ratios)
    mass = prod(p ** max(abs(row[j]) for row in rows) for j, p in enumerate(primes))
    return mass <= bound ** rank(rows)


def laps(limit: int) -> tuple[int, int, int]:
    """Recover signed sites by pairs of lag ratios on primitive laps."""
    pos = neg = tests = 0
    for p in range(2, limit + 1):
        for gaps in product((1, 2, 3), repeat=p):
            if sum(gaps) > 2 * p or any(
                gaps[i:] + gaps[:i] <= gaps for i in range(1, p)
            ):
                continue
            scale, offset = 1, 0
            for gap in gaps:
                offset = 3 * offset + scale
                scale <<= gap
            start = Fraction(offset, scale - 3**p)
            pos += int(start > 0)
            neg += int(start < 0)
            sites = [start]
            for gap in gaps:
                y = (3 * sites[-1] + 1) / (1 << gap)
                if y.denominator != start.denominator or y.numerator % 2 == 0:
                    raise ArithmeticError(f'gap failure at {gaps}')
                sites.append(y)
            if sites.pop() != start or len(set(sites)) != p:
                raise ArithmeticError(f'closure failure at {gaps}')
            for lag in range(1, p):
                ratios = [x / sites[(i + lag) % p] for i, x in enumerate(sites)]
                for i, x in enumerate(sites):
                    r = ratios[i]
                    w = ratios[(i + 1) % p] * Fraction(
                        1 << gaps[i], 1 << gaps[(i + lag) % p]
                    )
                    if r == w or r * (1 - w) / (3 * (w - r)) != x:
                        raise ArithmeticError(f'recovery at {gaps}, lag {lag}')
                if not trace(ratios):
                    raise ArithmeticError(f'trace at {gaps}, lag {lag}')
                tests += 1
    return pos, neg, tests


def square() -> int:
    """Force a private prime of valuation one at each later site."""
    root, modulus = 11, 1 << 13
    witnesses = (
        (13, 2),
        (11, 3),
        (7, 1),
        (31, 11),
        (23, 7),
        (29, 14),
        (17, 8),
        (19, 6),
    )
    for p, r in witnesses:
        root += modulus * ((r - root) * pow(modulus, -1, p * p) % (p * p))
        modulus *= p * p
    root += ((1 << 4096) - root + modulus - 1) // modulus * modulus
    sites = [root**2]
    for gap in (2, 1, 2, 1, 1, 2, 1, 1):
        y = 3 * sites[-1] + 1
        if v2(y) != gap:
            raise ArithmeticError('square path')
        sites.append(y >> gap)
    for j, (p, _) in enumerate(witnesses, 1):
        if (
            factors(p) != {p: 1}
            or sites[j] % (p * p) == 0
            or [i for i, x in enumerate(sites) if x % p == 0] != [j]
        ):
            raise ArithmeticError(f'missing independent coordinate at {j}')
    return sites[0]


def nodes(start: int, q: int) -> list[int]:
    """Reconstruct the signed shifts from eight actual odd returns."""
    xs, gaps = [start], []
    for _ in range(8):
        y = 3 * xs[-1] + q
        gaps.append(v2(abs(y)))
        xs.append(y >> gaps[-1])
    peak = abs(xs[-1])
    h = peak.bit_length() - 1
    b = list(accumulate(reversed(gaps), initial=0))
    if peak != max(map(abs, xs)) or isqrt(h // 128) != 8 or q > 256 or b[-1] > 16:
        raise ArithmeticError('peak hypothesis')
    offsets = [0]
    sign = 1 if start > 0 else -1
    for j, x in enumerate(reversed(xs)):
        if gcd(x, q) != 1 or sign * x <= 0:
            raise ArithmeticError('signed site')
        if j:
            offsets.append(offsets[-1] + ((sign * q * 3 ** (j - 1)) << (b[-1] - b[j])))
            if v2(abs(offsets[j])) != b[-1] - b[j] or abs(offsets[j]) >= 1 << 40:
                raise ArithmeticError('offset size or valuation')
        if (peak << b[-1]) - offsets[j] != (3**j * abs(x)) << (b[-1] - b[j]):
            raise ArithmeticError('affine identity')
    return offsets


def degree(ell: int, last: int, m: int, n: int) -> int:
    """Find the first minimum in the odd characteristic calculation."""
    if ell == 2:
        return m + 1
    scores = [0]
    for h in range(1, 4 * n + 1):
        scores.append(scores[-1] + v2(abs(last - (h - 1) * ell)) - v2(h) - 1)
    return scores.index(min(scores))


def isolate(u: list[int], ell: int, exponents: tuple[int, ...]) -> bool:
    """Compute ell^h h! times each coefficient by binomial convolution."""
    n = len(u) - 1
    m, rem = divmod(sum(exponents), ell)
    support = [(x, e) for x, e in zip(u, exponents, strict=True) if x and e]
    t = degree(ell, support[-1][1], m, n)
    if rem or not 1 <= m < t <= 4 * n:
        return False
    coeff = [1] + [0] * t
    for x, e in support:
        term = [1]
        for i in range(t):
            term.append(-term[-1] * x * (e - i * ell))
        coeff = [
            sum(comb(h, i) * term[i] * coeff[h - i] for i in range(h + 1))
            for h in range(t + 1)
        ]
    return coeff[t] != 0 and all(
        (ell**h * c) % factorial(h) == 0 for h, c in enumerate(coeff)
    )


def main() -> int:
    """Test both signs and include a square start and a multiple of three."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    pos, neg, tests = laps(5 if args.quick else 7)
    checker.check(
        f'{pos} positive and {neg} negative laps, {tests} lags', min(pos, neg) > 0
    )
    margins = []
    for k in range(8, 65):
        h = 256 * k * k
        cost = 5 * k * comb(k, 2)
        margins.extend(
            (
                8 * ((k - 1) * (h - 4) - 16 * k - 16 * cost) - 4 * (h + 1) * k,
                64 * ((k - 1) * h - 20 * cost) - 40 * (h + 1) * k,
            )
        )
    checker.check('short block endpoints', min(margins) >= 0)
    start = square()
    checker.check(
        'zero binary row and eight independent later sites', isqrt(start) ** 2 == start
    )
    positive = (1 << 8194) - 7
    checker.check('finite initial multiple of three', positive % 3 == 0)
    for x, q in ((start, 1), (positive, 7), (-(1 << 8194) - 251, 251)):
        shifts = nodes(x, q)
        count = 0
        for ell in (2, 3, 5, 251):
            lists = []
            if ell == 2 and not args.quick:
                lists.extend(
                    e
                    for e in product((0, 1), repeat=9)
                    if sum(e) > 0 and sum(e) % 2 == 0
                )
            else:
                for i, j in combinations(range(9), 2):
                    pair = [0] * 9
                    pair[i], pair[j] = ell - 1, 1
                    lists.append(tuple(pair))
                lists.append((ell - 1,) * 8 + (8 % ell,))
            for e in lists:
                if not isolate(shifts, ell, e):
                    raise ArithmeticError(f'coefficient at {q}, {ell}, {e}')
            count += len(lists)
        checker.check(
            f'denominator {q}, {count} power lists',
            count == (148 if args.quick else 366),
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
