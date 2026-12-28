"""Check reversed gap windows, spacing, and marked negative cycles.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15503_total_period_at_high_odd_density/evidence/main.py
Allow a few seconds. Both modes use exact integer and rational arithmetic.
Finite orbits test proof steps, not the asymptotic estimates.
"""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, pairwise
from math import comb, lcm

from tools import Checker, evidence_parser


def orbit(word):
    """Return the actual shortcut orbit from the formal fixed point."""
    numerator = 0
    for i, bit in enumerate(word):
        if bit:
            numerator = 3 * numerator + 2**i
    modulus = 3 ** sum(word) - 2 ** len(word)
    point = Q(-numerator, modulus)
    points = []
    for _ in word:
        points.append(point)
        bit = point.numerator % 2
        point = (3**bit * point + bit) / 2
    return modulus, points, point


def cycles(check, limit):
    """Count marked sites before reducing to one copy of each least lap."""
    distinct = returns = density = True
    repeated = reduced = False
    laps = {}
    for n in range(1, limit + 1):
        for k in range((3 * n + 3) // 4, n + 1):
            starts = set()
            for zeros in combinations(range(n), n - k):
                word = tuple(int(i not in zeros) for i in range(n))
                modulus, points, end = orbit(word)
                starts.add(points[0])
                returns &= points[0] == end and all(
                    x < 0
                    and x.numerator % 2 == bit
                    and x.denominator == end.denominator
                    and modulus % x.denominator == 0
                    for x, bit in zip(points, word, strict=True)
                )
                period = len(set(points))
                lap = points[:period]
                density &= lap * (n // period) == points
                density &= n * sum(x.numerator % 2 for x in lap) == k * period
                repeated |= 1 < period < n
                reduced |= 1 < end.denominator < modulus
                laps[min(lap)] = lap
            distinct &= len(starts) == comb(n, k)
    check('formal fixed points realize the prescribed negative returns', returns)
    check('one distinct marked start per word at each length and weight', distinct)
    check('the least lap retains its density', density)
    check(
        'nonconstant repetitions and proper denominator divisors', repeated and reduced
    )
    return laps.values()


def height(y, excess):
    """Compare y*(3-2*sqrt(2)) with 2^(excess/2) by squaring."""
    p, q = y.numerator, y.denominator
    bound = q * 2 ** (excess // 2)
    if excess % 2:
        return (3 * p) ** 2 <= 2 * (2 * p + bound) ** 2
    return max(0, 3 * p - bound) ** 2 <= 8 * p**2


def windows(check, laps):
    """Use a=3/4, beta=3/2, epsilon=1/4. Store 2E and 3D as integers."""
    reverse = drift = budget = slide = tilt = True
    shifts = set()
    rows = defaultdict(set)
    shared = above = False
    for lap in laps:
        n = len(lap)
        pos = [i for i in reversed(range(n)) if lap[i].numerator % 2]
        k = len(pos)
        y = [-lap[i] for i in pos]
        gaps = [(pos[i] - pos[(i + 1) % k]) % n or n for i in range(k)]
        e = [
            max(2 * sum((gaps + gaps)[i + k - m : i + k]) - 3 * m for m in range(k + 1))
            for i in range(k)
        ]
        costs = []
        for i, gap in enumerate(gaps):
            j = (i + 1) % k
            reverse &= 3 * y[j] == 2**gap * y[i] + 1 and height(y[i], e[i])
            drift &= e[j] == max(0, e[i] + 2 * gap - 3)
            # Subtract the common c(1) from every corrected cost.
            f = 2 * (gap - 1) + e[i] - e[j]
            drift &= f <= 1 and (e[j] == 0 or f == 1)
            costs.append(f)
        for t in (4, 4 * k):
            scores = [
                2 * t + 3 - 3 * sum(costs[(i + h) % k] for h in range(t))
                for i in range(k)
            ]
            budget &= sum(max(s, 0) for s in scores) >= 3 * k
            used = set()
            for i, score in enumerate(scores):
                if score <= 0:
                    continue
                r = next((h for h in range(t) if e[(i + t - h) % k] == 0), None)
                if r is None:
                    slide = False
                    continue
                j = (i - r) % k
                shared |= j in used
                used.add(j)
                shifts.add(r)
                u = tuple(gaps[(j + h) % k] for h in range(t))
                rows[u].add(y[j])
                z = e[j] // 2
                above |= z > 0
                raw = 2 * t + 3 - 6 * (sum(u) - t)
                prefix = 2 * (sum(u[:r]) - r) - r
                slide &= score <= scores[j] == raw - 3 * e[j]
                slide &= score == raw + 3 * prefix - 3 * e[i]
                tilt &= 4 * score <= 4 * raw + 3 * prefix - 18 * z
    check('reverse recurrence and real height bound', reverse)
    check('reflection and maximal corrected cost', drift)
    check('positive deficits pay for every odd lap', budget)
    check('last zero and both shifted-window formulas', slide)
    check('combined bound for the shifted window', tilt)
    check('empty and nonempty shifts and a shared start', 0 in shifts and shared)
    check('positive height bin occurs', above)
    return rows


def spacing(check, rows):
    divisor = cutoff = True
    unequal = False
    for u, starts in rows.items():
        for x, y in pairwise(sorted(starts)):
            b, c = x.denominator, y.denominator
            unequal |= b != c
            step = 3 ** len(u)
            delta = y - x
            divisor &= delta * lcm(b, c) % step == 0
            cutoff &= delta * b * c % step == 0 and delta * max(b, c) ** 2 >= step
    check('spacing with the common multiple', divisor)
    check('spacing with the product of denominators', cutoff)
    check('two starts with different denominators share a block', unequal)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    laps = cycles(checker.check, 10 if args.quick else 15)
    rows = windows(checker.check, laps)
    spacing(checker.check, rows)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
