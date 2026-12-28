"""Check the tilted record, prefix survival counts and taper identities.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16181_gaussian_clock_and_escape_mass/evidence/main.py

Allow a few seconds. Full mode tests words through length 11, the first
4096 starts above 2^24 and direct survival through 12 bits. Use --quick
for lengths through 7, 256 starts and direct survival through 7 bits.
Both modes compute the survival counts through 40 bits. Finite tests do
not prove the Gaussian limit, identify an escape or estimate its density.
Use Python integers and fractions, the repository harness, odd_paths.py and
scripts/collatz_controls.py. No external data files are required.
"""

from __future__ import annotations

import sys
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, isqrt
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(
    0,
    str(
        Path(__file__).resolve().parents[2].joinpath(
            'L16179_poles_from_reflected_cycles', 'evidence', 'util'
        )
    ),
)
from odd_paths import check, difference, oracle


def record_checks(depth, count):
    check(3**9400 < 2**14899 and 149 * 100 < 16384, 'slope above threshold')
    check((94**94 * 55**55) ** 20 * 2 ** (19 * 149) > 149 ** (20 * 149), 'entropy gain')
    check(64**20 < 2 * 63**20, 'geometric sum')
    check(3**5 < 2**8 and 15851 * 16383 > 15850 * 16384, 'drift and tilt')
    check((1 + Q(1, 2**15)) ** (2**14) < 2, 'record offset')
    check(sum(16 + 7 * i - 112 for i in range(1, 13)) == -606, 'trit recursion')
    check(2**15 * (2**5 + 4) + 4 < 2**23, 'cell slack')
    check((2**128 + 1) * 2**15 + 1 < 2**145, 'source mass')
    check(2**145 * 256 + 2**128 * 2**15 < 2**154, 'strip cap')
    check(Q(2**157 * 64 * 64, 63) < 2**164, 'density constant')
    words = 0
    for n in range(depth + 1):
        signatures = set()
        counts = Counter()
        avg = Q(0)
        for bits in product((0, 1), repeat=n):
            den = 1 << n
            j = sum(bits)
            offset = 0
            for i, bit in enumerate(bits):
                if bit:
                    offset = 3 * offset + (1 << i)
            avg += Q(offset, den * 3**j)
            key = (j, offset % den)
            check(key not in signatures, 'word recovery')
            signatures.add(key)
            x = (-offset * pow(3**j, -1, den)) % den
            y = x
            for bit in bits:
                check((y & 1) == bit, 'parity bit')
                y = oracle.shortcut_step(y)
            check(den * y == 3**j * x + offset, 'word offset')
            check(y % 3**j == (offset * pow(den, -1, 3**j)) % 3**j, 'target class')
            counts[j] += 1
            words += 1
        check(Q(avg, den) == Q(Q(2, 3) ** n - Q(1, den), 2), 'offset mean')
        check(all(counts[j] == comb(n, j) for j in range(n + 1)), 'clock counts')
    # A short exact simulation of the maximum through floor entrance.
    floor = 1 << 24
    latest = 0
    for x in range(floor + 1, floor + count + 1):
        y, odds, best, best_j = x, 0, 0, 0
        for t in range(1, 201):
            odds += y & 1
            y = oracle.shortcut_step(y)
            # Small sample compared by pre-certified bracketing of theta.
            if odds == best_j or 10000 * (t - best) > 15851 * (odds - best_j):
                improves = True
            elif 10000 * (t - best) < 15849 * (odds - best_j):
                improves = False
            else:
                improves = 1 << (16383 * (t - best)) > 3 ** (16384 * (odds - best_j))
            if improves:
                best, best_j = t, odds
            if y <= floor:
                break
        check(y <= floor and best <= t, 'floor entrance')
        latest = max(latest, best)
    return words, latest


def survival_counts(depth):
    # Count all words passing every tilted prefix test before deletions.
    # Use power comparisons whenever the rational brackets leave a tie.
    check(Q(94 * 55, 149**2) > Q(1, 5), 'tilted variance')
    check(Q(94, 39) ** 2 < 6 and 2 * 6**3 * 8 < 4096, 'three block cost')
    ways = [1]
    report = []
    for t in range(1, 41):
        level = [0] * (t + 1)
        for j in range(t + 1):
            needed = 10000 * t
            if 15849 * j < needed <= 15851 * j:
                ok = 3 ** (16384 * j) > 1 << (16383 * t)
            else:
                ok = 15849 * j >= needed
            if ok:
                level[j] = (ways[j - 1] if j else 0) + (ways[j] if j < t else 0)
        ways = level
        if t <= depth:
            hits = 0
            for x in range(1 << t, 2 << t):
                y, k = x, 0
                for i in range(1, t + 1):
                    k += y & 1
                    y = oracle.shortcut_step(y)
                    if 15851 * k < 10000 * i:
                        break
                    check(15849 * k > 10000 * i, 'small survival signs')
                else:
                    hits += 1
            check(hits == sum(ways), 'survival recursion')
        if t in (30, 35, 40):
            report.append(sum(ways))
    return report


def taper_checks(limit):
    for h in range(1, limit + 1):
        coeff = [max(0, min(h, j - h, 8 * h - j)) for j in range(9 * h + 1)]
        check(
            sum(abs(v) for v in difference(difference(coeff, 1), 1)) == 4,
            'second differences',
        )
        check(all(coeff[j] == h for j in range(2 * h, 7 * h + 1)), 'plateau')
    peaks = 0
    for h in range(9, 8 * limit + 1):
        k = 1 + isqrt(h - 1)
        ramp = [max(0, min(k, j - k, h - j)) for j in range(h + 1)]
        # At lengths 10 and 11 the ramps meet below the full height.
        peaks += max(ramp) == k
        check(
            sum(abs(v) for v in difference(difference(ramp, 1), 1)) == 4, 'short ramps'
        )
    check(3**10000 < 2**15850 and 3**10000 > 2**15849, 'record ratio brackets')
    check(3**200 < 2**317, 'five-step horizon margin')
    return peaks


def main() -> int:
    """Run exact comparison, parity and taper checks in the chosen ranges."""
    args = evidence_parser(__doc__ or 'Check the Gaussian clock.').parse_args()
    chk = Checker()
    depth, count, direct, limit = (7, 256, 7, 16) if args.quick else (11, 4096, 12, 128)
    words, latest = record_checks(depth, count)
    chk.check(f'Parity words through length {depth}', words == (1 << (depth + 1)) - 1)
    chk.check(
        f'Last maximizing date across {count} starts above the floor',
        latest <= 132 if args.quick else latest == 132,
    )
    chk.check(
        f'Prefix counts through 40 bits, direct through {direct}',
        survival_counts(direct) == [12771274, 263841377, 6402835000],
    )
    chk.check(
        f'Taper lengths through {limit} and {8 * limit}',
        taper_checks(limit) == 8 * limit - 10,
    )
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
