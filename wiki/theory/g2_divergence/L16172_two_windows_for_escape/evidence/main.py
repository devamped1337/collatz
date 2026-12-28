"""Check two windows and control orbits in L16172.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16172_two_windows_for_escape/evidence/main.py

Allow a few seconds for all controls and 21 odd departures from
odd starts below 8192. Quick mode keeps the controls and takes starts
below 512. Finite probes cannot decide the infinite test.
Use --quick for reduced coverage. Arithmetic uses integers and fractions,
with the repository harness and the clock helpers in L16170.
"""

from __future__ import annotations

import sys
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

helpers = Path(__file__).resolve().parents[2].joinpath(
    'L16170_excess_over_all_components', 'evidence', 'util'
)
sys.path.insert(0, str(helpers))
from clock_arithmetic import lg_floor, odd_dates, require, step


def check_edge(x, y, native):
    e = x.numerator & 1 if isinstance(x, F) else x & 1
    expected = 3 * x + 1 if e else x
    # Multiplicative discrepancy at this edge after phase averaging.
    f = F(2 * y, expected)
    require((max(f, f ** -1) == 1) == native, 'phase gate')


def controls(chk: Checker) -> None:
    # Compare primitive returns, the native reference and two rational grids.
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
                require(
                    x > 0 and x.numerator & 1 and x.denominator & 1 and x not in seen,
                    'odd cycle',
                )
                seen.add(x)
                y = a * x + c
                g = (y.numerator & -y.numerator).bit_length() - 1
                require(g == int(char), 'gaps')
                S += g
                check_edge(x, y * F(1, 2), title in ('native', 'rational'))
                errors.add(y - 3 * x - 1)
                x = y * F(1, 1 << g)
            require(x == start, 'return')
            p = len(gaps)
            D = (1 << S) - 3**p
            require((D < 0) == (c < 0), 'sign')
            require(
                (errors == {0} and all(v.denominator == 1 for v in seen))
                == (title == 'native'),
                'native test',
            )
            if start == 1 and c == 5:
                require(1 << S > 2 * 3**p, 'non-ceiling control')
            print(title, start, gaps, 'D', D)
    x = 7
    seen = set()
    for _ in range(513):
        require(x not in seen, 'finite 5x+1 trace')
        seen.add(x)
        y = (5 * x + 1) >> 1 if x & 1 else x >> 1
        check_edge(x, y, not x & 1)
        x = y
    require(1 + lg_floor(38, 9) - lg_floor(15, 9) == 3, 'five clock')
    print('5x+1 start 7 distinct shortcut sites', len(seen))
    require(
        step(step(step(445))) == 167
        and (167 + 1) // 2 - 1 == 83
        and (83 + 1) // 2 - 1 == 41,
        '445 successors',
    )
    for v, y, err in ((668, 167, -2), (664, 83, -8), (656, 41, -24)):
        x = 445
        lap = []
        errors = []
        for _ in range(27):
            lap.append(x)
            z = v if x == 445 else 250 if x == 167 else step(x)
            check_edge(x, z, z == step(x))
            if z != step(x):
                errors.append(2 * (z - step(x)))
            x = z
        require(
            x == 445 and len(set(lap)) == 27 and next(t for t in lap[1:] if t & 1) == y,
            'relaxed return',
        )
        require(sum(t & 1 for t in lap) == 17 and errors == [err], 'relaxed totals')
        print('445 via', y, 'odd 17 even 10 error', err)
    trap = 10**12 + 3

    def tamper(x):
        return trap if x == trap else step(x)

    require(
        tamper(27) == 41
        and tamper(trap) == trap
        and 2 * trap - 3 * trap - 1 == -trap - 1,
        'trap',
    )
    check_edge(trap, trap, False)
    x = trap
    for _ in range(162):
        require(x != 1, 'early trap return')
        x = step(x)
    require(x == 1, 'native trap trace')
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
                require(hits == 1, 'edited link')
                links += 1
        x = m * 1001 - 1
        if x % 3 == 0:
            x += 2 * m
        start_edits = edits
        for _ in range(128):
            require(x % 3 and (x + 1) % m == 0, 'edited readiness')
            z = step(x)
            y = z + q * (((x + 1) // m) & 1)
            require(y % 3 and (y + 1) % m == 0 and 3 * y >= 4 * x, 'edited growth')
            require((y - z) % q == 0 and 2 * y - 3 * x - 1 in (0, 2 * q), 'edited edits')
            check_edge(x, y, y == z)
            require(1 <= 1 + lg_floor(y, 9) - lg_floor(x, 9) <= 2, 'coarse edited clock')
            edits += y != z
            x = y
        require(edits > start_edits, 'unchanged edited tail')
        chains += 1
    chk.check('edited census', (links, chains, edits) == (216, 37, 2267))
    print('edited links', links, 'chains', chains, 'edits', edits)


def window_samples(chk: Checker, bound: int) -> None:
    # The zero and one windows use the phase of the starting site advanced by j odd dates.
    require(3**64 < 2**102 and 3**2 > 2**3, 'rotation')
    require(F(102, 64) + F(386, 1000) + F(1, 64) < 2, 'zero window')
    require(F(1, 2) + F(1, 64) + F(386, 1000) < 1, 'one window')

    windows = [0, 0]
    for x in range(1, bound, 2):
        odd, dates = odd_dates(x, 21)
        lifted = [t + lg_floor(y, 9) for t, y in zip(dates, odd)]
        jumps = tuple(b - a for a, b in zip(lifted, lifted[1:]))
        capped = False
        for j, jump in enumerate(jumps):
            y = odd[j]
            require(jump in (1, 2), 'native jump')
            if y >= 9:
                require(jump == 1 + (y >= 12 << lg_floor(y, 9)), 'carry threshold')
            actual = odd[j + 1] << dates[j + 1]
            pure = x * 3**(j + 1)
            if capped or actual**500 >= (pure**500 << 193):
                capped = True
                continue
            a = x * 3**j
            p = lg_floor(a, 9)
            num = (a << max(0, -p)) ** 64
            den = (9 << max(0, p)) ** 64
            for bit, index in ((0, 0), (1, 32)):
                if den << index <= num < den << (index + 1):
                    require(jump == bit + 1, 'forced bit')
                    windows[bit] += 1
    chk.check('both test windows reached', min(windows) > 0)
    if bound == 8192:
        chk.check('probe counts', windows == [1160, 1146], str(windows))


def main() -> int:
    """Run the checks in the selected ranges."""
    args = evidence_parser(__doc__ or 'Check two windows and control orbits.').parse_args()
    chk = Checker()
    if args.quick:
        print('Quick mode uses all controls and starts below 512.')
    controls(chk)
    window_samples(chk, 512 if args.quick else 8192)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
