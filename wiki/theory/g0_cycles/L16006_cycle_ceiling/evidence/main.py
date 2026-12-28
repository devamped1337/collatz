"""Check the cycle excess certificates in L16006.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L16006_cycle_ceiling/evidence/main.py
Allow about twenty seconds for the integer and rational checks, using only the
repository environment. Full mode verifies descent below 9 * 2**30 and
the two sums through octave 600 with geometric remainders. Quick mode
keeps the separate ceiling calculation through octave 400, direct
descent below 294912, the controls, constant bounds and three test rows.
Neither mode tests any instance of a nontrivial positive cycle or
establishes the analytic tail estimates.
"""

from bisect import bisect_left
from fractions import Fraction as F
from math import comb

from tools import Checker, evidence_parser

M = 9 << 30


def step(x):
    return (3 * x + 1) >> 1 if x & 1 else x >> 1


def controls(check):
    # Check odd gaps on integer and rational grids before testing edited steps.
    for title, a, c, examples in (
        ('minus', 3, -1, ((1, '1'), (5, '12'), (17, '1112114'))),
        ('plus5', 3, 5, ((19, '113'), (1, '3'))),
        ('plus7', 3, 7, ((5, '13'), (7, '2'))),
        ('rational', 3, 1, ((F(1, 17), '25'), (F(19, 5), '113'))),
        ('five', 5, 1, ((1, '14'), (13, '115'), (17, '133'))),
        ('native', 3, 1, ((1, '2'),)),
    ):
        for start, gaps in examples:
            x = F(start)
            seen = set()
            S = 0
            errors = set()
            for char in gaps:
                check.check(
                    'odd cycle',
                    x > 0 and x.numerator & 1 and x.denominator & 1 and x not in seen,
                )
                seen.add(x)
                y = a * x + c
                g = (y.numerator & -y.numerator).bit_length() - 1
                check.check('gaps', g == int(char))
                S += g
                errors.add(y - 3 * x - 1)
                x = y * F(1, 1 << g)
            check.check('return', x == start)
            p = len(gaps)
            D = (1 << S) - 3**p
            check.check('sign', (D < 0) == (c < 0))
            check.check(
                'native test',
                (errors == {0} and all(v.denominator == 1 for v in seen))
                == (title == 'native'),
            )
            if start == 1 and c == 5:
                check.check('non-ceiling control', 1 << S > 2 * 3**p)
            print(title, start, gaps, 'D', D)
    x = 7
    seen = set()
    for _ in range(513):
        check.check('finite 5x+1 trace', x not in seen)
        seen.add(x)
        x = (5 * x + 1) >> 1 if x & 1 else x >> 1
    print('5x+1 start 7 distinct shortcut sites', len(seen))
    check.check(
        '445 successors',
        step(step(step(445))) == 167
        and (167 + 1) // 2 - 1 == 83
        and (83 + 1) // 2 - 1 == 41,
    )
    for v, y, err in ((668, 167, -2), (664, 83, -8), (656, 41, -24)):
        x = 445
        lap = []
        errors = []
        for _ in range(27):
            lap.append(x)
            z = v if x == 445 else 250 if x == 167 else step(x)
            if z != step(x):
                errors.append(2 * (z - step(x)))
            x = z
        check.check(
            'relaxed return',
            x == 445 and len(set(lap)) == 27 and next(t for t in lap[1:] if t & 1) == y,
        )
        check.check('relaxed totals', sum(t & 1 for t in lap) == 17 and errors == [err])
        print('445 via', y, 'odd 17 even 10 error', err)
    trap = 10**12 + 3

    def tamper(x):
        return trap if x == trap else step(x)

    check.check(
        'trap',
        tamper(27) == 41
        and tamper(trap) == trap
        and 2 * trap - 3 * trap - 1 == -trap - 1,
    )
    x = trap
    for _ in range(162):
        check.check('early trap return', x != 1)
        x = step(x)
    check.check('native trap trace', x == 1)
    print('T_M fixed', trap, 'native steps to 1', 162)
    links = chains = edits = 0
    for q in [-1] + [w << s for s in range(9) for w in (3, 9, 15, 75)]:
        s = (q & -q).bit_length() - 1
        m = 2 << s
        if q > 0:
            for x in (5, 7, 11, 13, 17, 23):
                hits = 0
                for k in range(m):
                    y = step(x) + k * q
                    for _ in range(s):
                        y = step(y)
                    hits += (y + 1) % m == 0
                check.check('congruence link', hits == 1)
                links += 1
        x = m * 1001 - 1
        if x % 3 == 0:
            x += 2 * m
        start_edits = edits
        for _ in range(128):
            check.check('congruence readiness', x % 3 and (x + 1) % m == 0)
            z = step(x)
            y = z + q * (((x + 1) // m) & 1)
            check.check(
                'congruence growth', y % 3 and (y + 1) % m == 0 and 3 * y >= 4 * x
            )
            check.check(
                'congruence edits', (y - z) % q == 0 and 2 * y - 3 * x - 1 in (0, 2 * q)
            )
            edits += y != z
            x = y
        check.check('at least one edit per chain', edits > start_edits)
        chains += 1
    check.check(
        'link, chain and edit counts', (links, chains, edits) == (216, 37, 2267)
    )


def short_proof(check):
    # Independent ceiling calculation. No block tables or digit packing.
    floor = 9 << 15
    for start in range(3, floor, 2):
        x = start
        for _ in range(1000):
            x = step(x)
            if x < start:
                break
        check.check('direct descent', x < start)
    check.check('floor', F(1, 1) + F(1, 3 * floor) < F(1001, 1000))
    check.check(
        'short drift', (3 * floor + 1) ** 401 * 1000 < (3 * floor) ** 401 * 1001
    )
    check.check('short net', 45 - 12 * (F(4, 3) + F(1, floor)) > F(2899, 100))
    check.check('root three', 1732052**2 * floor > (3 * floor + 1) * 10**12)
    check.check(
        'root tilt', 1414213**2 < 2 * 10**12 and 2732052 * 1000 < 2 * 1414213 * 966
    )
    # Pair weights 1/9+1/10 and 1/12+1/14 in units of 1/1260.
    check.check(
        'pairs',
        1260 * (F(1, 9) + F(1, 10)) == 266 and 1260 * (F(1, 12) + F(1, 14)) == 195,
    )
    factor = F(10**8, 2079441 * 2899)
    total = 0
    for n in range(15, 401):
        den = 1001 * 3**n
        row = 0
        for j in range(1, n + 1):
            debit = (1000 << n) * 3 ** (n - j)
            score = 266 * max(0, 45 * den - 12 * debit)
            score += 195 * (
                max(0, 45 * den - 36 * debit) + max(0, 45 * den - 20 * debit)
            )
            row += comb(n - 1, j - 1) * score
        total += ceil(
            row * factor.numerator * 10**12, (1260 * den * factor.denominator) << n
        )
    # The tail uses the same loose multiplier 2A as the main certificate.
    tail = 90 * factor * F(966, 1000) ** 401 * F(1000, 34)
    last = ceil(tail.numerator * 10**12, tail.denominator)
    check.check(
        'short ceiling',
        (total, last) == (961919560568, 41533303) and total + last == 961961093871,
    )
    print(
        'short proof floor',
        floor,
        'upper units 10^-12',
        total,
        last,
        'sum',
        total + last,
    )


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


def sieve(check):
    base = 1 << 16
    k, h = 21, 15
    for t in range(1, k + h + 1):
        for j in range(t + 1):
            if 3**j < 1 << t:
                check.check('first drop', (3 * base + 1) ** j < (base**j) << t)
    for start in range(3, base, 2):
        x = step(start)
        for _ in range(1000):
            if x < start:
                break
            x = step(x)
        check.check('small starts', x < start)
    allowed = [i for i in range(9) if (2 * i - 1) % 3 and (8 * i - 5) % 9]
    check.check('inverse classes', allowed == [0, 1, 3, 6, 7])
    width = M >> k
    block = 1 << h
    check.check('coverage', width <= block and width << k == M)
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
    check.check(
        'sieve census', len(first) == 46611 and count == 41224502 and tested == 41224231
    )
    print('sieve prefix', len(first), 'joint', count, 'tested above base', tested)


def logs(q, p=1):
    # Natural log of (q+p) over (q-p) via the odd power series.
    r = F(p, q)
    v = sum(2 * r**j * F(1, j) for j in range(1, 81, 2))
    return v, v + 2 * r**81 * F(q * q, 81 * (q * q - p * p))


def arithmetic(check):
    ln2_lo, ln2_hi = logs(3)
    a, b = logs(2)
    check.check('log 2', ln2_lo > F(693147, 10**6) and ln2_hi < 1)
    check.check(
        'Farey bounds',
        176251 * ln2_hi < 111202 * a and 79335 * (b + F(1, 3 * M)) < 125743 * ln2_lo,
    )
    check.check('neighbors', 125743 * 111202 - 176251 * 79335 == 1)
    print(
        'given the large floor, odd period at least',
        111202 + 79335,
        'shortcut length at least',
        176251 + 125743,
    )
    # Tilt 61 over 125 and elementary rational enclosures.
    check.check('binary tilt', 140249925**125 < 2**61 * 10**1000)
    check.check('ternary tilt', 170936644**125 * M**61 > (3 * M + 1) ** 61 * 10**1000)
    check.check('tilt rate', 270936644 * 10**6 < 2 * 140249925 * 965907)
    check.check(
        'entropy parameter',
        63092975 * b < 10**8 * ln2_lo and 10**8 * ln2_hi < 63092976 * a,
    )
    for numerator, lower in ((63092976, True), (63092975, False)):
        v = 10**8 - numerator
        lo, hi = logs(10**8 + numerator, v)
        left, right = logs(10**8 + v, numerator)
        if lower:
            check.check('entropy lower', numerator * lo + v * left > 94995552 * ln2_hi)
        else:
            check.check('entropy upper', numerator * hi + v * right < 94995553 * ln2_lo)
    check.check(
        'optimal tilt',
        63092975**5 > 3**2 * 36907025**5 and 63092976**2 < 3 * 36907024**2,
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


def suffixes(d, skip, check):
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
    check.check('suffix weight', r == m and old < 1 << 40)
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


def row_sum(n, d, options, check):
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
    check.check('moment range', 0 <= row < X - 1)
    if n in (30, 39, U):
        test = 0
        for i in range(A):
            test += (A - i) * (packed & (X - 1))
            packed >>= STRIDE
        check.check('direct moment', test == row and not packed)
    return row


def power_tests(check):
    check.check(
        'clock drift', (3 * M + 1) ** (V + 1) * L < (L + 1) * (3 * M) ** (V + 1)
    )
    check.check('endpoint threshold', A < 9 * W[0] and 2 * W[0] > 0)
    check.check('ordinary charge', A - (F(4, 3) + F(1, M)) * sum(W.values()) > 2999)
    check.check('even ratio', 197351**52 < 2**51 * 10**260)
    check.check('odd ratio', 67188**52 * (3 * M + 1) ** 51 < (2 * M) ** 51 * 10**260)
    check.check('shortcut cost', 32812 * 10000 < 3371 * 97351)
    lifts = {0: 103540, 8: 107553, 16: 107553, 24: 107138, 30: 106369}
    for k, w in W.items():
        check.check('power comparison', lifts[k] ** 52 * w >= A * 10**260)
    cost = sum(w * lifts[k] for k, w in W.items())
    check.check('fractional charge', A - F(13371 * cost, 10**9) > 2907)
    check.check('octave power', 1013419**52 > 2 * 10**312)
    check.check('packing', (A << 40) < 1 << 54 and min(k for k in W if k) > H)


def certificate(quick, check):
    power_tests(check)
    samples = {
        30: 475257550052592533669,
        39: 385130816283204214597183,
        125: 1384030507595043191062672273055708001936624464767,
    }
    data = [0] * (V + 1)
    for d in (0, 1):
        options = [suffixes(d, skip, check) for skip in range(8)]
        for n in samples if quick else range(30, V + 1):
            data[n] += row_sum(n, d, options, check)
    for n, expected in samples.items():
        check.check(f'combined octave {n}', data[n] == expected)
    if quick:
        return
    for title, b, q, expected, bound in (
        (
            'ordinary',
            F(1),
            2999,
            (371904474957408, 14061862514897, 39552328),
            385966377024633,
        ),
        (
            'power 51/52',
            F(1013419, 10**6),
            2907,
            (866400885245436, 128737262768963, 214974628097),
            995353122642496,
        ),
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
        check.check('geometric tail', r < 1)
        tail = (
            F(2 * A * 10**21, 2079441 * q)
            * b**6
            * r ** (V + 1)
            * F(r.denominator, r.denominator - r.numerator)
        )
        last = ceil(tail.numerator, tail.denominator)
        total = small + middle + last
        print(title, 'upper units 10^-15', small, middle, last, 'sum', total)
        check.check(
            f'{title} sum certificate',
            (small, middle, last) == expected and total == bound,
        )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    if args.quick:
        print(
            'Quick mode omits the large sieve and checks only octaves 30, 39, 125 of the two longer sums.'
        )
    controls(check)
    arithmetic(check)
    short_proof(check)
    if not args.quick:
        sieve(check)
    certificate(args.quick, check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
