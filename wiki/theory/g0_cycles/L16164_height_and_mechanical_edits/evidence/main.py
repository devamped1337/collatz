"""Check height, edits and the visibility bound in L16164.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L16164_height_and_mechanical_edits/evidence/main.py

Allow a few seconds. Use Python integers and fractions, the repository
harness and the shared ceiling word helpers in L16164.
Check scripts/collatz_controls.py, edited paths, all ceiling necklaces
through eight odd departures, and dyadic exponents 12 to 2047.
Use --quick for four departures and exponents through 63.
The minimum and ceiling use L16161. These finite tests do not prove
the integral argument, the coding bounds or exclusion of all cycles.
"""

from __future__ import annotations

import sys
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
from runpy import run_path

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent.joinpath('util')))
from ceiling_words import (
    ceil,
    ceil_log_ratio,
    cf_table,
    check,
    digit_sum,
    hamming,
    labels,
    necklaces,
    rot,
)

root = next(
    p
    for p in Path(__file__).resolve().parents
    if p.joinpath('tools', '__init__.py').is_file()
)
oracle = run_path(str(root.joinpath('scripts', 'collatz_controls.py')))
step = oracle['syracuse_step']
shortcut = oracle['shortcut_step']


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


def gate(chk, label, start, g, c, a, expect):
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
    accepted = min(z0) > 0 and d > 0 and q == q0 == 1 and not any(defects)
    chk.check(
        f'{label}, denominator {q}, edge errors {sum(bool(e) for e in defects)}',
        accepted == (label == 'native'),
    )
    if d > 0:
        audit_word(bits(g), control=True)


def paths(chk):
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
    chk.check(
        '216 edited chains and the signed chain',
        (links, edits, cs.count(-1)) == (172, 3261, 62),
    )
    open_gate(5, x, [1] * 128, cs, 3)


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


def controls(chk):
    oracle['verify_oracle']()
    first, last = oracle['L526_CONTROLS'], oracle['L529_CONTROLS']
    five = last['5x+1_cycles_and_escape_candidate']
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
        gate(chk, label, start, g, [c] * p, a, q)
    for t in first['Q_gt_1_cycles']:
        x = t['start']
        gate(
            chk,
            f'rational {x}',
            x,
            t['expected_gaps'],
            [1] * t['expected_period'],
            3,
            x.denominator,
        )
    x = five['empirical_escape_start']
    g = []
    for _ in range(512):
        x, h = step(x, 5)
        g.append(h)
    open_gate(7, x, g, [1] * 512, 5)
    chk.check('512 odd steps from seven at multiplier five', x.bit_length() == 161)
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
        check(
            [v - 1 for v in c if v != 1] == [{3: -2, 4: -8, 5: -24}[h]],
            'single edited edge',
        )
        gate(chk, f'445 gap {h}', 445, g, c, 3, 5077565)
    m = last['one_point_tampered_T_M']['example_M']
    trap = oracle['tampered_step']
    check(trap(m) == m != shortcut(m) and trap(27) == shortcut(27), 'tampered')
    gate(chk, 'trap', m, [1], [-m], 3, 1)
    paths(chk)


def lcm_certificate(limit):
    # Use the reciprocal partition for the clearing bound.
    m = 1806
    divisors = (2, 3, 7, 43, m)
    check(sum(m // d for d in divisors) == m, 'Egyptian identity')
    c = 3
    for d in divisors:
        c *= d ** (m // d)
    check(c * 101**m < 300**m and 10000**4 * 100**10000 < 101**10000, 'lcm tail')
    acc = bound = 1
    for n in range(1, limit + 1):
        acc = acc * n // gcd(acc, n)
        bound *= 3
        check(acc < bound, 'lcm')
    return acc < bound


def integral():
    # Bound the symmetric profile by rational subdivision.
    todo = [(F(0), F(49), 0)]
    leaves = depth = 0
    while todo:
        l, r, k = todo.pop()
        upper = r * max(abs(l - 25), abs(r - 25)) * (49 - l) * (1225 - r) ** -2
        if upper**10 * 2**79 < 1:
            leaves += 1
            depth = max(depth, k)
        else:
            check(k < 24, 'profile mesh')
            t = (l + r) * F(1, 2)
            todo.extend([(l, t, k + 1), (t, r, k + 1)])
    v = F(2591, 10000)
    t = 1225 * (1 + v) ** 2 * (1 - v) ** -2
    check(
        1225 < t < 3700 and t * (t - 25) * (t - 49) * (1225 - t) ** -2 < 8192,
        'series majorant',
    )
    check(70 * 27 < 4096 and 18**5 < 2**21, 'clearing')
    check(
        F(172, 37) < F(465, 100) and 19 + F(86, 5) + 16 * F(172, 37) < 111,
        'effective exponent',
    )
    check(
        7 + F(172, 5) + 6 * F(172, 37) < 111 and 5 * 128 < 1176 and 64 < 70,
        'negative form constants',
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


def entropy_scale(cf, bits, stop):
    unit = 1 << bits
    # Integer comparisons for the lift code and visibility bound.
    check((32**32 * 4) ** 1000 < 2 ** (270 * 32) * 31 ** (31 * 1000), 'lift entropy')
    check(F(27, 100) + F(1, 4961) < F(271, 1000), 'grid allowance')
    k = 1
    r = 1
    three = 3
    smallest = None
    for t in range(12, stop):
        while cf[k + 1][1] < (1 << (t + 1)):
            k += 1
        gap = cf[k][2]
        while three * gap <= unit << (t + 3):
            r += 1
            three *= 3
        check(r > 0 and three * gap > unit << (t + 3), 'ternary visibility')
        margin = 1000 * t - 271 * (r + 1)
        target = (2 * (r + 1)) ** 1000
        check(margin > 0 and target < (1 << margin), 'finite capacity')
        row = (margin - target.bit_length(), t, r)
        if smallest is None or row < smallest:
            smallest = row
    # For t >= 2048 take b=ceil((565*t+11965)/158).
    # The upper affine majorant below also bounds b+1.
    check(F(565, 158) < F(358, 100) and F(11965, 158) + 2 < 78, 'affine majorant')
    check(
        2 * (358 * 2048 + 7800) < (1 << 14) * 100
        and 1400000 + 271 * (358 * 2048 + 7800) < 2048 * 100000,
        'tail origin',
    )
    check(271 * 358 * 1000 + 100000 < 10**8, 'tail slope')
    return smallest


def bits(g):
    return tuple(x for h in g for x in [1] + [0] * (h - 1))


def audit_word(w, *, control=False):
    S, p = len(w), sum(w)
    D, q, z = labels(w)
    h = [0]
    for bit in w:
        h.append(h[-1] + S * bit - p)
    low, width = min(h), max(h) - min(h)
    for i, v in enumerate(z):
        check(3 * D * v >= q * 3**p, 'lower height envelope')
        check(
            (3 * D * v) ** p <= (q * p) ** p << (S * p + h[i] - low),
            'upper height envelope',
        )
    dates = [i + v.bit_length() - 1 for i, v in enumerate(z)]
    check(len({dates[i] % S for i in range(S) if w[i]}) == p, 'date injection')
    primitive = len(set(z)) == S
    check(primitive == all(w != rot(w, i) for i in range(1, S)), 'period')
    if not primitive:
        return
    b = max(1, ceil_log_ratio(q * p << S, 3 * D) + ceil(width, p))
    check(
        max(z) <= 1 << b
        and len({(rot(w, i) * (1 + b // S))[:b] for i in range(S)}) == S,
        'factor visibility',
    )
    check(all(S <= hamming(w, i) * b for i in range(1, S)), 'shift distance')
    m = gcd(S, p)
    a, n = S // m, p // m
    t = pow(n, -1, a)
    T = min(hamming(w, t), hamming(w, a - t))
    base = hamming(w, a) if m > 1 else 0
    B = digit_sum(a, n)
    check(8 * m * width <= S * (8 * T * B + m * m * base), 'Ostrowski variation')
    check(S <= T * b, 'neighbor distance')
    odd_dates = [i for i in range(S) if w[i]]
    g = tuple((odd_dates[(j + 1) % p] - i) % S or S for j, i in enumerate(odd_dates))
    for r in range(1, p + 1):
        seen = set()
        for j, i in enumerate(odd_dates):
            if z[i] <= 3**r:
                past = rot(g, j)[-r:]
                check(past not in seen, 'ternary identification')
                seen.add(past)
    if control and D < 3**p:
        cost = sum(F(1, v) for v in z if v % 2)
        pos = F(0)
        for i, v in enumerate(z):
            if v % 2:
                l = v.bit_length() - 1
                pos += max(
                    F(0),
                    F(1, v)
                    - sum(
                        (F(1, z[(i + k) % S]) + F(1, z[(i + l - k) % S]))
                        * F(1, 16 * (1 + k) ** 2)
                        for k in range(l + 1)
                    ),
                )
        check(2 * pos >= cost, 'weighted partition')


def mechanical_costs(w):
    S, p = len(w), sum(w)
    u = tuple((i + 1) * p // S - i * p // S for i in range(S))
    height = [0]
    for bit in w:
        height.append(height[-1] + S * bit - p)
    width = max(height) - min(height)
    for phase in range(S):
        reference = rot(u, phase)
        flow = [0]
        row = list(range(S + 1))
        for i, bit in enumerate(w):
            flow.append(flow[-1] + bit - reference[i])
            nxt = [i + 1]
            for j, other in enumerate(reference):
                nxt.append(min(nxt[-1] + 1, row[j + 1] + 1, row[j] + (bit != other)))
            row = nxt
        check(flow.pop() == 0 and 2 * width <= S * (2 + row[-1]), 'edit range')
        center = sorted(flow)[S // 2]
        cost = sum(abs(z - center) for z in flow)
        check(
            (max(flow) - min(flow)) ** 2 <= 2 * cost
            and max(0, width - S) ** 2 <= 2 * S * S * cost,
            'flow range',
        )
        check(hamming_between(w, reference) <= 2 * cost, 'flow support')


def hamming_between(w, u):
    return sum(x != y for x, y in zip(w, u))


def small_words(limit):
    cases = 0
    for w in necklaces(limit):
        S, p = len(w), sum(w)
        positions = [i for i, bit in enumerate(w) if bit]
        audit_word(w)
        mechanical_costs(w)
        N = sum(3 ** (p - 1 - j) << k for j, k in enumerate(positions))
        for i in range(S - 1):
            if w[i : i + 2] == (1, 0):
                new = w[:i] + (0, 1) + w[i + 2 :]
                altered = sum(
                    3 ** (p - 1 - j) << k
                    for j, k in enumerate(u for u in range(S) if new[u])
                )
                check(altered - N == 3 ** (p - 1 - sum(w[:i])) << i, 'flip identity')
        cases += 1
    for p in range(1, limit + 1):
        S = (3**p).bit_length()
        m = gcd(S, p)
        a, n = S // m, p // m
        w = tuple((i + 1) * n // a - i * n // a for i in range(a))
        check(hamming(w, pow(n, -1, a)) == 2, 'mechanical pair')
        N = sum(
            3 ** (n - 1 - j) << k for j, k in enumerate(i for i in range(a) if w[i])
        )
        check(gcd(N, (1 << a) - 3**n) == 1, 'full denominator')
    return cases


def main() -> int:
    """Run the control paths, word comparisons and arithmetic certificates."""
    args = evidence_parser(__doc__ or 'Check height and edit bounds.').parse_args()
    chk = Checker()
    controls(chk)
    limit = 4 if args.quick else 8
    chk.check(
        f'necklaces through p={limit}, all mechanical phases',
        small_words(limit) == (10 if args.quick else 204),
    )
    bound = 500 if args.quick else 10000
    chk.check(f'least common multiples through {bound}', lcm_certificate(bound))
    chk.check(
        'symmetric integral, 34 intervals at depth at most seven', integral() == (34, 7)
    )
    bits, stop = (256, 64) if args.quick else (6144, 2048)
    cf, _, _ = cf_table(bits, stop)
    chk.check(
        f'reduced direction floor and {bits}-bit logarithms',
        cf[-2][1] < 1 << stop <= cf[-1][1] and (args.quick or len(cf) == 1195),
    )
    chk.check(
        f'visibility on dyadic exponents 12 to {stop - 1}',
        entropy_scale(cf, bits, stop) == (1258, 12, 19),
    )
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
