"""Check the finite inverse comparisons for positive odd sources.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15341_shortest_paths_and_normalized_cost/evidence/main.py

Use repository tools and exact Python integers and fractions. Both modes
take a few seconds. The quick mode omits the padded witness checks. The
induction on rows and the transfer to arbitrary depths are in the proof.
"""

from fractions import Fraction
from itertools import accumulate
from math import floor, gcd

from tools import Checker, evidence_parser


def bounds(a, b, strict, last, period=0, excess=None):
    """Compute the label cap, discounted sum and weight through the last row."""

    def cap(i):
        value = (a * i - int(strict and i > 0)) // b
        if (a, b) == (23, 16) and i == 7:
            value = 9
        return value if excess is None else min(value, i + excess)

    f = [cap(i) for i in range(last + 1)]
    upper = [Fraction(0)] * (last + 1)
    weight = [Fraction(1)] * (last + 1)
    if period:
        shift = cap(last + period) - cap(last)
        block = sum((1 << cap(last + j)) * 3 ** (period - j - 1) for j in range(period))
        upper[last] = Fraction(block, 3**period - (1 << shift))
    else:
        weight[last] = Fraction(0)
    for i in reversed(range(last)):
        upper[i] = (upper[i + 1] + (1 << f[i])) / 3
        weight[i] = (2 * weight[i + 1] + 1) / 3
    if any(y <= x for x, y in zip(f, f[1:], strict=False)):
        raise ValueError('inconsistent label caps')
    return f, upper, weight


def entries(i, high, sieve):
    """All first nonnegative rival labels allowed by the negative orbit."""
    low = 3**i - 2**i + 1
    for p in range(i, len(high)):
        if high[p] < low:
            break
        for q in range(len(high)):
            step = 2 << min(p, q)
            first = low + ((1 << p) - (1 << q) - low) % step
            for d in range(first, high[p] + 1, step):
                if sieve and p == i and (d - 2 ** (i - 1)) % 3 == 0:
                    continue
                for z in (1, 2):
                    yield p, q, d, z


def successors(previous, high, old_cap):
    """Advance the difference before increasing either label."""
    for r, s, old, z in previous:
        d = 3 * old + (1 << r) - (1 << s)
        for q in range(s + 1, len(high)):
            if -d > high[q]:
                break
            residue = (3 * z + 1) * pow(2, s - q, 9) % 9
            if q > old_cap + 1 and residue in (2, 8):
                continue
            trit = residue % 3
            for p in range(r + 1, len(high)):
                if d > high[p]:
                    break
                if (d - (1 << p) + (1 << q)) % (2 << min(p, q)) == 0:
                    yield p, q, d, trit


def first_contact(data, rigid, sieve=True, two_steps=True):
    """Return the first possible meeting, keeping every permitted new entry."""
    f, upper, weight = data
    if upper[0] - weight[0] >= 2:
        raise ValueError('equal-duration entrants need a separate check')
    rows = [set()]
    for i in range(1, len(f)):
        high = [floor(upper[i] - weight[i] * (1 << p)) for p in range(f[i] + 1)]
        row = set(entries(i, high, sieve))
        row.update(successors(rows[-1], high, f[i - 1]))
        if rigid and i == 4:
            for z in (1, 2):
                row.discard((4, 4, 64, z))
        if rigid and two_steps and i == 8:
            for z in (1, 2):
                row.discard((8, 11, 6400, z))
        if any(d == 0 for _, _, d, _ in row):
            return i, rows
        rows.append(row)
    return None, rows


def compare(check):
    """Four empty final rows and three exact repeats."""
    cases = [
        (10, 7, True, 18, 7, None, 0),
        (10, 7, False, 28, 0, None, 0),
        (23, 16, True, 29, 16, None, 0),
        (23, 16, False, 35, 0, None, 0),
        (10, 7, False, 39, 1, 11, 23),
        (23, 16, False, 39, 1, 14, 9),
        (16, 11, False, 32, 11, None, 17),
    ]
    for a, b, strict, last, period, excess, end_size in cases:
        label = f'{a}/{b}, last row {last}'
        data = bounds(a, b, strict, last, period, excess)
        f, upper, weight = data
        contact, rows = first_contact(data, rigid=(a == 16))
        if not check.check(label + ' has no contact', contact is None, str(contact)):
            continue
        sizes = list(map(len, rows))
        print(label, 'peak', max(sizes), 'last', sizes[-1])
        check.check(label + ' final size', sizes[-1] == end_size)
        start = last - period if end_size else last
        check.check(
            label + ' excludes new entries',
            3**start + 1 - (1 - weight[start]) * 2**start > upper[start],
        )
        if end_size:
            shift = f[last] - f[start]
            check.check(
                label + ' exact scaled repeat',
                upper[last] == (1 << shift) * upper[start]
                and rows[last]
                == {
                    (p + shift, q + shift, d << shift, z) for p, q, d, z in rows[start]
                },
            )
        if a == 16:
            check.check(
                'two-step obstruction',
                ((-95) * pow(2, -11, 27)) % 27 == 17 and f[6] == 8,
            )
            check.check(
                'dropping the two-step test admits a spurious contact at 30',
                first_contact(data, rigid=True, two_steps=False)[0] == 30,
            )
            check.check(
                'dropping the entry congruence admits a spurious contact at 21',
                first_contact(data, rigid=True, sieve=False)[0] == 21,
            )
    check.check(
        'strict 10/7 initial bound',
        bounds(10, 7, True, 18, 7)[1][0] == Fraction(8185, 3489),
    )
    check.check(
        'strict phase caps through five',
        bounds(3, 2, True, 5, 2)[1] == [Fraction(11, 3), 10, 28, 80, 224, 640],
    )


def path(x, depth):
    sites, durations = [x], [0]
    for _ in range(depth):
        value = 3 * x + 1
        g = (value & -value).bit_length() - 1
        x = value >> g
        sites.append(x)
        durations.append(durations[-1] + g)
    return sites, durations


def parents(layer, budget):
    return [
        (((z << g) - 1) // 3, used + g - 1)
        for z, used in layer
        if z % 3
        for g in range(3 - z % 3, budget - used + 2, 2)
    ]


def unmatched_length(budget, limit):
    """Reverse from minus one, excluding its loop on the first edge."""
    layer = [(-1, 0)]
    for i in range(limit + 1):
        layer = parents(layer, budget)
        if i == 0:
            layer = [pair for pair in layer if pair[0] != -1]
        if not layer:
            return i
    raise ValueError('exceptional branch exceeds check length')


def inverse(y, n, budget):
    """Return the full layer within budget and the two suffix tests."""
    layer = [(y, 0)]
    tests = []
    for i in reversed(range(n + 1)):
        if i:
            # If no source is within budget, this index cannot attain
            # the asserted maximum slope, which is above one.
            least = [
                min(
                    (e for x, e in layer if not restricted or x % 3), default=budget + 1
                )
                for restricted in (False, True)
            ]
            tests.append([Fraction(i + budget - e, i) for e in least])
            layer = parents(layer, budget)
    return sorted(layer), list(reversed(tests))


def cost_minimal(y, n, v, h):
    """Check all odd starts by a pruned inverse search for a strict improvement."""
    scale = 1 << h
    stack = [(y, n, scale * y - v * 3**n)]
    while stack:
        x, k, margin = stack.pop()
        if k == 0:
            if margin < 0:
                return False
        elif x % 3:
            if margin <= 0:
                return False
            g = 3 - x % 3
            # A larger gap increases the child margin. Once the lower
            # bound on cost reaches the proposed cost, stop this list.
            while (margin << g) * 2 ** (k - 1) < scale * (3**k - 2**k):
                parent = ((x << g) - 1) // 3
                stack.append((parent, k - 1, ((margin << g) - scale) // 3))
                g += 2
    return True


def witness(check, base, extra, v, y, length, slope, quick):
    """Check the displayed base example and its extension at the cutoff."""
    phase = base == 35
    budget = 20 if phase else extra
    check.check(
        f'branch length at budget {budget}', unmatched_length(budget, length) == length
    )
    for t in [0] if quick else [0, length]:
        n = base + t
        label = f'base {base} with {t} added returns'
        h = base + extra
        a = (-(y + 1) // 2 * pow(3 ** (base + 1), -1, 2**t)) % 2**t
        lifted = y + 2 * 3 ** (base + 1) * a
        target = 3**t * ((lifted + 1) >> t) - 1
        start = v + (3 * a << (h + 1))
        sites, times = path(start, n)
        check.check(
            label + ' forward path',
            start % 3 != 0
            and sites[base] == lifted
            and sites[-1] == target
            and times[base:] == list(range(h, h + t + 1)),
        )
        layer, tests = inverse(target, n, extra)
        expected = [(start, extra)]
        if phase:
            expected.append((start + 2, extra))
        check.check(
            label + ' complete shortest list',
            layer == expected and all(x % 3 for x, _ in layer),
        )
        if phase:
            check.check(
                label + ' all suffix costs',
                times[base] - times[base - 1] == 1
                and all(
                    cost_minimal(target, n - i, sites[i], times[n] - times[i])
                    for i in range(n + 1)
                ),
            )
            check.check(
                label + ' larger source loses',
                not cost_minimal(target, n, start + 2, h + t),
            )
            check.check(
                label + ' phase slope',
                max(Fraction(times[i], i) for i in range(1, n + 1)) == slope,
            )
        else:
            check.check(
                label + ' both duration slopes',
                [max(r) for r in zip(*tests, strict=True)] == [slope, slope]
                and (base != 36 or max(tests[6]) * 7 <= 9),
            )
            rival = 4 * start - 1
            z, dt = path(rival, n)
            check.check(
                label + ' strictly cheaper unit',
                rival % 3 != 0
                and z[-1] == target
                and dt[-1] == h + t + 2
                and rival < 4 * start,
            )
            check.check(
                label + ' loss detected by cost search',
                not cost_minimal(target, n, start, h + t),
            )


def check_backward(check):
    """Exhaust integer candidates for the cost winner bounds."""
    limits = [
        0,
        10,
        28,
        80,
        240,
        704,
        2048,
        6144,
        18432,
        53248,
        155648,
        450560,
        1310720,
    ]
    candidates = []
    ok = True
    for i in range(1, 12):
        modulus = 1 << (i + 2)
        lower = limits[i]
        cap = 1 << (3 * i // 2)
        loss = 3 * lower - limits[i + 1]
        ok &= loss >= 0 and lower >= cap
        threshold = 3 * gcd(modulus, lower) + loss + int(i == 11)
        for j in range(3 * i // 2 + 1):
            b = 1 << j
            if b >= threshold:
                stop = (limits[i + 1] + b - int(i == 11)) // 3
                for e in range(lower + 1, stop + 1):
                    if (e + b) % min(modulus, 2 * b) == 0:
                        candidates.append((i, b, e))
    check.check('backward grid and strict last bound', ok and limits[12] == 5 * 2**18)
    check.check(
        'two exceptional transitions',
        candidates == [(4, 64, 256), (10, 32768, 159744)],
        str(candidates),
    )
    check.check(
        'exceptional parity, next lower bounds and last contradiction',
        all((b + e) % (2 << (i + 2)) == 1 << (i + 2) for i, b, e in candidates)
        and [3 * e - b + (1 << (i + 2)) for i, b, e in candidates] == [768, limits[11]]
        and 3 * limits[11] - limits[12] == 40960
        and limits[11] % 16384 != 0,
    )


def boundary_row(p, cap):
    """Reject a last cap violation by propagating its signed difference."""
    row = set()
    for i, start in enumerate(p):
        scale = 1 << start
        bound = 11 << (16 * i // 11)
        row = {(q, d) for q, d in row if scale + d <= bound and (1 << q) - d <= bound}
        if i in (len(p) - 1, len(p) - 25):
            yield {(q - start, Fraction(d, scale)) for q, d in row}
        if i == len(p) - 1:
            break
        if cap[i + 1] == cap[i] + 2:
            radius = (12 << (16 * i // 11)) // scale
            row.update(
                (cap[i] + 1, k * scale) for k in range(-radius, radius + 1) if k % 2
            )
        following = set()
        for q, d in row:
            e = 3 * d + scale - (1 << q)
            for s in range(q + 1, cap[i + 1] + 1):
                rank = p[i + 1]
                if (e - (1 << rank) + (1 << s)) % (2 << min(rank, s)) == 0:
                    following.add((s, e))
        row = following


def family(check):
    """Verify the two forward words and the scaled violation sets."""
    words = [
        ('1111111111112114111', '21112114111', '211411122111211211211513'),
        ('2121212122121212121', '12121212121', '212121121212112112122121'),
    ]
    periodic_bound = bounds(16, 11, False, 11, 11)
    high = periodic_bound[1]
    check.check(
        'common radius over one period',
        all(2 * high[i] <= (11 << (16 * i // 11)) for i in range(11)),
    )
    boundaries = []
    for t in range(5):
        n = 43 + 11 * t
        cut = n - 19
        p, q = [
            list(accumulate(map(int, pre + loop * t + end), initial=offset))
            for (pre, loop, end), offset in zip(words, [0, -2], strict=True)
        ]
        gap = Fraction(3, 4)
        cap = [16 * i // 11 + int(i in (cut, cut + 11)) for i in range(n + 1)]
        ok = len(p) == len(q) == n + 1 and p[-1] == q[-1] == 62 + 16 * t
        for i in range(n):
            if i % 11 == 19 % 11 and 19 <= i <= n - 24:
                ok &= (p[i], q[i], gap / 2 ** p[i]) == (
                    23 + 16 * ((i - 19) // 11),
                    p[i] + 4,
                    57,
                )
            gap = 3 * gap + (1 << p[i]) - Fraction(2) ** q[i]
        ok &= gap == 0 and 11 * q[cut] == 16 * cut + 1
        ok &= all(
            max(p[i], q[i]) <= cap[i] == (16 * cut + 1) * i // (11 * cut)
            for i in range(n + 1)
        )
        check.check(f'word labels, differences and exact slope at {n}', ok)
        boundary, final = boundary_row(p, cap)
        boundaries.append(boundary)
        check.check(f'no cap violation at {n}', (0, 0) not in final)
        if not t:
            v = 2284801737147981823
            target = 162630778924910823437
            sites, durations = path(v, n)
            rival, costs = path(4 * v - 3, n)
            check.check(
                'base example and first ten gaps of excluded rival',
                sites[-1] == rival[-1] == target
                and durations == p
                and costs == [j + 2 for j in q]
                and v % 2**17 == 40959
                and p[16] == 20
                and path(4 * v - 1, 10)[1][-1] == 18,
            )
    check.check(
        'normalized boundary sets repeat',
        list(map(len, boundaries)) == [35, 32, 36, 32, 32]
        and boundaries[3] == boundaries[4],
        str(list(map(len, boundaries))),
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    if args.quick:
        print('Quick run omits witnesses with appended returns.')
    compare(check)
    check_backward(check)
    family(check)
    witness(check, 29, 12, 742961212415, 23187434806271, 9, Fraction(10, 7), args.quick)
    witness(
        check,
        36,
        15,
        2411832170102783,
        160761657305895563,
        13,
        Fraction(23, 16),
        args.quick,
    )
    witness(
        check,
        35,
        17,
        11061159259531943,
        122881013884355195,
        19,
        Fraction(3, 2),
        args.quick,
    )
    check.check(
        'offset tail at 20',
        Fraction(2, 3) + Fraction(3, 2) ** 35 / 2**21 < Fraction(3, 2),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
