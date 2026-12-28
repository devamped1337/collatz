"""Check all smaller odd visitors in Subbarao's four examples and their lifts.

Run python3 -I -B checks/meetings.py from paper/. This compiles meetings.cpp
with c++ (C++20 and unsigned __int128). Allow several minutes on one core.
The optional --quick checks the lists below a height cutoff, the witnesses,
and all affine comparisons. Only the full run proves that nobody was omitted.
The transfer in natural density is proved in the paper.
"""

from __future__ import annotations

import argparse
import subprocess
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import NamedTuple


class Case(NamedTuple):
    """The first visitor minimizes the number of odd steps among unit starts."""

    name: str
    a: int
    opening: tuple[int, ...]
    rises: int
    k: int
    first: int
    steps: int
    peak: int
    peak_index: int
    total: int
    units: int


_ROWS = (
    Case(
        'I', 231872130919, (1, 1, 2), 9, 3, 213765551263, 78, 832857766091045, 58, 1, 1
    ),
    Case(
        'II',
        267781664615,
        (1, 1, 2),
        9,
        3,
        214019855599,
        51,
        231363358228325,
        48,
        26,
        19,
    ),
    Case(
        'F', 641257172839, (1, 1, 2), 9, 5, 584444299775, 39, 1662138592001837, 35, 3, 1
    ),
    Case(
        'D',
        14128432524415,
        (1,) * 6 + (2, 2),
        8,
        4,
        11895998569631,
        62,
        292967176826292353,
        54,
        109,
        77,
    ),
)


def _check(name: str, condition: bool) -> None:
    if not condition:
        raise ArithmeticError(name)


def _step(x: int) -> tuple[int, int]:
    """Return the next odd site and the number of shortcut steps."""
    t = 3 * x + 1
    v = t & -t
    return t // v, v.bit_length() - 1


def _path(x: int, z: int) -> tuple[list[int], list[int]]:
    sites, gaps = [x], []
    while sites[-1] != z:
        _check('Unfinished trace', len(gaps) < 2048)
        y, g = _step(sites[-1])
        sites.append(y)
        gaps.append(g)
    return sites, gaps


def _targets(row: Case) -> tuple[list[int], list[Fraction]]:
    """Compute p, q, t, h and their slopes as functions of a."""
    a, r = row.a, len(row.opening)
    sites, gaps = _path(a, 1)
    prefix = row.opening + (1,) * row.rises + (7,)
    _check('Reference exponents', tuple(gaps[: len(prefix)]) == prefix)
    u, y, b = sites[r], sites[r + row.rises], sites[len(prefix)]
    p, q = sites[r + row.k - 1 : r + row.k + 1]
    t, h = (y - 21) // 64, 2 * u - 1
    c = (u - 1) // 2
    _check('Bypass arithmetic', a % 3 != 0 and c % 6 == 3 and 64 * t + 21 == y)
    _check('Order', min(u, _step(c)[0], (y - 1) // 4, b) >= a)
    _check(
        'Reference visits',
        t not in sites and h not in sites and sites.count(p) == sites.count(q) == 1,
    )
    targets = [p, q, t, h]
    indices = [(r + row.k - 1, 0), (r + row.k, 0), (r + row.rises, 6), (r, -1)]
    slopes = []
    for z, (i, extra) in zip(targets, indices):
        _check('Positive odd site', z >= a and z % 2 == 1)
        _path(z, 1)
        shift = sum(gaps[:i]) + extra
        lam = Fraction(3**i, 2**shift)
        _check('Change of target', 0 <= shift <= sum(prefix) and a <= z / lam < a + 2)
        slopes.append(lam)
    return targets, slopes


def _verify(row: Case, binary: Path, *, quick: bool) -> None:
    """Reconstruct every forward word and the coefficient of each lifted site."""
    targets, slopes = _targets(row)
    p, q, t, _ = targets
    result = subprocess.run(  # noqa: S603 -- run bundled verifier
        [str(binary), '--quick'] if quick else [str(binary)],
        input=' '.join(map(str, [row.a, *targets])) + '\n',
        text=True,
        stdout=subprocess.PIPE,
        check=True,
    )
    lines = result.stdout.splitlines()
    _check('Four target lists', len(lines) == 4)
    lists: list[list[int]] = []
    times: dict[int, int] = {}
    peaks: set[tuple[int, Fraction]] = set()
    for z, lam, line in zip(targets, slopes, lines):
        target, *visitors = map(int, line.split())
        _check(
            'Root and distinct starts',
            z == target and visitors == sorted(set(visitors)),
        )
        lists.append(visitors)
        for x in visitors:
            _check('Smaller odd start', 0 < x < row.a and x % 2 == 1)
            sites, gaps = _path(x, z)
            coeff = [lam]
            for g in reversed(gaps):
                coeff.append(coeff[-1] * 2**g / 3)
            coeff.reverse()
            _check('Visitor copies below the reference', coeff[0] < 1)
            if z != q:
                continue
            times[x] = len(gaps)
            if row.name == 'II' and x == 178521109743:
                _check('Immediate contact', _step(x)[0] == row.a)
                continue

            # A common maximizing pair fixes the peak at every larger lift.
            i = sites.index(max(sites))
            _check(
                'Peak and its slope', sites[i] == row.peak and coeff[i] == max(coeff)
            )
            peaks.add((sites[i], coeff[i]))
            if x == row.first:
                _check('Odd peak date', i == row.peak_index)
                _check(
                    'Last parent',
                    sites[-2]
                    == (16 * p + 5 if row.name in ('I', 'F') else 64 * p + 21),
                )

    before, arrivals, side, other = lists
    _check('Preceding site', before == ([178521109743] if row.name == 'II' else []))
    _check(
        'Bypass sites',
        not other and side == ([] if row.name == 'D' else [(2 * t - 1) // 3]),
    )
    _check('Only multiples of three', all(x % 3 == 0 for x in before + side))
    units = [x for x in arrivals if x % 3]
    _check('Multiplicity', (len(arrivals), len(units)) == (row.total, row.units))
    _check('Common peak', len(peaks) == 1)
    _check('Fastest visitor', row.first in units and times[row.first] == row.steps)
    _check('Unique optimum', all(times[x] > row.steps for x in units if x != row.first))
    if row.name != 'II':
        _check(
            'All odd competitors',
            all(times[x] > row.steps for x in arrivals if x != row.first),
        )
    else:
        _check('Extra visitor', 178521109743 in arrivals)
    if row.name == 'D':
        _check('Second fourth-rise witness', times[10574220950783] == 64)
    print(
        f'{row.name}  q={q}  all={len(arrivals)}  units={len(units)}  peak={peaks.pop()}',
        flush=True,
    )


def main() -> None:
    """Default to the complete check, including the unrestricted exclusions."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        '--quick', action='store_true', help='omit the search above the peak cutoff'
    )
    args = parser.parse_args()
    source = Path(__file__).with_suffix('.cpp')
    with TemporaryDirectory() as directory:
        binary = Path(directory) / 'meetings'
        command = ['c++', '-O3', '-std=c++20', str(source), '-o', str(binary)]
        subprocess.run(command, check=True)  # noqa: S603 -- compile bundled verifier
        for row in _ROWS:
            _verify(row, binary, quick=args.quick)
    print(
        'Peak cutoff only.' if args.quick else 'All four unrestricted lists verified.'
    )


if __name__ == '__main__':
    main()
