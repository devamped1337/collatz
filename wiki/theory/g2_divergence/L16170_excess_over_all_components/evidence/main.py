"""Check the global excess bounds in L16170.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16170_excess_over_all_components/evidence/main.py

Allow several minutes for descent below 9 times 2^30 and 571 octave
bounds. Quick mode keeps small starts, the prefix census, arithmetic
and three rows. The infinite variation argument is separate.
Use --quick for reduced coverage. Arithmetic uses integers and fractions,
with the repository harness and the clock helpers in L16170.
"""

from __future__ import annotations

import sys
from bisect import bisect_left
from fractions import Fraction as F
from math import comb
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent.joinpath('util')))
from clock_arithmetic import require, step


M = 9 << 30


def table(k):
    rows = [(1, 0)]
    for _ in range(k):
        new = []
        for h in (0, 1):
            for a, v in rows:
                z = v + h * a
                new.append((3 * a, (3 * z + 1) >> 1) if z & 1 else (a, z >> 1))
        rows = new
    return rows


def prefix(k):
    live = [(1, 0, 0)]
    for t in range(1, k + 1):
        new = []
        for a, b, v in live:
            for u in range(2):
                z = v + u * a
                c, w = (3 * a, (3 * z + 1) >> 1) if z & 1 else (a, z >> 1)
                if c > 1 << t:
                    new.append((c, b + (u << (t - 1)), w))
        live = new
    return live


def suffix(k, h, a):
    rows = [(1, 0, True)]
    for i in range(1, h + 1):
        new = []
        for u in (0, 1):
            for r, v, alive in rows:
                z = v + u * r
                c, w = (3 * r, (3 * z + 1) >> 1) if z & 1 else (r, z >> 1)
                new.append((c, w, alive and a * c > 1 << (k + i)))
        rows = new
    return rows


def sieve(chk: Checker, quick: bool) -> None:
    base = 1 << 16
    k, h = 21, 15
    for t in range(1, k + h + 1):
        for j in range(t + 1):
            if 3**j < 1 << t:
                require((3 * base + 1) ** j < (base**j) << t, 'first drop')
    for start in range(3, base, 2):
        x = step(start)
        for _ in range(1000):
            if x < start:
                break
            x = step(x)
        require(x < start, 'small starts')
    allowed = [i for i in range(9) if (2 * i - 1) % 3 and (8 * i - 5) % 9]
    require(allowed == [0, 1, 3, 6, 7], 'inverse classes')
    if quick:
        chk.check('prefix count after the small descent tests', len(prefix(k)) == 46611)
        return
    width = M >> k
    block = 1 << h
    require(width <= block and width << k == M, 'coverage')
    first = sorted(prefix(k))
    more = table(14)
    mask = (1 << 14) - 1
    count = 0
    tested = 0
    prev = 0
    for a, b, v in first:
        if a != prev:
            prev = a
            inv = pow(a, -1, block)
            rows = suffix(k, h, a)
            opts = [[] for _ in range(9)]
            for m in range(block + width):
                q, z = divmod(m * a, block)
                r, s, live = rows[z]
                if live:
                    for i in allowed:
                        opts[(i - (m << k)) % 9].append((m, m << k, r, s + q * r))
        # Translate the high input coordinate so that the suffix uses m*a.
        shift = (v * inv) % block
        y = (v - a * shift) >> h
        lo = b - (shift << k)
        arr = opts[lo % 9]
        left = bisect_left(arr, (shift,))
        right = bisect_left(arr, (shift + width,))
        count += right - left
        for _, x0, r, s in arr[left:right]:
            x = x0 + lo
            if x < base:
                continue
            tested += 1
            z = s + r * y
            if z >= x:
                fuel = 128
                while z >= x:
                    c, d = more[z & mask]
                    z = d + c * (z >> 14)
                    fuel -= 1
                    if not fuel:
                        raise RuntimeError('jump limit')
    chk.check(
        'descent sieve coverage',
        (len(first), count, tested) == (46611, 41224502, 41224231),
    )
    print('sieve prefix', len(first), 'joint', count, 'tested above base', tested)


def logs(q, p=1):
    # Natural log of (q+p) over (q-p) via the odd power series.
    r = F(p, q)
    v = sum(2 * r**j * F(1, j) for j in range(1, 81, 2))
    return v, v + 2 * r**81 * F(q * q, 81 * (q * q - p * p))


def arithmetic():
    ln2_lo, ln2_hi = logs(3)
    a, b = logs(2)
    require(ln2_lo > F(693147, 10**6) and ln2_hi < 1, 'log 2')
    require(
        176251 * ln2_hi < 111202 * a and 79335 * (b + F(1, 3 * M)) < 125743 * ln2_lo,
        'Farey bounds',
    )
    require(125743 * 111202 - 176251 * 79335 == 1, 'neighbors')
    print(
        'odd period at least',
        111202 + 79335,
        'shortcut length at least',
        176251 + 125743,
    )
    # Tilt 61 over 125 and elementary rational enclosures.
    require(140249925**125 < 2**61 * 10**1000, 'binary tilt')
    require(170936644**125 * M**61 > (3 * M + 1) ** 61 * 10**1000, 'ternary tilt')
    require(270936644 * 10**6 < 2 * 140249925 * 965907, 'tilt rate')
    require(
        63092975 * b < 10**8 * ln2_lo and 10**8 * ln2_hi < 63092976 * a,
        'entropy parameter',
    )
    for numerator, lower in ((63092976, True), (63092975, False)):
        v = 10**8 - numerator
        lo, hi = logs(10**8 + numerator, v)
        left, right = logs(10**8 + v, numerator)
        if lower:
            require(numerator * lo + v * left > 94995552 * ln2_hi, 'entropy lower')
        else:
            require(numerator * hi + v * right < 94995553 * ln2_lo, 'entropy upper')
    require(
        63092975**5 > 3**2 * 36907025**5 and 63092976**2 < 3 * 36907024**2,
        'optimal tilt',
    )
    print('entropy strictly between 94995552/100000000 and 94995553/100000000')
    print('tilt 61/125 rate below 965907/1000000')


UNIT = 10**10
L = 40000000
W = {0: 780, 8: 108, 16: 108, 24: 132, 30: 192}
A = 4760
H = 7
U = 124
V = 600
STRIDE = U + 54
MASK = (1 << (STRIDE * A)) - 1


def ceil(a, b):
    return (a + b - 1) // b


def suffixes(d, skip):
    # Maximize partial sums of sorted pair weights over the three exclusions.
    m = 1 << (H + d)
    b = (12 if d else 9) << H
    rows = []
    for miss in range(3):
        w = [
            sum(
                ceil(UNIT << H, b + r + s * m)
                for s in range(3)
                if (r + s * m) % 3 != miss and (r + s * m) * 8 >= skip * 3 * m
            )
            for r in range(m)
        ]
        rows.append(sorted(w, reverse=True))
    opts = []
    for j in range(H + 1):
        for a in range(1 + d):
            opts.append(
                (3 ** (H - j) * (3**d + (2 * 3 ** (1 - a) if d else 0)), comb(H, j))
            )
    ans = []
    r = old = 0
    for factor, c in sorted(opts):
        r += c
        top = max(sum(w[:r]) for w in rows)
        ans.append((factor, top - old))
        old = top
    require(r == m and old < 1 << 40, 'suffix weight')
    return ans


def histogram(n, d, i):
    # In each packed integer the digit at cost e counts surviving prefixes.
    states = {0: 1}
    end = n - H
    cap = (8 * (9 + 3 * d) + (3 + 3 * d) * i) * (L + 1) << (n - 30)
    for t in range(end + 1):
        w = W.get(n - t, 0) + d * W.get(n - t + 1, 0)
        new = {}
        for j, poly in states.items():
            if (72 * L << t) > cap * 3**j:
                continue
            if w:
                e = ((w * L) << t) // ((L + 1) * 3**j)
                if e >= A:
                    continue
                poly = poly << (STRIDE * e) & MASK
                if not poly:
                    continue
            if t == end:
                new[j] = poly
            else:
                new[j + 1] = new.get(j + 1, 0) + poly
                if t:
                    new[j] = new.get(j, 0) + poly
        states = new
    return states


def row_sum(n, d, options):
    if n > U:
        row = 0
        for j in range(1, n - H + 1):
            den = (L + 1) * 3 ** (j + H + d)
            num = (W[0] * L) << n
            if num >= A * den:
                continue
            row += comb(n - H - 1, j - 1) * sum(
                max(0, A - (f * num) // den) * g for f, g in options[0]
            )
        return row
    packed = 0
    prev = {}
    for i in range(1, 9) if n < 39 else [8]:
        states = histogram(n, d, i)
        for j, p in states.items():
            p -= prev.get(j, 0)
            if not p:
                continue
            for f, g in options[i - 1 if n < 39 else 0]:
                e = ((f * W[0] * L) << n) // ((L + 1) * 3 ** (j + H + d))
                if e < A:
                    packed += (p * g) << (STRIDE * e)
        prev = states
    packed &= MASK
    X = 1 << STRIDE
    # Evaluation and first derivative at one, extracted in a single reduction.
    moment, mass = divmod(packed % ((X - 1) ** 2), X - 1)
    row = A * mass - moment
    require(0 <= row < X - 1, 'moment range')
    if n in (30, 39, U):
        test = 0
        for i in range(A):
            test += (A - i) * (packed & (X - 1))
            packed >>= STRIDE
        require(test == row and not packed, 'direct moment')
    return row


def power_tests():
    require((3 * M + 1) ** (V + 1) * L < (L + 1) * (3 * M) ** (V + 1), 'clock drift')
    require(A < 9 * W[0] and 2 * W[0] > 0, 'endpoint threshold')
    require(A - (F(4, 3) + F(1, M)) * sum(W.values()) > 2999, 'ordinary charge')
    require(197351**52 < 2**51 * 10**260, 'even ratio')
    require(67188**52 * (3 * M + 1) ** 51 < (2 * M) ** 51 * 10**260, 'odd ratio')
    require(32812 * 10000 < 3371 * 97351, 'shortcut cost')
    lifts = {0: 103540, 8: 107553, 16: 107553, 24: 107138, 30: 106369}
    for k, w in W.items():
        require(lifts[k] ** 52 * w >= A * 10**260, 'power comparison')
    cost = sum(w * lifts[k] for k, w in W.items())
    require(A - F(13371 * cost, 10**9) > 2907, 'fractional charge')
    require(1013419**52 > 2 * 10**312, 'octave power')
    require((A << 40) < 1 << 54 and min(k for k in W if k) > H, 'packing')


def certificate(chk: Checker, quick: bool) -> None:
    power_tests()
    checkpoints = {
        30: 475257550052592533669,
        31: 1512444243925388643401,
        38: 206450851157755848531899,
        39: 385130816283204214597183,
        124: 458100118002761816701433174970648885089252546730,
        125: 1384030507595043191062672273055708001936624464767,
    }
    rows = (30, 39, 125) if quick else range(30, V + 1)
    data = [0] * (V + 1)
    for d in (0, 1):
        options = [suffixes(d, skip) for skip in range(8)]
        for n in rows:
            data[n] += row_sum(n, d, options)
    for n, expected in checkpoints.items():
        if n in rows:
            chk.check(f'weighted octave {n}', data[n] == expected, str(data[n]))
    if quick:
        return
    for title, b, q, expected in (
        ('ordinary', F(1), 2999, (371904474957408, 14061862514897, 39552328)),
        ('power 51/52', F(1013419, 10**6), 2907,
         (866400885245436, 128737262768963, 214974628097)),
    ):
        # Round each octave up to units of 10^-15 before summing.
        power = b**36
        small = middle = 0
        for n in range(30, V + 1):
            part = ceil(
                data[n] * power.numerator * 10**21,
                (UNIT * q * 2079441 * power.denominator) << n,
            )
            if n <= U:
                small += part
            else:
                middle += part
            power *= b
        r = b * F(965907, 10**6)
        require(r < 1, 'geometric tail')
        tail = (
            F(2 * A * 10**21, 2079441 * q)
            * b**6
            * r ** (V + 1)
            * F(r.denominator, r.denominator - r.numerator)
        )
        last = ceil(tail.numerator, tail.denominator)
        total = small + middle + last
        print(title, 'upper units 10^-15', small, middle, last, 'sum', total)
        chk.check(title + ' octave sums and tail', (small, middle, last) == expected)
        target = 385966377024633 if q == 2999 else 995353122642496
        chk.check(title + ' budget', total == target)


def opening():
    k = F(666, 1000)
    require((3 * M + 1) * k < 2 * M, 'one step')
    credit = sum(w * (1 + sum(k**i for i in range(30 - l))) for l, w in W.items())
    require(credit > 4661 and F(4661, 2999) > F(1501, 1000), 'starting credit')
    require(3 * M + 1 < 2 * M * F(1501, 1000), 'first unit')


def main() -> int:
    """Run the checks in the selected ranges."""
    args = evidence_parser(__doc__ or 'Check the global excess bounds.').parse_args()
    chk = Checker()
    if args.quick:
        print('Quick mode uses small starts, the prefix census and rows 30, 39, 125.')
    arithmetic()
    opening()
    sieve(chk, args.quick)
    certificate(chk, args.quick)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
