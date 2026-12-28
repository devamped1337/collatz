"""Check the finite spread and height estimates of L16191.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L16191_spread_from_eight_sums/evidence/main.py

Allow a minute for the full integer and rational checks using the local
ceiling_words helper and scripts/collatz_controls.py. Cover all controls,
edited paths, descent below 2^27, the excess budget, the integral bound,
5987 binary bands and eight-term sums through eight odd departures.
Use --quick for descent below 2^21, 51 bands and five odd departures.
The analytic reductions and the limiting estimates require the proof.
"""

from __future__ import annotations

import sys
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb, gcd
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent.joinpath('util')))
from ceiling_words import (
    ceil,
    check,
    green_products,
    labels,
    necklaces,
    phase_checks,
    rot,
)


root = next(
    p
    for p in Path(__file__).resolve().parents
    if p.joinpath('tools', '__init__.py').is_file()
)
sys.path.insert(0, str(root.joinpath('scripts')))
import collatz_controls as oracle

step = oracle.syracuse_step
shortcut = oracle.shortcut_step


def block(g, c, a=3):
    n = s = 0
    check(len(g) == len(c), 'offset count')
    for h, t in zip(g, c):
        n = a * n + (t << s)
        s += h
    return n


def solve(g, c=None, a=3):
    if c is None:
        c = (1,) * len(g)
    d = (1 << sum(g)) - a ** len(g)
    x = F(block(g, c, a), d)
    z = [x.numerator]
    q = x.denominator
    for h, t in zip(g, c):
        y = a * z[-1] + t * q
        check(y % (2 << h) == 1 << h, 'exact clock')
        z.append(y >> h)
    check(z.pop() == z[0] and gcd(q, 2 * a) == 1, 'closed')
    return d, q, z


def windows(g, c, a=3):
    d, q, z = solve(g, c, a)
    for i, y in enumerate(z):
        v, t = rot(g, i), rot(c, i)
        n = block(v, t, a)
        check(y * d == q * n and gcd(y, q) == 1, 'rotated return')
        for b in (2, a):
            r, m = 0, 1
            for _ in range(12):
                digit = ((n - d * r) // m) * pow(d, -1, b) % b
                r += digit * m
                m *= b
                check((q * r - y) % m == 0 and (d * r - n) % m == 0, 'simple lift')
        for j in range(1, len(g) + 1):
            v2, va = 1 << (sum(v[:j]) + 1), a**j
            left = block(v[:j], t[:j], a)
            right = block(v[-j:], t[-j:], a)
            check((a**j * y + left * q) % v2 == v2 // 2, 'outgoing bits')
            check(((y << sum(v[-j:])) - right * q) % va == 0, 'incoming digits')
    return d, q, z


def gate(label, start, g, c, a, expect):
    p = len(g)
    _, q0, z0 = windows(g, c, a)
    d, q, _ = windows(g, [1] * p)
    check(F(z0[0], q0) == start and len(set(z0)) == p, 'control return')
    check(q == expect, 'native denominator')
    defects = [(a - 3) * v + (t - 1) * q0 for v, t in zip(z0, c)]
    for i, y in enumerate(z0):
        r = rot(g, i)
        check((z0[(i + 1) % p] << g[i]) - 3 * y - q0 == defects[i], 'edge')
        check(d * y - q0 * block(r, [1] * p) == block(r, rot(defects, i)), 'winding')
    check((not any(defects)) == (a == 3 and all(t == 1 for t in c)), 'edge source')
    accepted = d > 0 and q == q0 == 1 and not any(defects)
    check(accepted == (label == 'native'), 'false positive')
    if d > 0:
        w = bits(g)
        D, grid, marks, h, primitive = labels(w)
        eight_test(w, h, marks, grid)
        green_products(w, marks, grid)
        if primitive:
            phase_checks(w, D, grid, marks, h)
    return int(accepted)


def paths():
    paths_seen = links = edits = 0
    for s, w, start in product(range(9), (3, 9, 15, 75), (5, 7, 11, 13, 17, 23)):
        mod, ready = w << s, 2 << s
        x = start
        if (x + 1) % ready:
            good = []
            for k in range(ready):
                y = shortcut(x) + k * mod
                for _ in range(s):
                    y = shortcut(y)
                if (y + 1) % ready == 0:
                    good.append(y)
            check(len(good) == 1 and good[0] % 3, 'ready link')
            x = good[0]
            links += 1
        anchor, cs = x, []
        for _ in range(32):
            y = shortcut(x)
            if (y + 1) % ready:
                y += mod
            c = 2 * y - 3 * x
            check(
                c in (1, 1 + 2 * mod)
                and (y + 1) % ready == 0
                and y % 3
                and 2 * y >= 3 * x,
                'congruent chain',
            )
            edits += int(c != 1)
            cs.append(c)
            x = y
        check(
            (x << 32) - 3**32 * anchor
            == block([1] * 32, cs)
            > block([1] * 32, [1] * 32),
            'congruent open defect',
        )
        open_gate(anchor, x, [1] * 32, cs, 3)
        paths_seen += 1
    x, cs = 5, []
    for _ in range(128):
        y = shortcut(x)
        if y % 2 == 0:
            y -= 1
        cs.append(2 * y - 3 * x)
        check(y % 3 and y % 2 and 3 * y >= 4 * x, 'signed chain')
        x = y
    check(
        set(cs) == {-1, 1}
        and (x << 128) - 3**128 * 5
        == block([1] * 128, cs)
        < block([1] * 128, [1] * 128)
        and paths_seen == 216,
        'signed open defect',
    )
    check((links, edits, cs.count(-1)) == (172, 3261, 62), 'edit totals')
    open_gate(5, x, [1] * 128, cs, 3)
    return paths_seen, links, edits, cs.count(-1)


def open_gate(start, end, g, offsets, a):
    check(
        (end << sum(g)) - a ** len(g) * start == block(g, offsets, a), 'open edge law'
    )
    x, defects = start, []
    for h, t in zip(g, offsets):
        defects.append((a - 3) * x + t - 1)
        check((a * x + t) % (2 << h) == 1 << h, 'open clock')
        x = (a * x + t) >> h
    check(x == end != start and any(defects), 'open exclusion')
    check(
        (end << sum(g)) - 3 ** len(g) * start - block(g, [1] * len(g))
        == block(g, defects),
        'open native defect',
    )


def controls():
    oracle.verify_oracle()
    first, last = oracle.L526_CONTROLS, oracle.L529_CONTROLS
    five = last['5x+1_cycles_and_escape_candidate']
    results = []
    rows = [(3, 1, 1, 1, 1)]
    rows.extend(
        (3, -1, r['start'], r['expected_period'], 1) for r in first['3x-1_cycles']
    )
    rows.extend(
        (3, 5, x, p, 5) for x, p in ((1, 1), (19, 3), (23, 3), (187, 17), (347, 17))
    )
    rows.extend(((3, 7, 5, 2, 7), (3, 7, 7, 1, 1)))
    rows.extend(
        (5, 1, r['start'], r['expected_period'], q)
        for r, q in zip(five['cycles'], (23, 101, 101))
    )
    for a, c, start, p, q in rows:
        x, g = start, []
        for _ in range(p):
            x, h = step(x, a, c)
            g.append(h)
        check(x == start, 'orbit')
        label = 'native' if (a, c) == (3, 1) else f'{a}x{c:+d} at {start}'
        results.append(gate(label, start, g, [c] * p, a, q))
    for t in first['Q_gt_1_cycles']:
        x = t['start']
        results.append(
            gate(
                f'rational {x}',
                x,
                t['expected_gaps'],
                [1] * t['expected_period'],
                3,
                x.denominator,
            )
        )
    x = five['empirical_escape_start']
    g = []
    for _ in range(512):
        x, h = step(x, 5)
        g.append(h)
    open_gate(7, x, g, [1] * 512, 5)
    x_bits = x.bit_length()
    check(x_bits > 60, 'finite prefix')
    loop = last['445_positive_gap_scc']
    for h, x in enumerate(loop['relaxed_successors'], 3):
        g, c = [h], [(x << h) - 3 * 445]
        for _ in range(16):
            y, v = (125, 2) if x == 167 else step(x)
            g.append(v)
            c.append((y << v) - 3 * x)
            x = y
        check(
            x == 445
            and len(g) == loop['loop_odd_steps']
            and sum(g) - len(g) == loop['loop_delta_E'],
            'relaxed loop',
        )
        results.append(gate(f'445 gap {h}', 445, g, c, 3, 5077565))
    m = last['one_point_tampered_T_M']['example_M']
    trap = oracle.tampered_step
    check(trap(m) == m != shortcut(m) and trap(27) == shortcut(27), 'tampered')
    results.append(gate('trap', m, [1], [-m], 3, 1))
    return len(results), sum(results), x_bits


FLOOR = 1 << 27


def descent(quick):
    base = 1 << 16
    for x in range(3, base, 2):
        y = x
        for _ in range(1000):
            y = shortcut(y)
            if y < x:
                break
        check(y < x, 'small descent')
    live = [(1, 0, 0)]
    table = [(1, 0)]
    for t in range(1, 21):
        if t <= 14:
            table = [
                (3 * a, (3 * z + 1) >> 1) if z % 2 else (a, z >> 1)
                for h in (0, 1)
                for a, v in table
                for z in (v + h * a,)
            ]
        for j in range(t + 1):
            if 3**j < 1 << t:
                check((3 * base + 1) ** j < base**j << t, 'ratio descent')
        nxt = []
        for h in (0, 1):
            for a, b, v in live:
                z = v + h * a
                c, d = (3 * a, (3 * z + 1) >> 1) if z % 2 else (a, z >> 1)
                if c > 1 << t:
                    nxt.append((c, b + (h << (t - 1)), d))
        live = nxt
    count = longest = 0
    for a, b, v in live:
        for u in range(2 if quick else FLOOR >> 20):
            x = b + (u << 20)
            if x < base:
                continue
            y = v + a * u
            jumps = 0
            while y >= x:
                c, d = table[y & 16383]
                y = d + c * (y >> 14)
                jumps += 1
                if jumps > 128:
                    raise RuntimeError('descent fuel')
            count += 1
            longest = max(longest, jumps)
    check(len(live) == 27328 and count > 0 and longest <= 26, 'descent census')
    return count, longest


def short_proof():
    floor = 9 << 15
    check(F(1, 1) + F(1, 3 * floor) < F(1001, 1000), 'floor')
    check((3 * floor + 1) ** 401 * 1000 < (3 * floor) ** 401 * 1001, 'short drift')
    check(45 - 12 * (F(4, 3) + F(1, floor)) > F(2899, 100), 'short net')
    check(1732052**2 * floor > (3 * floor + 1) * 10**12, 'root three')
    check(1414213**2 < 2 * 10**12 and 2732052 * 1000 < 2 * 1414213 * 966, 'root tilt')
    # Pair weights 1/9+1/10 and 1/12+1/14 in units of 1/1260.
    check(
        1260 * (F(1, 9) + F(1, 10)) == 266 and 1260 * (F(1, 12) + F(1, 14)) == 195,
        'pairs',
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
    # Six possible unit positions per prefix, each above the octave floor.
    tail = 90 * factor * F(966, 1000) ** 401 * F(1000, 34)
    last = ceil(tail.numerator * 10**12, tail.denominator)
    check(
        (total, last) == (961919560568, 41533303) and total + last < 10**12,
        'short ceiling',
    )
    return total + last


def lcm_certificate():
    # Egyptian fraction proof.
    m = 1806
    divisors = (2, 3, 7, 43, m)
    check(sum(m // d for d in divisors) == m, 'Egyptian identity')
    c = 3
    for d in divisors:
        c *= d ** (m // d)
    check(c * 101**m < 300**m and 10000**4 * 100**10000 < 101**10000, 'lcm tail')
    acc = bound = 1
    for n in range(1, 10001):
        acc = acc * n // gcd(acc, n)
        bound *= 3
        check(acc < bound, 'lcm')
    check(c**1000 < 1 << (1563 * m), 'improved lcm base')
    check(4 * 1000 * 10 < 2 * 4096 * 6, 'polynomial tail derivative')
    return n


def integral():
    # The small symmetric profile, with explicit clearing.
    todo = [(F(0), F(49), 0)]
    leaves = depth = 0
    while todo:
        left, r, k = todo.pop()
        upper = r * max(abs(left - 25), abs(r - 25)) * (49 - left) * (1225 - r) ** -2
        if upper**100 * 2**797 < 1:
            leaves += 1
            depth = max(depth, k)
        else:
            check(k < 24, 'profile mesh')
            t = (left + r) * F(1, 2)
            todo.extend([(left, t, k + 1), (t, r, k + 1)])
    v = F(2591, 10000)
    t = 1225 * (1 + v) ** 2 * (1 - v) ** -2
    check(
        1225 < t < 3700 and t * (t - 25) * (t - 49) * (1225 - t) ** -2 < 8192,
        'series majorant',
    )
    check(70 < 128 and 7 + 50 + 3 * F(1565, 1000) < 62, 'clearing')
    check(
        F(1713, 384) < F(447, 100) and 69 + F(1713, 50) + 66 * F(1713, 384) < 400,
        'effective constants',
    )
    for prime, power, valuation, need in (
        (2, 3, 1, 7),
        (3, 1, 0, 2),
        (5, 1, 1, 4),
        (7, 1, 1, 4),
    ):
        content = sum(
            root % prime**d == 0
            for root in (35, 35, 30, 40, 28, 42)
            for d in range(1, power + 1)
        )
        check(
            content == need and need >= 2 * (power + valuation) - (prime == 2),
            'endpoint content',
        )
    check(all(840 % d == 0 for d in (35, 40, 42, 30, 28)), 'endpoint distances')
    return leaves, depth


BITS = 12288
UNIT = 1 << BITS


def logs(q):
    # Unit-scaled lower and upper bounds for ln((q+1)/(q-1)).
    power = q
    lo = 0
    for j in range(1, BITS, 2):
        lo += (UNIT << 1) // (j * power)
        power *= q * q
    check(2 * UNIT * q * q < (BITS + 1) * (q * q - 1) * power, 'series tail')
    return lo, lo + BITS // 2 + 1


def cf_table(two, three):
    u, U = two
    v, V = three
    check(693147 * UNIT < u * 10**6 < U * 10**6 < 693148 * UNIT, 'ln two')
    check(158496 * U < 100000 * v and 100000 * V < 158497 * u, 'slope')
    check(
        1054 * U < 665 * v
        and 14936 * (FLOOR * 3 * V + UNIT) < 23673 * u * 3 * FLOOR
        and 23673 * 665 - 1054 * 14936 == 1,
        'reduced direction',
    )
    left, right = (v, U), (V, u)
    a, b, c, d = 0, 1, 1, 0
    cf = []
    while d < 1 << 6000:
        lo, lr = divmod(*left)
        hi, hr = divmod(*right)
        check(lo == hi and lr and hr, 'common continued fraction')
        left, right = (right[1], hr), (left[1], lr)
        a, b, c, d = c, d, a + lo * c, b + lo * d
        check(abs(a * d - b * c) == 1, 'unimodularity')
        gap = max(c * u - d * V, d * v - c * U)
        check(gap > 0, 'error enclosure')
        cf.append((c, d, gap, lo))
    check(len(cf) == 3520 and d.bit_length() == 6002, 'column census')
    return cf


def entropy_scale(cf, stop):
    r = 1
    ternary = 3
    idx = 0
    density = width = None
    for t in range(13, stop):
        while cf[idx + 1][1] < (1 << (t + 1)):
            idx += 1
        gap = cf[idx][2]
        low = max(15601, 1 << t)
        left = comb(ceil(6 * low, 1000) + 7, 8) * gap
        right = (48 * UNIT) << (t + 1)
        check(left > right, 'eight sums')
        row = (left // right, t)
        width = min(row, width) if width else row
        while ternary * gap <= UNIT << (t + 3):
            ternary *= 3
            r += 1
        margin = 250 * t - 71 * (r + 1)
        target = (3 * (r + 1)) ** 250
        check(margin > 0 and target < 1 << margin, 'lift capacity')
        row = (margin - target.bit_length(), t, r)
        density = min(row, density) if density else row
    check(167**8 * 40320 * 48 < 1 << 80 and 253 * 4096 > 48000, 'large eight sums')
    check(
        F(5470, 1584) < F(346, 100) and F(40747, 100) * F(1000, 1584) + 2 < 261,
        'capacity line',
    )
    y = F(346, 100) * 6000 + 261
    check(
        3 * y < 1 << 16
        and 16 + F(71, 250) * y < 6000
        and F(71, 250) * F(346, 100) + F(1, 1000) < 1,
        'tail capacity',
    )
    b, bonus = F(61, 50), F(34, 25)
    z = 1 + b * F(1, 15)
    check(
        1 + (b + bonus * b * b) * F(1, 15) <= b and bonus * b * b * F(1, 15) < b - 1,
        'positive lift rows',
    )
    check(bonus**9 > 15 and (1 + b) * z * 9 < 24, 'endpoint allowance')
    check(z**5274 * 15**500 < 2**2556, 'high support rate')
    check(
        238 * 15849 > 375 * 10000
        and 238 * 418 < 100000
        and 253 * 375 * 1000 > 216 * 800 * 547,
        'contrast rate',
    )
    check(
        1000 * (1 << 18) < FLOOR * 3 * F(69, 100)
        and 4 * 19 * 1000 < 1 << 18
        and 1500 * 2 < 1 << 12
        and 1584 * 19 > 1000 * 30,
        'real width constants',
    )
    check(2 * 20 * 2**11 < 1 << 18 and 21**2 < 2 * 20**2, 'real band word cap')
    check(2**19929 * 5000**10000 > 19901**10000, 'contrast')

    return width, density


def bits(g):
    return tuple(x for h in g for x in [1] + [0] * (h - 1))


def eight_test(w, h, z, q):
    p, S = sum(w), len(w)
    m = gcd(S, p)
    n = p // m
    odd = [i for i in range(S) if w[i]]
    low = min(h)
    i = next(i for i in odd if h[i] == low)
    H = [(h[r] - low) for r in rot(odd, odd.index(i))]
    v = [z[r] for r in rot(odd, odd.index(i))]
    count = 0
    for size in range(1, n + 1):
        if max(H) + (size - 1) * m >= 3 * p - S:
            break
        picks = [r for r in range(n) if (-S * r) % p < size * m]
        first = []
        for r in picks:
            lifts = [(H[(r + j) % p] + (-S * r) % p) // p for j in range(p)]
            row = [v[(r + j) % p] << (1 - lifts[j]) for j in range(p)]
            for j in range(p):
                d = S * (j + 1) // p - S * j // p
                check(
                    (row[(j + 1) % p] << d) == 3 * row[j] + (q << (1 - lifts[j])),
                    'aligned recurrence',
                )
            first.append(row[0])
        sums = [sum(items) for items in combinations_with_replacement(first, 8)]
        check(len(set(sums)) == len(sums) == comb(size + 7, 8), 'eight uniqueness')
        count += 1
    return count


def main() -> int:
    args = evidence_parser(__doc__ or 'Check spread.').parse_args()
    chk = Checker()
    chk.check(
        'Twenty closed controls and the 512-step prefix', controls() == (20, 1, 161)
    )
    chk.check('Edited chains and open defects', paths() == (216, 172, 3261, 62))
    count, jumps = descent(args.quick)
    chk.check(
        f'Descent below 2^{21 if args.quick else 27}, {count} labels after lifting, {jumps} jumps at most',
        count > 0 if args.quick else (count, jumps) == (3496308, 26),
    )
    chk.check(
        'Rounded upper bound on the excess in trillionths',
        short_proof() == 961961093871,
    )
    chk.check('Least common multiple induction', lcm_certificate() == 10000)
    chk.check('Dyadic profile and clearing factors', integral() == (114, 11))
    stop = 64 if args.quick else 6000
    cf = cf_table(logs(3), logs(2))
    chk.check(
        f'Spread and capacity over {stop - 13} binary bands',
        entropy_scale(cf, stop) == ((1, 14), (176, 13, 21)),
    )
    limit = 5 if args.quick else 8
    cases = aligned = 0
    for w in necklaces(limit):
        _, q, z, h, _ = labels(w)
        aligned += eight_test(w, h, z, q)
        cases += 1
    chk.check(
        f'{cases} necklaces through p={limit}, {aligned} aligned tests with repetitions',
        cases == 17 and aligned > 0 if args.quick else (cases, aligned) == (204, 25),
    )
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
