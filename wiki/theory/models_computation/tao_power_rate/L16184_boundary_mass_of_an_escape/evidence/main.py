"""Check L16184 on boundary readings and altered paths.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16184_boundary_mass_of_an_escape/evidence/main.py

Allow a few seconds. Test starts through 256, cuts through 64,
periodic words through length ten, the fixed trap and 70 altered chains.
Use --quick for shorter prefixes and periods. No finite prefix verifies
an escape, an operator gap or recurrence of mass bins.
Use Python integers and fractions with the repository checker and the
local acoustic_layers helper in L16182. No external data files are needed.
"""

from __future__ import annotations

import sys
from fractions import Fraction as F
from itertools import product
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(
    0,
    str(
        Path(__file__)
        .resolve()
        .parents[2]
        .joinpath('L16182_delay_of_two_acoustic_layers', 'evidence', 'util')
    ),
)
from acoustic_layers import check, delay_list, errors, slope, step


def check_trap(chk: Checker) -> None:
    """Compare native and fixed successors at one large odd site."""
    trap = 10**12 + 3

    def edit(x: int) -> int:
        return trap if x == trap else step(x)

    check(edit(trap) == trap and edit(27) == 41 and step(trap) != trap, 'one point')
    check(
        delay_list([1]) == [-2] and errors([trap], [1]) == [-2 * (trap + 1)],
        'trap response',
    )
    x = trap
    for _ in range(162):
        check(x != 1, 'early hit')
        x = step(x)
    check(x == 1, 'trap native hit')
    chk.check(
        'trap squared norm and endpoint mass', 1 + F(2, 3) * 3 == 3 and F(1, 3) * 3 == 1
    )


def check_edits(chk: Checker) -> None:
    """Check signed and positive changes with the prescribed moduli."""
    chains, links, edits = 0, 0, 0
    for q in [-1] + [(1 << s) * w for s in range(7) for w in (3, 9, 15)]:
        s = (abs(q) & -abs(q)).bit_length() - 1
        m = 2 << s
        for u in (7, 12, 15, 19):
            x = m * u - 1
            if x % 3 == 0:
                continue
            chains += 1
            count = 0
            for _ in range(128):
                check((x + 1) % m == 0 and x % 3 and x & 1, 'ready input')
                bump = q * (((x + 1) // m) & 1)
                y = step(x) + bump
                check((y + 1) % m == 0 and y % 3 and 3 * y >= 4 * x, 'ready output')
                check(
                    (y - step(x)) % abs(q) == 0
                    and 4 * y + 2 - 1 - F(3, 2) * (4 * x + 2) == 4 * bump,
                    'ready defect',
                )
                count += int(bump != 0)
                x = y
            check(count > 0, 'chain edited')
            edits += count
        if q > 0:
            for x in range(101, 160, 2):
                if x % 3 == 0:
                    continue
                solutions = 0
                for k in range(m):
                    y = step(x) + k * q
                    for _ in range(s):
                        y = step(y)
                    solutions += int((y + 1) % m == 0)
                check(solutions == 1, 'unique preliminary link')
                links += 1
    check(
        1 + F(2, 3) * 3 == 3 and delay_list([1])[0] == 4 * (-1) + 2,
        'all odd fixed point',
    )
    chk.check(
        '128 steps per chain and all preliminary links',
        (chains, links, edits) == (70, 420, 4518),
    )


def check_rays(chk: Checker, quick: bool) -> None:
    """Check the finite telescoping law and binary periodic signatures."""
    starts, depth, period = (32, 16, 5) if quick else (256, 64, 10)
    count = 0
    for x in range(1, starts + 1):
        y, h, partial, d = x, F(1), F(1), 4 * x + 2
        for t in range(1, depth + 1):
            b = y & 1
            h *= F(1, slope(b))
            partial += h
            d = 1 + slope(b) * d
            y = step(y)
            check(d == 4 * y + 2 and partial == h * d - 4 * x - 1, 'ray identity')
            check((partial + 4 * x + 1).numerator % (1 << t) == 0, 'binary delay')
            count += 1
    chk.check(f'starts through {starts}, cuts through {depth}', count == starts * depth)
    loops = {}
    checked = 0
    for n in range(1, period + 1):
        for bits in product((0, 1), repeat=n):
            h, g = F(1), F(0)
            for b in bits:
                g += h
                h *= F(1, slope(b))
            point = F(g, 1 - h)
            check(
                point.denominator <= 3**n and point.denominator % 2 == 1,
                'loop denominator',
            )
            base = next(
                bits[:j] for j in range(1, n + 1) if bits[:j] * (n // j) == bits
            )
            check(loops.setdefault(point, base) == base, 'periodic signature')
            checked += 1
    chk.check(
        f'{checked} words through period {period}, {len(loops)} readings',
        checked == (2 << period) - 2 and (quick or len(loops) == 1966),
    )


def main() -> int:
    """Run the selected finite ranges."""
    args = evidence_parser(__doc__ or 'Check acoustic layers.').parse_args()
    chk = Checker()
    check_rays(chk, args.quick)
    check_trap(chk)
    check_edits(chk)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
