"""Check squared-slope maxima through depth 123.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16175_maxima_of_squared_slopes/evidence/main.py

Use integers and fractions with tools and scripts/collatz_controls.py.
Allow several minutes and at least 512 MiB for the full first-hit cache.
With --quick allow a few seconds for the direct maxima through 46, the
partial reversal at 85 and a small first-hit comparison. Quick mode omits
the census through 2^28-1 and its 83 depth comparisons. The global
conclusions depend on the omitted-mass proof. No result beyond depth
123 or test on an escaping orbit is claimed.
"""

from __future__ import annotations

import sys
from array import array
from collections import Counter
from fractions import Fraction as Q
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


def jump_table():
    """Use low bits to skip at most 15 steps without hiding 53 or one."""
    table = []
    for b in range(1, 65536, 2):
        v = b
        a = 1
        t = g = 0
        while g < 15 and (not v & 1 or a >= 1 << g):
            if v & 1:
                a *= 3
                t += 1
            v = oracle.shortcut_step(v)
            g += 1
        table.append((v, a << (16 - g), t, g))
    return table


def first_hits(n: int):
    """Group odd starts by first date at one, elapsed steps and passage through 53."""
    table = jump_table()
    cache = array('I', [0]) * ((n + 1) // 2)
    hist = {}
    flag = 1 << 31
    for x in range(1, n + 1, 2):
        y = x
        t = g = bit = 0
        while y >= x and y != 1:
            if y < 65536:
                if y == 53:
                    bit = flag
                y = 3 * y + 1
                t += 1
            else:
                v, a, dt, dg = table[(y & 65535) >> 1]
                y = v + a * (y >> 16)
                t += dt
                g += dg
            if not y & 1:
                extra = (y & -y).bit_length() - 1
                y >>= extra
                g += extra
            if t >= 32768:
                raise RuntimeError('descent cap')
        ref = cache[y >> 1]
        t += (ref >> 16) & 32767
        g += ref & 65535
        if t >= 32768 or g >= 65536:
            raise RuntimeError('arrival field overflow')
        code = bit | (ref & flag) | (t << 16) | g
        cache[x >> 1] = code
        hist[code] = hist.get(code, 0) + 1
    h, route, counts = Counter(), Counter(), Counter()
    for u, c in hist.items():
        t, g = divmod(u & (flag - 1), 65536)
        counts[t] += c
        value = Q(c * 9**t, 1 << (2 * g))
        h[t] += value
        if u & flag:
            route[t] += value
    require(sum(hist.values()) == (n + 1) // 2 and h[0] == 1, 'histogram')
    return h, route, counts, len(hist)


def check_small_census(chk: Checker) -> None:
    """Compare the jump table and cache with direct iteration across the jump threshold."""
    n = (1 << 17) - 1
    direct = Counter()
    for start in range(1, n + 1, 2):
        y = start
        t = g = 0
        seen = False
        while y != 1:
            seen |= y == 53
            y, gap = oracle.syracuse_step(y)
            t += 1
            g += gap
            require(t < 32768, 'direct iteration cap')
        direct[t, g, seen] += 1
    mass, marked, numbers = Counter(), Counter(), Counter()
    for (t, g, seen), count in direct.items():
        term = Q(count * 9**t, 4**g)
        mass[t] += term
        numbers[t] += count
        if seen:
            marked[t] += term
    chk.check(
        'odd starts below 2^17, direct and cached masses by date',
        first_hits(n) == (mass, marked, numbers, len(direct)),
    )


def peak_extension(chk: Checker) -> None:
    """Certify the maximum at one through depth 123 using exact first-hit masses."""
    n = (1 << 28) - 1
    h, route, counts, bins = first_hits(n)
    chk.check(
        'census below 2^28, distinct records and depth statistics',
        bins == 6169 and max(h) == 359 and max(counts.values()) == 2363547,
    )
    rounded = {
        83: (149376, 140052, 4),
        85: (122203, 109184, 2),
        106: (12118, 5535, 7),
        110: (6532, 4698, 4),
        118: (4036, 2079, 1),
        120: (3339, 1281, 5),
        121: (2938, 1232, 4),
        122: (2652, 991, 1),
        123: (2362, 786, 2),
    }
    residual = Q(3, 8 * n) + Q(10, n * n)
    tail = residual + Q(16 * max(counts.values()), 15 * n * n)
    costs = [Q(1)]
    u = 1
    for _ in range(max(h)):
        u += 2
        if u % 3 == 0:
            u += 2
        costs.append(costs[-1] * alpha(u) ** -2)
    require(
        oracle.syracuse_step(53)[0] == 5
        and oracle.syracuse_step(5)[0] == 1
        and oracle.syracuse_step(35)[0] == 53,
        'branch to one',
    )
    root = 0
    gaps = []
    for m in range(124):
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
        gaps.append((root - upper, m))
        if m in rounded:
            chk.check(
                f'depth {m}, outward rounding and maximizing lag',
                ((root * 10**12).__floor__(), (upper * 10**12).__ceil__(), lag)
                == rounded[m],
            )
        chk.check(f'depth {m}, strict lead after tail', root > upper + tail)
    width, m = min(gaps)
    chk.check(
        'smallest unrounded lead and omitted mass',
        m == 123
        and (width - tail) * 10**12 > 145
        and (tail * 10**12).__ceil__() == 1432
        and (width * 10**12).__floor__() == 1577
        and ((width - tail) * 10**12).__floor__() == 145,
    )


def short_peaks(chk: Checker) -> None:
    """Bound all omitted mass through 46 and test the separate truncation at 85."""
    states = [(x, 0) for x in range(1, 8192, 2)]
    for m in range(1, 47):
        tab = Counter()
        for i, (x, steps) in enumerate(states):
            y, g = oracle.syracuse_step(x)
            steps += g
            states[i] = y, steps
            tab[y] += Q(9**m, y * y << (2 * steps))
        (a, top), (_, other) = tab.most_common(2)
        chk.check(
            f'depth {m}, moving maximum and tail',
            a == (states[13][0] if 14 <= m <= 40 else 1)
            and a < 2 * 3**m
            and top - other > Q(1, 16382),
        )
        if m in (17, 18, 40):
            require(a == {17: 445, 18: 167, 40: 5}[m], '27 itinerary')
    tab = Counter()
    for x in range(1, 32768, 2):
        y, duration = x, 0
        for _ in range(85):
            y, g = oracle.syracuse_step(y)
            duration += g
        tab[y] += Q(9**85, y * y << (2 * duration))
    chk.check(
        'depth 85, odd starts through 32767 only',
        tab[53] > max(weight for label, weight in tab.items() if label != 53)
        and tab[53] > tab[1],
    )


def main() -> int:
    """Run the selected exact checks."""
    args = evidence_parser(
        __doc__ or 'Check squared-slope maxima through depth 123.'
    ).parse_args()
    chk = Checker()
    short_peaks(chk)
    check_small_census(chk)
    if args.quick:
        print(
            'Quick mode omits the full census and the comparisons at depths 41 to 123.'
        )
    else:
        peak_extension(chk)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
