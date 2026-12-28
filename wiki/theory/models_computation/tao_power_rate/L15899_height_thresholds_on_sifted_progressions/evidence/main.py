"""Check the clock split, exact valuation sieve, and sampled class identity.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15899_height_thresholds_on_sifted_progressions/evidence/main.py
Use 256 starts, delays through 7, and 256 indices per progression, or
--quick for 64 starts, delays through 4, and 128 indices. Use Python
integers and fractions with the repository evidence tools. Expect a
few seconds or less. No infinite clock or asymptotic bound is tested.
"""

from collections import Counter
from fractions import Fraction as Q
from math import comb, inf, prod

from tools import Checker, evidence_parser

BLOCKS = ((3, 5, 7), (11, 13, 17, 19))
PRIMES = sum(BLOCKS, ())


def height(x, m):
    """Iterate U, then normalize."""
    for _ in range(m):
        x = (3 * x + (x & -x)) // 2
    return Q(x << m, 3**m)


def clocks(last, depth, check):
    """Compare the odd clock to a delayed shortcut observation."""
    for x in range(1, last + 1):
        y, j = x, 0
        for t in range(1, depth + 1):
            if y % 2:
                j += 1
                y = 3 * y + 1
            y //= 2
            for m in range(t + 3):
                value = height(x, m)
                if j <= m:
                    valid = value == Q(1 << t, 3**j) * height(y, m - j)
                else:
                    valid = 0 <= value - x <= 1 << t
                check.check(f'clock {x}, {t}, {m}', valid)


def valuation(x, p):
    """Include the zero of a shifted input."""
    if x == 0:
        return inf
    v = 0
    while x % p == 0:
        v += 1
        x //= p
    return v


def sieve(a, d, shifts, length, check):
    """Recover the exact classes after stripping the progression step."""
    rows = {}
    for n in range(length):
        x = a + d * n
        vector = tuple(valuation(x + h, p) for p in PRIMES for h in shifts)
        if inf in vector:
            check.check(f'infinite at {x}', -x in shifts)
        else:
            rows.setdefault(vector, set()).add(n)

    error = 0
    for vector, indices in rows.items():
        n0 = min(indices)
        sizes = {}
        for p in PRIMES:
            v = valuation(d, p)
            sizes[p] = max(0, max(valuation(a + d * n0 + h, p) - v for h in shifts))
        step = prod(p**e for p, e in sizes.items())
        forbidden = {}
        for p, e in sizes.items():
            scale = p ** (e + valuation(d, p))
            forbidden[p] = set()
            for h in shifts:
                x = a + d * n0 + h
                if valuation(x, p) == valuation(d, p) + e:
                    unit = d * step // scale
                    target = -x // scale
                    forbidden[p].add(target * pow(unit, -1, p) % p)
        found = set()
        for n in range(n0 % step, length, step):
            w = (n - n0) // step
            counts = [sum(w % p in forbidden[p] for p in block) for block in BLOCKS]
            if not any(counts):
                found.add(n)
            polynomials = [1 - u + comb(u, 2) for u in counts]
            excess = prod(polynomials) - int(not any(counts))
            bound = sum(comb(u, 2) * polynomials[1 - i] for i, u in enumerate(counts))
            check.check(f'truncation {a}, {d}, {n0}, {n}', 0 <= excess <= bound)
            error += excess
        check.check(f'valuation row {a}, {d}, {vector}', found == indices)
    return error


def words(depth, check):
    """Test the first sign and the square of the score on odd progressions."""
    for s in range(1, depth + 1):
        for b in (1, 3, 5, 15):
            for a in range(1, b + 1):
                signed, counts = Counter(), Counter()
                for n in range(1 << s):
                    x = y = a + b * n
                    j = 0
                    for _ in range(s):
                        if y % 2:
                            y = 3 * y + 1
                            j += 1
                        y //= 2
                    counts[j] += 1
                    signed[j] += 2 * (x % 2) - 1
                tag = f'{s}, {b}, {a}'
                for j in range(s + 1):
                    check.check(f'count {tag}, {j}', counts[j] == comb(s, j))
                    check.check(
                        f'sign {tag}, {j}', s * signed[j] == (2 * j - s) * counts[j]
                    )
                moment = sum((2 * j - s) ** 2 * counts[j] for j in counts)
                check.check(f'moment {tag}', moment == s * 2**s)


def sampling(last, check):
    """Compare direct draws with the sum after class sizes cancel."""
    values = {
        x: (2 * (x % 2) - 1) * (height(x, 3) <= last // 2) for x in range(1, last + 1)
    }
    mean = Q(sum(values.values()), last)
    sample = [x for x in values if all(x % p for p in PRIMES)]
    unequal = False
    for b in range(1, 2 * last, 2):
        sizes = Counter(x % b for x in sample)
        totals = Counter()
        for x in sample:
            totals[x % b] += values[x]
        draws = sum(abs(Q(totals[x % b], sizes[x % b]) - mean) for x in sample)
        grouped = sum(abs(totals[a] - sizes[a] * mean) for a in range(b))
        check.check(f'sampled class {b}', draws == grouped)
        flat = sum(abs(Q(totals[a], sizes[a]) - mean) for a in sizes)
        unequal |= flat / len(sizes) != draws / len(sample)
    check.check('sampling differs from uniform occupied classes', unequal)


def main():
    """Exercise both clock regimes and overlapping local conditions."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    last, depth, length = (64, 4, 128) if args.quick else (256, 7, 256)
    clocks(last, depth, check)
    error = 0
    for d in (1, 3, 15, 45):
        for a in sorted({1, d}):
            for shifts in ((0,), (0, -45, 210)):
                error += sieve(a, d, shifts, length, check)
    check.check('strict truncation occurs', error > 0)
    words(depth, check)
    sampling(last, check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
