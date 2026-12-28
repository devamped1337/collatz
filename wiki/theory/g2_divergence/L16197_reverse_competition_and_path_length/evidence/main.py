"""Check reverse competitors, pressure calculations and control paths.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16197_reverse_competition_and_path_length/evidence/main.py

Allow a few seconds. Use tools, scripts/collatz_controls.py, integers
and exact fractions. The full run takes seven returns from odd starts
through 599. Use --quick to stop at 99 and reduce the one-step tests.
These are finite comparisons, with no estimate for a limiting frequency
of competition and no proof of convergence or escape.
"""

from __future__ import annotations

import sys
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import isqrt, prod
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


def algebra(chk: Checker) -> None:
    require(2**15849 < 3**10000 < 2**15850, 'theta bounds')
    require(125**250 > 2**235 * 79**158 * 46**92, 'entropy')
    z = Q(83, 50)
    v2 = 1 + 6 * z * z + z**4
    # kappa > 63092/100000. Bound constants by rational powers.
    require(2**100000 > 3**63092, 'kappa')
    chk.check('four blocks', v2**100000 < (1 << 280590) * z**252368)


def reverse_paths(chk: Checker, quick: bool) -> None:
    larger = trials = 0
    for start in range(1, 100 if quick else 600, 2):
        path = [start]
        gaps = []
        for _ in range(7):
            y, g = oracle.syracuse_step(path[-1])
            require(offset(path[-1], y, g) == 1, 'native')
            gaps.append(g)
            path.append(y)
        a = prod(alpha(x) for x in path[:-1])
        require(path[0] * 3**7 == path[-1] * (1 << sum(gaps)) * a, 'source')
        reward = Q(1)
        for i in range(6, -1, -1):
            reward = (1 + (1 << gaps[i]) * reward) * Q(1, 3)
            require(
                reward + path[i] == Q((path[-1] + 1) << sum(gaps[i:]), 3 ** (7 - i)),
                'backward',
            )
            for j in range(i + 1, min(i + 4, 7) + 1):
                g = sum(gaps[i:j])
                # The common duration bounds all rival starting labels.
                if g > 10:
                    continue
                labels = []
                for x in range(1, ((path[j] + 1) << g) // 3 ** (j - i) + 1, 2):
                    y = x
                    duration = 0
                    for _ in range(j - i):
                        y, d = oracle.syracuse_step(y)
                        duration += d
                    if duration == g and y == path[j]:
                        labels.append(x)
                require(path[i] in labels, 'fiber')
                for k in (0, 1, 2):
                    n = sum(
                        z > path[i] and (z - path[i]) % (2 * 3**k) == 0 for z in labels
                    )
                    require(reward >= 1 + 2 * 3**k * n, 'local packing')
                    trials += 1
                    larger += int(n > 0)
    if quick:
        chk.check('short reverse comparisons', trials > 0)
    else:
        chk.check(
            'full reverse comparisons and positive counts',
            (trials, larger) == (18975, 247),
        )
    for h in range(1, 5 if quick else 8):
        d = 3**h
        direct = Counter()
        for g in range(1, 15):
            for x in range(d):
                if (x << g) % 3 == 1:
                    direct[x] += Q(3, 1 << g)
        require(
            all(
                direct[x] <= (2 if x % 3 == 2 else 1 if x % 3 else 0) for x in range(d)
            ),
            'independent row',
        )
    chk.check('parent replicas', Q(15, 16) ** 2 * Q(256, 255) == Q(15, 17))
    for y in range(1, 101 if quick else 401, 2):
        if y % 3 == 0:
            continue
        b = 1 if y % 3 == 2 else 2
        for i in range(9):
            g = b + 2 * i
            x = ((y << g) - 1) // 3
            require(
                oracle.syracuse_step(x) == (y, g)
                and alpha(x) ** 2 * Q(1, x * x) == Q(9, y * y << (2 * g)),
                'parent law',
            )
    # q=1 over a finite source set, with the extra atom.
    xs = list(range(1, 64, 2))
    mass = [Q(1, x) for x in xs]
    start = 1 + sum(mass)
    ratio = Q(1)
    durations = [0] * len(xs)
    for date in range(1, 15):
        new_mass = []
        for i, x in enumerate(xs):
            y, g = oracle.syracuse_step(x)
            new_mass.append(mass[i] * Q(3, 1 << g) * alpha(x))
            durations[i] += g
            require(
                new_mass[-1] == Q(9**date, y << (2 * durations[i])), 'endpoint mass'
            )
            xs[i] = y
        ratio *= (1 + sum(new_mass)) * (1 + sum(mass)) ** -1
        mass = new_mass
    chk.check('forward ratio', start * ratio == 1 + sum(mass))
    for y in range(1, 100, 2):
        for t in range(1, 10):
            a = 1
            v = y
            for _ in range(t):
                if v & 1:
                    a *= 3
                v = oracle.shortcut_step(v)
            require(0 <= v * (1 << t) - y * a < a * (1 << t), 'affine offset')


def main() -> int:
    """Run the selected exact checks."""
    args = evidence_parser(__doc__ or 'Check reverse competition.').parse_args()
    chk = Checker()
    controls(chk)
    chains(chk)
    algebra(chk)
    reverse_paths(chk, args.quick)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
