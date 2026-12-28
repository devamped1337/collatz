"""Check record words, tapers, separation and reverse selectors.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16204_frequency_gaps_and_observation_times/evidence/main.py

Allow seconds. Full mode takes words through length 11, 4096 starts
above 2^24 and tapers through 128. Use --quick for length 7, 256 starts
and tapers through 16. Both check 20000 separation cells and selectors
of one to three blocks. No finite sample proves the limiting clock law,
the escape energy theorem or escape itself.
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
            'L16203_visibility_of_reflected_phases', 'evidence', 'util'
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


def selector():
    # Independent cells of reverse bit positions, plus an unrestricted quotient.
    for j in range(1, 4):
        counts = Counter()
        for pos in product(*(range(6 * i + 1, 6 * i + 7) for i in range(j))):
            v = sum(3**i * pow(2, -b, 3**j) for i, b in enumerate(pos)) % 3**j
            counts[v] += 1
        check(
            len(counts) == 2 * 3 ** (j - 1)
            and all(v % 3 and m == 3 * 2 ** (j - 1) for v, m in counts.items()),
            'selector',
        )
    check(317 * 2 < 83 * 12, 'shorter than three')
    return sum(counts.values())


def separation():
    # Separation rational function with the elementary 4^n lcm estimate.
    b = 10000
    inv = 144 * 10**37
    for j in range(2 * b, 4 * b):
        val = 1
        for u, v, w in ((1, 2, 30), (1, 3, 47), (1, 4, 32), (5, 12, 12), (11, 24, 2)):
            left = u * j - v * b
            val *= max(abs(left), abs(left + u)) ** w
        check(inv * val < b**62 * j**61, 'rational mesh')
    t = Q(14, 5)
    saddle = (t + 2) ** 30 * (t + 3) ** 47 * (t + 4) ** 32
    saddle *= (5 * t + 12) ** 12 * (11 * t + 24) ** 2 * t**-61
    ratio = Q(4**62, inv)
    check(ratio < 1 and 4**62 * saddle * ratio**62 < 1, 'separation')
    return 2 * b


def main() -> int:
    """Run exact comparison, parity and taper checks in the chosen ranges."""
    args = evidence_parser(__doc__ or 'Check the Gaussian clock.').parse_args()
    chk = Checker()
    depth, count, limit = (7, 256, 16) if args.quick else (11, 4096, 128)
    words, latest = record_checks(depth, count)
    chk.check(f'Parity words through length {depth}', words == (1 << (depth + 1)) - 1)
    chk.check(
        f'Last maximizing date across {count} starts above the floor',
        latest <= 132 if args.quick else latest == 132,
    )
    chk.check('Rational mesh for logarithm separation', separation() == 20000)
    chk.check('Balanced reverse selectors through three blocks', selector() == 6**3)
    chk.check(
        f'Taper lengths through {limit} and {8 * limit}',
        taper_checks(limit) == 8 * limit - 10,
    )
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
