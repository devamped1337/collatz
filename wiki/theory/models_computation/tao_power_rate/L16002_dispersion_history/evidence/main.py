"""Check the squared-slope peaks, controls and finite identities.

uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16002_dispersion_history/evidence/main.py
Use the repository environment from its root. Only shared tools and
standard-library integers and fractions are needed. Allow about half
a minute and 128 MiB for the cache alone. Quick mode stops the peak
certificate at 46 for the full row but keeps the truncated check at 85. Neither mode tests
the asymptotic onset or decides L526 or L529.
"""

from array import array
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, isqrt, prod

from tools import Checker, evidence_parser


def check(condition, message):
    if not condition:
        raise ValueError(message)


def native(x, a=3, c=1):
    z = a * x + c
    g = (z & -z).bit_length() - 1
    return z >> g, g


def shortcut(x):
    return (3 * x + 1) >> 1 if x % 2 else x >> 1


def trap(x, m):
    return m if x == m else shortcut(x)


def alpha(x):
    return Q(3 * x, 3 * x + 1)


def first_hits(n):
    # Cache a first arrival time, its total gap and one route bit.
    cache = array('I', [0]) * ((n + 1) // 2)
    hist = Counter()
    flag = 1 << 31
    for x in range(1, n + 1, 2):
        y = x
        t = g = bit = 0
        while y >= x and y != 1:
            if y == 53:
                bit = flag
            z = 3 * y + 1
            a = (z & -z).bit_length() - 1
            y = z >> a
            t += 1
            g += a
            if t >= 32768:
                raise RuntimeError('first descent cap')
        ref = cache[y >> 1]
        t += (ref >> 16) & 32767
        g += ref & 65535
        if t >= 32768 or g >= 65536:
            raise RuntimeError('arrival field overflow')
        code = bit | (ref & flag) | (t << 16) | g
        cache[x >> 1] = code
        hist[code] += 1
    h, route = Counter(), Counter()
    for u, c in hist.items():
        t, g = divmod(u & (flag - 1), 65536)
        value = Q(c * 9**t, 1 << (2 * g))
        h[t] += value
        if u & flag:
            route[t] += value
    check(sum(hist.values()) == (n + 1) // 2 and h[0] == 1, 'histogram')
    return h, route


def peak_extension(quick):
    n = 8191 if quick else (1 << 26) - 1
    last = 46 if quick else 105
    h, route = first_hits(n)
    tail = Q(1, 2 * n)
    costs = [Q(1)]
    u = 1
    for _ in range(max(h)):
        u += 2
        if u % 3 == 0:
            u += 2
        costs.append(costs[-1] * alpha(u) ** -2)
    check(
        native(53)[0] == 5 and native(5)[0] == 1 and native(35)[0] == 53,
        'branch to one',
    )
    root = 0
    gaps = []
    # (Floor at 1, ceiling for every rival, maximizing lag) in trillionths.
    examples = {
        83: (149269, 140009, 4),
        84: (126369, 111250, 3),
        85: (122096, 109161, 2),
        86: (135934, 114243, 1),
        105: (15516, 5666, 8),
    }
    for m in range(last + 1):
        root = Q(9, 16) * root + h[m]
        if m < 41:
            continue
        bounds = []
        for t in sorted(h):
            r = t - m
            if r <= 0:
                continue
            val = h[t] * costs[r]
            if r in (2, 3):
                factor = (alpha(5) * alpha(53)) ** -2
                if r == 3:
                    factor *= alpha(35) ** -2
                val = max((h[t] - route[t]) * costs[r], route[t] * factor)
            bounds.append((val, r))
        upper, lag = max(bounds)
        if m in examples:
            rounded = (root * 10**12 // 1, -(-upper * 10**12 // 1), lag)
            check(rounded == examples[m], f'outward rounding at {m}')
        gaps.append((root - upper, m))
        check(root > upper + tail, 'return comparison ' + str(m))
    check(len(gaps) == last - 40, 'depth coverage')
    if quick:
        return
    width, m = min(gaps)
    check(m == 83 and max(h) == 357 and width > Q(1, 108000000), 'margin')


def offset(x, y, g):
    return (1 << g) * y - 3 * x


def lap(name, edges, expected):
    clock = Q(1)
    for i, (x, y, g) in enumerate(edges):
        check(
            y == edges[(i + 1) % len(edges)][0] and g > 0, f'cycle continuity at {name}'
        )
        check(offset(x, y, g) == expected[i], 'edge control')
        check((alpha(x) == Q(3 * x, y * (1 << g))) == (expected[i] == 1), 'slope')
        clock *= alpha(x) ** 2
    check(0 < clock < 1, 'cycle mass')


def controls():
    lap('native', [(1, 1, 2)], [1])
    for a, c, start, gaps in (
        (3, -1, 1, (1,)),
        (3, -1, 5, (1, 2)),
        (3, -1, 17, (1, 1, 1, 2, 1, 1, 4)),
        (3, 5, 19, (1, 1, 3)),
        (3, 7, 5, (1, 3)),
        (5, 1, 1, (1, 4)),
        (5, 1, 13, (1, 1, 5)),
        (5, 1, 17, (1, 3, 3)),
        (3, 1, Q(1, 17), (2, 5)),
        (3, 1, Q(19, 5), (1, 1, 3)),
    ):
        x, steps, offsets = start, [], []
        for gap in gaps:
            if isinstance(start, Q):
                d = start.denominator
                z, g = native(x.numerator, 3, d)
                y = Q(z, d)
                check(
                    y.denominator == d > 1 and offset(x.numerator, z, g) == d,
                    'cleared rational edge',
                )
            else:
                y, g = native(x, a, c)
            check(gap == g, 'cycle duration')
            steps.append((x, y, g))
            offsets.append((a - 3) * x + c)
            x = y
        check(len(set(v for v, _, _ in steps)) == len(gaps), 'least period')
        lap(str(start), steps, offsets)
    x = 7
    for _ in range(512):
        y, g = native(x, 5, 1)
        check(offset(x, y, g) == 2 * x + 1 > 1, 'five prefix')
        x = y
    check(x.bit_length() == 161, 'prefix endpoint')
    check(native(445) == (167, 3), 'native 445')
    for first, g, a in zip((167, 83, 41), (3, 4, 5), (1, -7, -23), strict=True):
        x, path = first, [(445, first, g)]
        for _ in range(1, 17):
            y, gap = (125, 2) if x == 167 else native(x)
            path.append((x, y, gap))
            x = y
        check(sum(g for _, _, g in path) == 27, 'relaxed duration')
        residuals = [a] + [1] * (len(path) - 1)
        if first == 167:
            residuals[1] = -1
        lap(str(first), path, residuals)
    m = 10**12 + 3
    check(trap(m, m) == m != native(m)[0], 'trap')
    for x in (1, 2, 27, m - 1, m + 1):
        check(trap(x, m) == shortcut(x), 'off trap')
    lap('trap', [(m, m, 1)], [-m])
    for start, expected in ((27, 41), (445, 24), (m, 77)):
        x = start
        for _ in range(expected):
            check(x != 1, 'earlier arrival')
            x = native(x)[0]
        check(x == 1, 'native hit')


def ready(x, q, size):
    start, clock, changes = x, Q(1), 0
    for i in range(1, 65):
        v = shortcut(x)
        y = v if (v + 1) % size == 0 else v + q
        check(
            x >= 5 and x % 3 and y % 3 and (x + 1) % size == (y + 1) % size == 0,
            'unit readiness',
        )
        a = offset(x, y, 1)
        check(a in (1, 1 + 2 * q) and (native(x) == (y, 1)) == (a == 1), 'ready edit')
        changes += a != 1
        clock *= alpha(x) ** 2
        check(clock >= 1 - Q(8, 3 * start) > 0 and 3 * y >= 4 * x, 'chain survival')
        check((y - 1) << i >= (start - 1) * 3**i, 'fast speed')
        x = y
    check(changes, 'sample of edits')
    return changes


def chains():
    signed = sum(ready(x, -1, 2) for x in (5, 7, 11, 13, 17, 19, 191))
    edits = links = cases = 0
    for s, w, j in product(range(8), (3, 9, 15), (101, 103, 107, 109)):
        size, q = 2 << s, w << s
        x = size * j + 1
        x += 2 if x % 3 == 0 else 0
        u = x
        for _ in range(s + 1):
            if (u + 1) % size == 0:
                break
            u = shortcut(u)
        else:
            links += 1
            for k in range(size):
                u = shortcut(x) + q * k
                for _ in range(s):
                    u = shortcut(u)
                if (u + 1) % size == 0:
                    break
            else:
                raise RuntimeError('ready link')
        edits += ready(u, q, size)
        cases += 1
    check(links and cases == 96, 'positive links')
    check((signed, links, edits) == (238, 75, 2960), 'edit totals')
    for label in ('eighth', 'third', 'half', 'square-root', 'log'):
        start = 1009
        x, e, seen, clock, loss, hi = start, 0, {start}, Q(1), Q(0), Q(start)
        for i in range(1, 193):
            f = {
                'eighth': Q(i, 8),
                'third': Q(i, 3),
                'half': Q(i, 2),
                'square-root': Q(isqrt(i), 2),
                'log': None,
            }[label]
            if label == 'log':
                # Use log of a rational, represented by its positive argument.
                a, b = (i + 16) ** 2, 16**2
                power = 1
            else:
                a, b = 1 << f.numerator, 1
                power = f.denominator
            ratio = Q(b * 3 ** (power * i), a << (power * i))
            nxt = e + (ratio >= 1 << (power * (e + 1)))
            check(1 << (power * nxt) <= ratio < 1 << (power * (nxt + 1)), 'floor gap')
            g = 1 + nxt - e
            y = ((3 * x + 1) >> g) + 1
            while y in seen or not y % 2 or offset(x, y, g) % 3 != 1:
                y += 1
            c = offset(x, y, g)
            check(
                1 < c <= 1 + 24 * (i + 1)
                and y % 3
                and c % 6 == 1
                and native(x) != (y, g),
                'slow edit',
            )
            seen.add(y)
            scale = Q(3**i, 1 << (i + nxt))
            hi += Q(c << (i - 1 + e), 3**i)
            loss += Q(2, 3 * x)
            clock *= alpha(x) ** 2
            check(
                y == scale * hi and y >= scale * start and clock >= 1 - loss > 0,
                'slow trajectory',
            )
            check(Q(a, b) <= scale**power < Q(a << power, b), 'speed sandwich')
            e, x = nxt, y


def short_peaks():
    states = [(x, 0) for x in range(1, 8192, 2)]
    for m in range(1, 47):
        tab = Counter()
        for i, (x, steps) in enumerate(states):
            y, g = native(x)
            steps += g
            states[i] = y, steps
            tab[y] += Q(9**m, y * y << (2 * steps))
        (a, top), (_, other) = tab.most_common(2)
        check(
            a == (states[13][0] if 14 <= m <= 40 else 1)
            and a < 2 * 3**m
            and top - other > Q(1, 16382),
            'moving maximum',
        )
        if m in (17, 18, 40):
            check(a == {17: 445, 18: 167, 40: 5}[m], '27 itinerary')
    tab = Counter()
    for x in range(1, 32768, 2):
        y, duration = x, 0
        for _ in range(85):
            y, g = native(y)
            duration += g
        tab[y] += Q(9**85, y * y << (2 * duration))
    (a, top), (_, other) = tab.most_common(2)
    check(a == 53 and top > other, 'sample reversal')


def finite_rows():
    row = [Q(1)]
    for m in range(1, 6):
        d = len(row)
        n, period = 3 * d, 2 * d
        new = []
        for y in range(n):
            v, total = y, Q(0)
            for _ in range(period):
                v = 2 * v % n
                total *= 4
                if v % 3 == 1:
                    total += 9 * row[(v - 1) // 3]
            check(v == y, 'doubling period')
            new.append(total * Q(1, 4**period - 1))
        check(
            sum(new) == n and all(sum(new[j::d]) == 3 * row[j] for j in range(d)),
            'row projection',
        )
        row = new
        mass = {y: row[y % n] * Q(1, y * y) for y in range(1, 2 * n, 2)}
        arrivals, extra = Counter(), Counter()
        for x in range(1, 8192, 2):
            v, G, cost, clock = x, 0, Q(x), Q(1)
            for j in range(m):
                cost += Q(1 << G, 3 ** (j + 1))
                clock *= alpha(v)
                v, g = native(v)
                G += g
            check(cost * clock == x and cost == Q(v << G, n), 'action')
            check(v + 1 <= (x + 1) * Q(3, 2) ** (2 * m - G), 'run penalty')
            arrivals[v] += Q(1, cost * cost)
            if x < 1 << (G + 1) and G <= m + 6:
                check(v < 2 * n, 'first lift')
                extra[G - m] += 1
        for e in range(7):
            check(extra[e] == comb(m + e - 1, e), 'excess count')
        check(
            0 <= sum(mass.values()) - sum(arrivals[y] for y in mass) <= Q(1, 16382),
            'total first period error',
        )
        check(all(arrivals[y] <= mass[y] for y in mass), 'individual lower bounds')
        for threshold in (1, 3, 7, 13, 29, 61, 127):
            exact = sum(v for y, v in mass.items() if y >= threshold)
            partial = sum(v for y, v in arrivals.items() if threshold <= y < 2 * n)
            check(partial <= exact <= partial + Q(1, 16382), 'tail enclosure')
            for cap in (4, 32, 256):
                tilt = sum(p * min(y, cap) for y, p in mass.items())
                check(
                    min(cap, threshold) * exact
                    <= tilt
                    <= threshold * sum(mass.values()) + cap * exact,
                    'pressure split',
                )


def rates():
    count = 0
    for m in range(1, 65):
        for e in range(0, 2 * m + 1):
            exact = Q(3**m * comb(m + e - 1, e), 4 ** (m + e))
            if e:
                z = Q(4 * e, m + e)
                bound = Q(3, 4 - z) ** m * z ** (-e)
                check(z * Q(m, 4 - z) == e, 'stationary tilt')
            else:
                bound = Q(3, 4) ** m
            check(bound * Q(m, (m + e) * (m + e + 1)) <= exact <= bound <= 1, 'rate')
            count += 1
    check(
        3**3 < 2**5 and Q(5, 2) ** 5 < 2**5 * Q(3, 2) ** 3 and 3**2 > 2**3,
        'clock and speed bases',
    )
    check(count == 4224, 'rate coverage')


def rank(mat):
    a = [list(map(Q, row)) for row in mat]
    k = 0
    for j in range(len(a[0])):
        i = next((row for row in range(k, len(a)) if a[row][j]), None)
        if i is None:
            continue
        a[k], a[i] = a[i], a[k]
        for row in range(k + 1, len(a)):
            if a[row][j]:
                c = a[row][j] * Q(1, a[k][j])
                a[row] = [x - c * y for x, y in zip(a[row], a[k], strict=True)]
        k += 1
    return k


def algebra():
    for dims in ((2,), (3,), (1, 2), (2, 2), (1, 1, 1)):
        n = len(dims) + 1
        rows = list(product(*(range(n * d) for d in dims)))
        cols = list(product(range(1, n + 1), *(range((n - 1) * d) for d in dims)))
        matrix = []
        for row in rows:
            line = []
            for i, *powers in cols:
                term = 1
                for d, j, k in zip(dims, row, powers, strict=True):
                    e = j - k
                    term *= comb(d, e) * (-i) ** (d - e) if 0 <= e <= d else 0
                line.append(term)
            matrix.append(line)
        check(rank(matrix) == len(rows), 'elimination matrix')
    # In two variables the determinant for z^a and w^b has order a*b.
    for a, b in product(range(1, 8), repeat=2):
        for z in (2, 3):
            mat = [
                [z**a * int(i == j) for j in range(b)]
                + [int(i == b + j) for j in range(b)]
                for i in range(2 * b)
            ]
            check(prod(r[i] for i, r in enumerate(mat)) == z ** (a * b), 'jet product')
    for h in range(2, 34):
        u = 1 << (32 * h)
        check(257**h < 1 << (16 * h) and 64 * h < 1 << (16 * h), 'discard scales')
        check(2**h * 64 * h * h < u and (100 * h * h) ** 4 < u, 'compound bounds')
        check(u**3 > 384 * (100 * h * h) ** 2 * u**2, 'monomial variance')
        check(8 * u**3 * 32 * h < u**5, 'degree separation')


def pieces():
    count = 0
    for words in (('10', '1', '0'), ('011', '10', '1'), ('1', '110', '00', '1')):
        for reps in product((2, 3, 5), repeat=len(words)):
            blocks = [word * r for word, r in zip(words, reps, strict=True)]
            seq = ''.join(blocks)
            x = 0
            for i, bit in enumerate(seq):
                y = x
                for _ in range(i):
                    y = shortcut(y)
                if y % 2 != int(bit):
                    x += 1 << i
            y = x + (1 << (2 * len(seq)))
            j = t = 0
            prev = None
            for word, block in zip(words, blocks, strict=True):
                a = 0
                for i, bit in enumerate(word):
                    if int(bit):
                        a = 3 * a + (1 << i)
                c = Q(a, 3 ** word.count('1') - (1 << len(word)))
                val = Q(1 << t, 3**j) * (y + c)
                if prev is not None:
                    check(val - prev == Q(1 << t, 3**j) * (c - old) != 0, 'difference')
                for bit in block:
                    check(y % 2 == int(bit), 'parity')
                    y = shortcut(y)
                    t += 1
                    j += int(bit)
                check(val == Q(1 << t, 3**j) * (y + c) != 0, 'shift')
                prev, old = val, c
            count += 1
    check(count == 135, 'product coverage')


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    peak_scope = '41 to 46 through 8191' if args.quick else '41 to 105 through 67108863'
    for name, test in (
        (
            'Native and edited laps, rational lifts, prefix from 7 and first hits',
            controls,
        ),
        ('Signed, positive and slower edited trajectories', chains),
        (
            'Projection, actions, first lifts and pressure through depth five',
            finite_rows,
        ),
        ('Exact excess bounds through depth 64', rates),
        ('Sample matrix ranks, jet orders and scale inequalities', algebra),
        ('Affine products on 135 periodic concatenations', pieces),
        ('Direct peaks at 1 to 46 and the truncated reversal at 85', short_peaks),
        (
            f'First arrivals and rival separation at depths {peak_scope}',
            lambda: peak_extension(args.quick),
        ),
    ):
        try:
            test()
        except ValueError as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
