"""Test the moment charges, inversion windows and two grids in L15966.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L15966_the_fourier_cost_of_cycle_majorants/evidence/main.py

Uses Python integers, fractions and the shared tools. Allow a few seconds.
Quick checks length eight. Full adds length ten and the large certificate.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import comb, factorial, gcd

from tools import Checker, evidence_parser


def numerator(word):
    value = 0
    for i, bit in enumerate(word):
        if bit:
            value = 3 * value + (1 << i)
    return value


def quota(check):
    words = ('11101001', '10100111', '11011001', '10011011')
    values = [numerator(map(int, word)) for word in words]
    check.check('equal sums', values == [347, 797, 383, 761] and sum(values[:2]) == sum(values[2:]))
    for word, index in zip(words, (7, 5, 7, 6), strict=True):
        changes = [i for i, bit in enumerate(word) if bit != ('0' + word)[i]]
        due = min(word.rindex('1'), word.rindex('0')) + 1
        check.check(f'last forced switch {word}', due == index and due in changes and len(changes) == 5)


def distance(x, d):
    return min(x % d, -x % d)


def angle(v):
    lo = sum(Q((-1) ** i, (2 * i + 1) * v ** (2 * i + 1)) for i in range(12))
    return lo, lo + Q(1, 25 * v**25)


SCALE = 10**7


def cosines(d):
    a, b = angle(5)
    c, f = angle(239)
    lo, hi = 16 * a - 4 * f, 16 * b - 4 * c
    result = []
    for k in range(d):
        x = lo * Q(2 * distance(k, d), d)
        y = sum((-1) ** i * x ** (2 * i) / factorial(2 * i) for i in range(12))
        error = hi - lo + x**24 / factorial(24)
        result.append(((y - error) * SCALE // 1, -((error - y) * SCALE // 1)))
    return result


def windows(hist, d, table, moment):
    n = sum(hist.values())
    targets = range(d) if d == 13 else sorted({0, d // 2, min(hist)})
    for r in targets:
        row = [
            tuple(sum(a * table[(v - r) * k % d][i] for v, a in hist.items()) for i in (0, 1))
            for k in range(d)
        ]
        for h in range(1, d // 8 + 1):
            den = d * SCALE * (h + 1)
            sums = Counter()
            for k in range(-(d // 2), d // 2 + 1):
                block, j = divmod(k, h)
                for part, weight in enumerate((h - j, j + 1)):
                    for side, value in enumerate(row[k % d]):
                        sums[block, part, side] += weight * value
            low = sum(value for (_, _, i), value in sums.items() if i == 0)
            if not low <= hist[r] * den <= sum(sums.values()) - low:
                return False
            lower = sum(
                max(value, -sums[l, part, 1], 0)
                for (l, part, side), value in sums.items() if side == 0
            )
            if (16 * lower) ** 3 * 8 * h * moment * n * (2 * (h + 1)) ** 4 < n**4 * den**3:
                return False
            if h == 1 and lower**3 * moment * n * 16 < n**4 * den**3:
                return False
    return True


def small(check, s, p):
    d = 2**s - 3**p
    table = cosines(d)
    for m in range(1, min(p, s - p) + 1):
        hist = Counter()
        for positions in combinations(range(s), p):
            word = tuple(int(i in positions) for i in range(s))
            if any(word == word[i:] + word[:i] for i in range(1, s)):
                continue
            if sum(word[i] > word[i - 1] for i in range(s)) != m:
                continue
            value = numerator(word)
            if d <= 2 * value and value <= (p + 2) * 2**s:
                hist[value % d] += 1
        if not hist:
            continue
        sums = Counter()
        for x, a in hist.items():
            for y, b in hist.items():
                sums[(x + y) % d] += a * b
        moment = sum(n * n for n in sums.values())
        lifts = 1 + 4 * (p + 2) * Q(2**s, d)
        u = Q(p, s)
        a, b = Q(m, p), Q(m, s - p)
        rho = max(abs(1 - 2 * a), abs(1 - 2 * b))
        prob = (a * b) ** m * (1 - a) ** (p - m) * (1 - b) ** (s - p - m)
        bounds = (
            ((1 + (1 - 2 * u) ** 4) / 2) ** s / (u**p * (1 - u) ** (s - p)) ** 4,
            2 ** (8 * m) * Q(41, 16) ** s,
            16 * ((1 + rho**4) / 2) ** s / prob**4,
        )
        check.check(f'fourth moment {s} {m}', moment <= lifts * min(bounds))
        check.check(f'translated windows {s} {m}', windows(hist, d, table, moment))


def count(p, q, m):
    return (comb(p - 1, m - 1) * comb(q - 1, m - 1) + m - 1) // m


def fourth_bits(s, m, k):
    v = 2**k
    return ((v**4 + 6 * v**2 + 1) ** s).bit_length() + (8 * m - 4 * s) * k


def finite(check):
    s, p, q, m = 301994, 190537, 111457, 1941
    a, b, r, j = 136500, 79800, 50000, 80004
    t = 3**p
    d = 2**s - t
    size, rem = divmod(s * comb(p - 1, m - 1) * comb(q - 1, m - 1), m)
    check.check('cell', gcd(s, p) == 1 and not rem and t > 15000000 * d > 0 and m**5 > s**3)
    cap = s * (p + 1) * ((p << s) // (3 * d) + 3)
    check.check('cosine degree', 4 * (100 * cap * s - 1).bit_length() == 404)
    left = (27018, 15828, 970)
    right = (27019, 15829, 971)
    totals = tuple(x + y for x, y in zip(left, right, strict=True))
    check.check('cut totals', totals == (p - a, q - b, m) and left[0] * right[1] > right[0] * left[1])
    x, y, whole = count(*left), count(*right), count(*totals)
    check.check('rectangle', 2**22531 < x * y <= whole and whole * s <= size)
    check.check(
        'bit lengths',
        [v.bit_length() for v in (d, size, whole, x, y)] == [301971, 29730, 22562, 11262, 11271],
    )
    err = (p + 1) * max(3 ** (p - a) << a, 1 << (s - b))
    check.check('precision', err << max(79750, r + 29740) < d and 2 * (t - err) > d)
    z = t << r
    step = 6**80000
    k = (2 * z + d) // (2 * d)
    diff = step * ((2 * (z - k * d) + k * step) // (2 * k * step))
    other = d + diff
    check.check('moduli', gcd(d, other) == gcd(6, other) == 1 and 0 < abs(diff) << 50024 < d)
    check.check('valuation', diff % (1 << j) == 1 << (j - 1) and j < a and r < b)
    check.check('anchors', 5 * (distance(t, d) - err) > d and 6 * (distance(t, other) - err) > other)
    check.check('backward native', (distance(z, d) - (err << r)) << 17 > d)
    check.check('backward moved', (abs(z - k * other) + (err << r)) * (size << 8) < other)
    check.check('inverse', t + err + max(d, other) < min(d, other) << 24 and size << 8 < 1 << (j - 24))
    gain = 3**j
    phase = (gain << (s - j)) % d
    check.check('forward native', 381 * d < 1000 * phase < 382 * d and gain * err << 100 < d << j)
    check.check('forward moved', gain * (t + err + d) * abs(diff) << 3000 < (d * other) << j)
    check.check('homogeneous error', (gain - 2**j) * abs(diff) << 3000 < other << j)
    core = fourth_bits(s - a - b, m, 3)
    cell = fourth_bits(s, m, 4)
    check.check('fourth bounds', core == 57691 and cell == 72213)
    check.check('one lift', s - a - b == 85694 and 2 * 3**85694 < min(d, other))
    check.check('full lifts', 4 * (p + 2) * 2**s < d << 45 and s < 2**19 and 8 * 2**1000 < d)
    check.check('product cost', 4 * (22531 - 2) - core - 22562 > 3 * 3250)
    check.check('full cost', 4 * (29729 - 19 - 1002) - cell - 46 - 1003 - 29731 > 3 * (3900 + 4))


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    quota(check)
    check.check('entropy', 2 ** (986 * 7) * 4**4000 * 3**3000 > 7**7000)
    check.check('density range', 3**631 > 2**1000 and 2**7 > 3**4)
    check.check('column bias', (100**4 + 27**4) ** 1000 < 100**4000 << 8)
    small(check, 8, 5)
    if not args.quick:
        small(check, 10, 6)
        finite(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
