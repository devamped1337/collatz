"""Check squared-slope maxima through depth 157.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16199_squared_slope_maxima_through_157/evidence/main.py

Use tools, scripts/collatz_controls.py, integer NumPy and exact fractions.
Allow several minutes and 5 GiB for the full first-hit computation on a
64-bit machine. With --quick allow a few seconds for direct maxima through
46, the separate truncation at 85, a small census and the survival bound.
Quick mode skips the large census, entry charges and 117 depth comparisons.
Global conclusions use the analytic bounds for omitted mass. This program
does not establish a result beyond 157 or universal convergence.
"""

from __future__ import annotations

import sys
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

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


def survive(c, l, k):
    tab = {(0, Q(1)): 1}
    for i in range(1, l + 1):
        nxt = Counter()
        for (j, u), d in tab.items():
            for v in range(int(i == 1), 2):
                q = min(j + v, k + 1)
                nxt[q, min(u, Q(3**q, 1 << i)) if q <= k else u] += d
        tab = nxt
    require(sum(tab.values()) == 1 << (l - 1), 'odd parity words')
    moments = [sum(d * (u * (1 << l)) ** i for (_, u), d in tab.items()) for i in (1, 2)]
    require(moments == [320861957613828, 13110829555472659406736], 'slope sums')
    return sum(
        d * (Q(u, (c - 3**k) * (1 << l)) + Q(u**2, (c - 3**k) ** 2))
        for (j, u), d in tab.items()
    )


def pack(t, g, bit):
    r = g - ((101 * t) >> 6)
    require(t < 512 and 0 <= r < 64, 'encoding')
    return bit | (t << 6) | r


def unpack(code):
    t = (code >> 6) & 511
    return t, (code & 63) + ((101 * t) >> 6)


def entry_costs(cache, k, low):
    size = len(cache)
    tmin = low + 1 - k

    c = size * 2 - 1
    tables = []
    scale = 1 << 18
    row = np.array([scale], dtype=np.int64)
    totals = np.zeros(530, dtype=np.int64)
    # An upper iteration starting at a constant supersolution.
    for j in range(1, k + 1):
        d = 3**j
        double = (2 * np.arange(d, dtype=np.int64)) % d
        terms = np.zeros(d, dtype=np.int64)
        terms[1::3] = 3 * row
        start = int(terms.max())
        require(start <= scale * 3**j, 'row cap')
        row = np.full(d, start, dtype=np.int64)
        for _ in range(40):
            row = (terms[double] + row[double] + 1) >> 1

        tables.append(row)
    # Stream the selected endpoints. Move each one to the residue
    # immediately before its first allowed gap.
    selected = 0
    for i in range(0, size, 1 << 21):
        t = (cache[i : i + (1 << 21)] >> 6) & 511
        sel = np.flatnonzero(t >= tmin)
        if not sel.size:
            continue
        ts = t[sel]
        selected += int(ts.size)
        z = (sel + i) * 2 + 1
        require(z.itemsize >= 8, 'integer width')
        while z.min() * 2 <= 3 * c:
            z[z * 2 <= 3 * c] *= 2
        for j, row in enumerate(tables, 1):
            charge = row[z % len(row)]
            require(
                int(totals.max()) + int(charge.max()) * int(ts.size) < 1 << 63,
                'sum range',
            )
            add = np.zeros_like(totals)
            np.add.at(add, ts, charge)
            totals[j : 512 + j] += add[:512]
    require(selected == 91126605, 'labels with first date at least 127')
    return [Q(2 * int(x), 3 * scale * c * c) for x in totals]


def first_hits(n):
    table = jump_table()
    require(np.dtype(np.intp).itemsize >= 8, '64-bit indices required')
    flag = 1 << 15
    size = (n + 1) // 2
    cache = np.empty(size, dtype=np.uint16)
    cache[0] = 0
    for i in range(1, 32768):
        x = 2 * i + 1
        y = x
        t = g = bit = 0
        while y >= x:
            if y == 53:
                bit = flag
            y, w = oracle.syracuse_step(y)
            t += 1
            g += w
            require(t < 512, 'base descent')
        code = int(cache[y >> 1])
        a, b = unpack(code)
        t += a
        g += b
        require(t < 512 and g < 4096, 'base fields')
        cache[i] = pack(t, g, bit | (code & flag))
    end, slope, dt, dg = np.array(table, dtype=np.int64).T.copy()
    delta = (dt << 16) + dg
    ctz = np.full(67, -1, dtype=np.int64)
    for i in range(63):
        require(ctz[(1 << i) % 67] < 0, 'ctz')
        ctz[(1 << i) % 67] = i
    lo = 32768
    while lo < size:
        hi = min(size, lo + min(lo // 8, 1 << 18))
        ix = np.arange(lo, hi, dtype=np.int64)
        y = 2 * ix + 1
        val = np.zeros_like(ix)
        while ix.size:
            if y.max() >= 1 << 53:
                mask = y >= 1 << 53
                for pos, x, w in zip(ix[mask], y[mask], val[mask]):
                    v = int(x)
                    a, b = divmod(int(w), 65536)
                    while v >= 2 * lo:
                        v, g = oracle.syracuse_step(v)
                        a += 1
                        b += g
                        require(a < 512, 't')
                    code = int(cache[v >> 1])
                    m, duration = unpack(code)
                    cache[pos] = pack(a + m, b + duration, code & flag)
                ix, y, val = ix[~mask], y[~mask], val[~mask]
                if not ix.size:
                    break
            r = (y & 65535) >> 1
            y = end[r] + slope[r] * (y >> 16)
            u = ctz[(y & -y) % 67]
            y >>= u
            val += delta[r] + u
            require(val.max() < 512 << 16, 'descent cap')
            go = y >= 2 * lo
            stop = ~go
            code = cache[y[stop] >> 1].astype(np.int64)
            part = val[stop]
            if part.size:
                t, g = unpack(code)
                t += part >> 16
                g += part & 65535
                r = g - ((101 * t) >> 6)
                require(t.max() < 512 and r.min() >= 0 and r.max() < 64, 'block fields')
                cache[ix[stop]] = (code & flag) | (t << 6) | r
            ix = ix[go]
            val = val[go]
            y = y[go]
        lo = hi
    hist = np.zeros(2 * flag, dtype=np.int64)
    for i in range(0, size, 1 << 24):
        hist += np.bincount(cache[i : i + (1 << 24)], minlength=2 * flag)
    h, route, counts = Counter(), Counter(), Counter()
    for num in np.flatnonzero(hist):
        u = int(num)
        c = int(hist[u])
        t, g = unpack(u)
        counts[t] += c
        value = Q(c * 9**t, 1 << (2 * g))
        h[t] += value
        if u & flag:
            route[t] += value
    require(sum(counts.values()) == size and h[0] == 1, 'bins')

    bins = int(np.count_nonzero(hist))
    if n == (1 << 17) - 1:
        return h, route, counts, bins
    require(bins == 8771 and size == 1879048192, 'full census')
    require(
        max(unpack(int(u))[1] for u in np.flatnonzero(hist)) == 656, 'maximum duration'
    )
    ancestors = [
        x for x in range(7, 65536, 2) if x % 3 and x != 53 and int(cache[x >> 1]) & flag
    ]
    require(len(ancestors) >= max(h), 'ancestor supply')
    return h, route, counts, entry_costs(cache, 13, 139), ancestors


def peak_extension(chk: Checker, residual: Q) -> None:
    n = (7 << 29) - 1
    h, route, counts, entry, ancestors = first_hits(n)
    require(
        max(h) == 394
        and oracle.syracuse_step(53)[0] == 5
        and oracle.syracuse_step(5)[0] == 1,
        'route lag',
    )
    require(sum(counts.values()) == 1879048192, 'odd starts')
    root = 0
    costs = [Q(1)]
    u = 1
    for i in range(max(h)):
        u += 2
        if u % 3 == 0:
            u += 2
        costs.append(costs[-1] * alpha(u) ** -2)
    factors = [Q(1), alpha(5) ** -2, (alpha(5) * alpha(53)) ** -2]
    for x in ancestors[: max(h)]:
        factors.append(factors[-1] * alpha(x) ** -2)
    unit = 10**15

    chk.check(
        'largest retained entry at 140',
        max(entry) == entry[140] == Q(2059378104009, 925583830149869252706304),
    )
    chk.check('largest retained entry ceiling', (max(entry) * unit).__ceil__() == 2225)
    # Root floor, rival ceiling, maximizing bound lag and margin floor.
    expected = {
        41: (2037486140427, 273620066685, 1, 1763866073742),
        85: (122240150, 109324094, 2, 12916056),
        123: (2369974, 920529, 2, 1449446),
        124: (1931097, 1140938, 1, 790159),
        140: (292666, 155789, 1, 136878),
        145: (152340, 83204, 5, 69136),
        149: (98017, 83809, 1, 14209),
        150: (110776, 60494, 1, 50283),
        153: (71443, 51857, 11, 19587),
        154: (64895, 51566, 10, 13330),
        155: (62412, 51269, 9, 11143),
        156: (61457, 50928, 8, 10530),
        157: (56443, 50553, 7, 5890),
    }
    widths = []
    for m in range(158):
        root = Q(9, 16) * root + h[m]
        if m < 41:
            continue
        bounds = [(Q(0), 0)]
        for t in range(m + 1, len(entry)):
            r = t - m
            val = Q(0)
            if h[t]:
                val = h[t] * costs[r]
                if r >= 2:
                    val = max((h[t] - route[t]) * costs[r], route[t] * factors[r])
            bounds.append((val + (entry[t] if m >= 139 else 0), r))
        upper, lag = max(bounds)
        tail = residual if m >= 139 else Q(1, 2 * n)
        width = root - upper - tail
        widths.append((width, m))

        if m in expected:
            actual = (
                int(root * unit),
                ((upper + tail) * unit).__ceil__(),
                lag,
                (width * unit).__floor__(),
            )
            chk.check(f'depth {m}, rounded bounds and lag', actual == expected[m])
        chk.check(f'depth {m}, strict lead after tail', width > 0)
    gap, depth = min(widths)
    chk.check('minimum margin', depth == 157 and int(gap * unit) == 5890)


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
        __doc__ or 'Check squared-slope maxima through depth 157.'
    ).parse_args()
    chk = Checker()
    short_peaks(chk)
    check_small_census(chk)
    residual = survive((7 << 29) - 1, 26, 13)
    chk.check('survival ceiling', (residual * 10**15).__ceil__() == 19173)
    if args.quick:
        print(
            'Quick mode omits the full census and the comparisons at depths 41 to 157.'
        )
    else:
        peak_extension(chk, residual)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
