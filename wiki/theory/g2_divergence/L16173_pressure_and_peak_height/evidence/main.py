"""Check pressure, reverse paths and height estimates.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16173_pressure_and_peak_height/evidence/main.py

From positive odd starts below 8192 compare the first five periodic rows
with direct arrival masses. Test reverse paths to six endpoints through
eight returns, gap coefficients through depth 64, walk moments, seven
controls and edited trajectories. With --quick stop the periodic rows at
three and coefficients at 16. Allow a few seconds with Python integers,
fractions, tools and scripts/collatz_controls.py. No escape is known.
These checks do not prove a limiting pressure, height or escape bound.
"""

from __future__ import annotations

import sys
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, isqrt
from pathlib import Path

ROOT = next(
    p
    for p in Path(__file__).resolve().parents
    if p.joinpath('tools', '__init__.py').is_file()
)
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT.joinpath('scripts')))
import collatz_controls as oracle
from tools import Checker, evidence_parser


def require(condition: bool, message: str) -> None:
    """Stop on a failed intermediate identity, including in optimized mode."""
    if not condition:
        raise RuntimeError(message)


def alpha(x):
    return Q(3 * x, 3 * x + 1)


def offset(x, y, g):
    return (1 << g) * y - 3 * x


def lap(name, edges, expected):
    clock = Q(1)
    require(len({x for x, _, _ in edges}) == len(edges), 'primitive')
    for i, (x, y, g) in enumerate(edges):
        require(y == edges[(i + 1) % len(edges)][0] and g > 0, 'cycle continuity')
        require(offset(x, y, g) == expected[i], 'edge control')
        require((alpha(x) == Q(3 * x, y * (1 << g))) == (expected[i] == 1), 'slope')
        clock *= alpha(x) ** 2
    require(0 < clock < 1, f'{name} cycle mass')


def controls(chk: Checker) -> None:
    oracle.verify_oracle()
    c, d = oracle.L526_CONTROLS, oracle.L529_CONTROLS
    five = d['5x+1_cycles_and_escape_candidate']
    lap('native', [(1, 1, 2)], [1])
    for name, specs in (
        ('minus', c['3x-1_cycles']),
        ('plus5', [c['3x+5_cycle']]),
        ('plus7', [c['3x+7_cycle_mod6_match']]),
        ('rational', c['Q_gt_1_cycles']),
        ('five', five['cycles']),
    ):
        for spec in specs:
            x = spec['start']
            steps, offsets = [], []
            for gap in spec['expected_gaps']:
                if 'a' in spec:
                    y, g = oracle.syracuse_step(x, spec['a'], spec['c'])
                    offsets.append((spec['a'] - 3) * x + spec['c'])
                else:
                    y, g = oracle.rational_syracuse_step(x)
                    require(
                        x.denominator == y.denominator > 1
                        and offset(x.numerator, y.numerator, g) == x.denominator,
                        'rational lift failure',
                    )
                    offsets.append(1)
                steps.append((x, y, g))
                require(gap == g, 'cycle duration')
                x = y
            require(len(steps) == spec['expected_period'], 'cycle length')
            lap(name, steps, offsets)
    x = five['empirical_escape_start']
    for _ in range(512):
        y, g = oracle.syracuse_step(x, 5, 1)
        require(offset(x, y, g) == 2 * x + 1 > 1, 'five candidate')
        x = y
    chk.check('512 odd steps of the 5x+1 rule from seven', x.bit_length() == 161)
    s = d['445_positive_gap_scc']
    require(
        oracle.syracuse_step(445) == (s['native_successor'], 3) and s['anchor'] == 445,
        'native 445',
    )
    for first, g, a in zip(
        s['relaxed_successors'], (3, 4, 5), (1, -7, -23), strict=True
    ):
        x, path = first, [(445, first, g)]
        for _ in range(1, s['loop_odd_steps']):
            y, gap = (125, 2) if x == 167 else oracle.syracuse_step(x)
            path.append((x, y, gap))
            x = y
        require(sum(g - 1 for _, _, g in path) == s['loop_delta_E'], 'relaxed excess')
        residuals = [a] + [1] * (len(path) - 1)
        if first == 167:
            residuals[1] = -1
        lap('via' + str(first), path, residuals)
    m = d['one_point_tampered_T_M']['example_M']
    require(oracle.tampered_step(m, m) == m != oracle.syracuse_step(m)[0], 'trap')
    for x in (1, 2, 27, m - 1, m + 1):
        require(oracle.tampered_step(x, m) == oracle.shortcut_step(x), 'off trap')
    lap('trap', [(m, m, 1)], [-m])
    require(m == 10**12 + 3, 'edited site')
    for start, expected in ((27, 41), (445, 24), (m, 77)):
        x = start
        for _ in range(expected):
            require(x != 1, 'earlier arrival')
            x = oracle.syracuse_step(x)[0]
        chk.check(
            f'native first hit from {start} after {expected} odd departures', x == 1
        )


def ready(x, q, size):
    start, clock, changes = x, Q(1), 0
    for i in range(1, 65):
        v = oracle.shortcut_step(x)
        y = v if (v + 1) % size == 0 else v + q
        require(
            x >= 5 and x % 3 and y % 3 and (x + 1) % size == (y + 1) % size == 0,
            'unit readiness',
        )
        a = offset(x, y, 1)
        require(
            a in (1, 1 + 2 * q) and (oracle.syracuse_step(x) == (y, 1)) == (a == 1),
            'ready edit',
        )
        changes += a != 1
        clock *= alpha(x) ** 2
        require(clock >= 1 - Q(8, 3 * start) > 0 and 3 * y >= 4 * x, 'chain survival')
        require((y - 1) << i >= (start - 1) * 3**i, 'fast speed')
        x = y
    require(changes > 0, 'sample of edits')
    return changes


def chains(chk: Checker) -> None:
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
            u = oracle.shortcut_step(u)
        else:
            links += 1
            for k in range(size):
                u = oracle.shortcut_step(x) + q * k
                for _ in range(s):
                    u = oracle.shortcut_step(u)
                if (u + 1) % size == 0:
                    break
            else:
                raise RuntimeError('ready link')
        edits += ready(u, q, size)
        cases += 1
    require(links and cases == 96, 'positive links')
    chk.check(
        'signed and positive edits over 64 departures',
        (signed, links, edits) == (238, 75, 2960),
    )
    x = 101
    for _ in range(128):
        y = oracle.shortcut_step(x)
        y -= 1 - y % 2
        require(y > x + 6 and offset(x + 6, y, 1) in (-19, -17), 'shadow departure')
        x = y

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
            require(1 << (power * nxt) <= ratio < 1 << (power * (nxt + 1)), 'floor gap')
            g = 1 + nxt - e
            y = ((3 * x + 1) >> g) + 1
            while y in seen or not y % 2 or offset(x, y, g) % 3 != 1:
                y += 1
            c = offset(x, y, g)
            require(
                1 < c <= 1 + 24 * (i + 1)
                and y % 3
                and c % 6 == 1
                and oracle.syracuse_step(x) != (y, g),
                'slow edit',
            )
            seen.add(y)
            scale = Q(3**i, 1 << (i + nxt))
            hi += Q(c << (i - 1 + e), 3**i)
            loss += Q(2, 3 * x)
            clock *= alpha(x) ** 2
            require(
                y == scale * hi and y >= scale * start and clock >= 1 - loss > 0,
                'slow trajectory',
            )
            require(Q(a, b) <= scale**power < Q(a << power, b), 'speed sandwich')
            e, x = nxt, y
        chk.check(
            f'{label} schedule, 192 edited departures', len(seen) == 193 and clock > 0
        )
    # Fixing total excess two in six gaps allows a gap of three,
    # although every gap of the prescribed schedule is at most two.
    words = [w for w in product(range(1, 4), repeat=6) if sum(w) == 8]
    chk.check(
        'six gaps of total eight', len(words) == 21 and sum(3 in w for w in words) == 6
    )


def finite_rows(chk: Checker, quick: bool) -> None:
    row = [Q(1)]
    for m in range(1, 4 if quick else 6):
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
            require(v == y, 'doubling period')
            new.append(total * Q(1, 4**period - 1))
        require(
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
                v, g = oracle.syracuse_step(v)
                G += g
            require(cost * clock == x and cost == Q(v << G, n), 'action')
            require(v + 1 <= (x + 1) * Q(3, 2) ** (2 * m - G), 'run penalty')
            arrivals[v] += Q(1, cost * cost)
            if x < 1 << (G + 1) and G <= m + 6:
                require(v < 2 * n, 'first lift')
                extra[G - m] += 1
        for e in range(7):
            require(extra[e] == comb(m + e - 1, e), 'excess count')
        require(
            0 <= sum(mass.values()) - sum(arrivals[y] for y in mass) <= Q(1, 16382),
            'total first period error',
        )
        require(all(arrivals[y] <= mass[y] for y in mass), 'individual lower bounds')
        for threshold in (1, 3, 7, 13, 29, 61, 127):
            exact = sum(v for y, v in mass.items() if y >= threshold)
            partial = sum(v for y, v in arrivals.items() if threshold <= y < 2 * n)
            require(partial <= exact <= partial + Q(1, 16382), 'tail enclosure')
            for cap in (4, 32, 256):
                tilt = sum(p * min(y, cap) for y, p in mass.items())
                require(
                    min(cap, threshold) * exact
                    <= tilt
                    <= threshold * sum(mass.values()) + cap * exact,
                    'pressure split',
                )
        chk.check(
            f'row {m}, first lifts and projected masses',
            sum(extra.values()) == comb(m + 6, 6) and len(mass) == n,
        )


def rates(chk: Checker, quick: bool) -> None:
    count = 0
    limit = 16 if quick else 64
    for m in range(1, limit + 1):
        for e in range(0, 2 * m + 1):
            exact = Q(3**m * comb(m + e - 1, e), 4 ** (m + e))
            if e:
                z = Q(4 * e, m + e)
                bound = Q(3, 4 - z) ** m * z ** (-e)
                require(z * Q(m, 4 - z) == e, 'stationary tilt')
            else:
                bound = Q(3, 4) ** m
            require(bound * Q(m, (m + e) * (m + e + 1)) <= exact <= bound <= 1, 'rate')
            count += 1
    require(
        3**3 < 2**5 and Q(5, 2) ** 5 < 2**5 * Q(3, 2) ** 3 and 3**2 > 2**3,
        'clock and speed bases',
    )
    chk.check(f'coefficient bounds through depth {limit}', count == limit * (limit + 2))


def replicas(chk: Checker) -> None:
    # All words in a fixed (remaining time, total gap, endpoint) fiber.
    layers = {(y, 0): {y: ()} for y in (1, 5, 7, 11, 13, 17)}
    pairs = hits = trials = 0
    for j in range(1, 9):
        new = {}
        for (y, g), fiber in layers.items():
            for z, word in fiber.items():
                for a in range(1, j + 11 - g):
                    if (z << a) % 3 == 1:
                        x = ((z << a) - 1) // 3
                        require(oracle.syracuse_step(x) == (z, a), 'inverse step')
                        new.setdefault((y, g + a), {})[x] = (a,) + word
        layers = new
        groups = {}
        for (y, g), fiber in sorted(layers.items()):
            for x, word in sorted(fiber.items()):
                v = x
                w = Q(1)
                duration = g
                for i, a in enumerate(word):
                    r = Q((y + 1) << duration, 3 ** (j - i)) - v
                    require(1 <= r <= 1 << (duration - j + i), 'remainder')
                    for k in range(i + 1):
                        key = (y, j - i, duration, word[i - k : i])
                        groups.setdefault(key, set()).add(v)
                    z, gap = oracle.syracuse_step(v)
                    duration -= gap
                    nxt = Q((y + 1) << duration, 3 ** (j - i - 1)) - z
                    require(3 * r == 1 + (1 << a) * nxt, 'backward recursion')
                    w *= Q(3 * r, 3 * r - 1)
                    v = z
                require(
                    v == y
                    and Q((y + 1) << g, 3**j) * w
                    == (y + 1) * (Q((y + 1) << g, 3**j) - x),
                    'gain product',
                )
        for (y, length, g, incoming), group in sorted(groups.items()):
            k = len(incoming)
            for x in sorted(group):
                others = [z for z in group if z > x]
                r = Q((y + 1) << g, 3**length) - x
                require(r >= 1 + 2 * 3**k * len(others), 'replica packing')
                require(all((z - x) % (2 * 3**k) == 0 for z in others), 'suffix trits')
                trials += 1
                pairs += len(others)
                hits += bool(others) and k > 0
    require(hits > 0, 'nontrivial overlap')
    chk.check(
        'larger competitors, including shared incoming gaps',
        (trials, pairs, hits) == (6104, 1397, 146),
    )


def height_checks(chk: Checker) -> None:
    require(2**3 < 3**2 and 3**3 < 2**5, 'variance bounds')
    for n in range(1, 81):
        z = sum(Q(comb(n, j) * 3**j, 4**n) for j in range(n + 1))
        require(z == 1, 'binomial sum')
    # Integer fourth-moment check for an auxiliary centered two-point walk.
    for n in range(1, 65):
        v = sum(comb(n, j) * 2**j * (3 * j - 2 * n) ** 4 for j in range(n + 1))
        require(v == 3**n * (6 * n + 12 * n * (n - 1)), 'fourth moment')
    for g in range(1, 16):
        mod = 2 << g
        roots = [x for x in range(1, mod, 2) if oracle.syracuse_step(x)[1] == g]
        chk.check(f'exact valuation {g} in one period', len(roots) == 1)


def main() -> int:
    """Run the selected exact checks."""
    args = evidence_parser(
        __doc__ or 'Check pressure, reverse paths and height estimates.'
    ).parse_args()
    chk = Checker()
    controls(chk)
    chains(chk)
    finite_rows(chk, args.quick)
    rates(chk, args.quick)
    replicas(chk)
    height_checks(chk)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
