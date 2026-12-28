"""Check carry words and separation in L16171.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16171_complexity_of_carry_words/evidence/main.py

Allow several seconds for 20,000 separation cells, words from odd
starts below 8192 and allocations from odd starts below 4096. Quick
mode keeps all cells and takes starts below 256. The finite examples
do not prove the uniform language bound.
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


def separation(chk: Checker) -> None:
    # Each absolute linear factor is largest at a cell endpoint.
    b = 10000
    inv = 144 * 10**37
    for j in range(2 * b, 4 * b):
        val = 1
        for u, v, w in ((1, 2, 30), (1, 3, 47), (1, 4, 32), (5, 12, 12), (11, 24, 2)):
            left = u * j - v * b
            val *= max(abs(left), abs(left + u)) ** w
        require(inv * val < b**62 * j**61, 'rational mesh')
    t = F(14, 5)
    saddle = (t + 2)**30 * (t + 3)**47 * (t + 4)**32
    saddle *= (5 * t + 12)**12 * (11 * t + 24)**2 * t**-61
    ratio = F(4**62, inv)
    chk.check('separation with exponent 62', ratio < 1 and 4**62 * saddle * ratio**62 < 1)
    print('separation cells', 2 * b, 'exponent', 62)


def clock_samples(chk: Checker, bound: int) -> None:
    lengths = (1, 2, 3, 5, 8, 13, 21)
    thresholds = {}
    for r in (1, 2, 5):
        nearest = F(2)
        for length in range(1, lengths[-1] + 1):
            u = 3**(length * r)
            v = 1 << (u.bit_length() - 1)
            nearest = min(nearest, F(u, v), F(2 * v, u))
            thresholds[r, length] = nearest
    witnesses = 0
    hist = {r: [set() for _ in lengths] for r in (1, 2, 5)}
    missed = {r: [0] * len(lengths) for r in hist}
    for x in range(1, bound, 2):
        odd, dates = odd_dates(x, lengths[-1])
        for r in hist:
            lifted = [r * t + lg_floor(y**r, 9**r) for t, y in zip(dates, odd)]
            jumps = tuple(b - a for a, b in zip(lifted, lifted[1:]))
            for col, n in enumerate(lengths):
                hist[r][col].add(jumps[:n])
                # One intercept exists iff the spread of floor errors is below one.
                lo = hi = F(1)
                for i in range(1, n + 1):
                    ratio = F(1 << (lifted[i] - lifted[0]), 3**(r * i))
                    lo, hi = min(lo, ratio), max(hi, ratio)
                if hi >= 2 * lo:
                    missed[r][col] += 1
                    # Find a backwards floor error on a suffix with scaled
                    # correction at least half the minimum rotation distance.
                    witness = False
                    for i in range(n):
                        rot = 3**((n - i) * r)
                        end = odd[n]**r
                        predicted = r * dates[n] + lg_floor(end, 9**r * rot)
                        if predicted > lifted[i]:
                            prod = F(end << (r * (dates[n] - dates[i])), odd[i]**r * rot)
                            if prod**2 >= thresholds[r, n]:
                                witness = True
                                break
                    require(witness, 'missing marked suffix')
                    witnesses += 1
    print('odd starts below', bound, 'lengths', *lengths)
    for r in hist:
        print('resolution', r, 'words', *(len(a) for a in hist[r]))
        print('resolution', r, 'nonmechanical starts', *missed[r])
    require(witnesses == sum(sum(row) for row in missed.values()), 'suffix tally')
    print('marked suffix witnesses', witnesses)
    chk.check('nonmechanical examples', witnesses > 0)
    if bound == 8192:
        chk.check('marked suffix count', witnesses == 9746)
        chk.check('distinct words', [list(map(len, hist[r])) for r in hist] == [
            [2, 3, 5, 10, 19, 38, 81],
            [2, 4, 7, 14, 26, 58, 130],
            [4, 7, 10, 17, 35, 77, 202],
        ])
        chk.check('nonmechanical starts', list(missed.values()) == [
            [0, 0, 1, 33, 174, 672, 1654],
            [0, 1, 8, 95, 393, 1062, 1881],
            [2, 13, 33, 117, 344, 893, 2370],
        ])


def debit_samples(chk: Checker, bound: int) -> None:
    # A stress test on actual disjoint date allocations inside finite words.
    cases = good_cases = 0
    for x in range(1, bound, 2):
        states = [x]
        odds = []
        while len(odds) < 24:
            if states[-1] & 1:
                odds.append(len(states) - 1)
            states.append(step(states[-1]))
        r = odds[-1] + 1
        while len(states) < r + 40:
            states.append(step(states[-1]))
        for l in range(13):
            prev = -1
            mass = good = out = F(0)
            for t in odds:
                y = states[t]
                n = max(0, lg_floor(y, 4 << l))
                j = t + n
                require(j > prev and j < len(states), 'date injection')
                prev = j
                mass += F(1, y)
                if 4 * states[j] > y:
                    good += F(1, y)
                elif j >= r:
                    out += F(1, y)
            require(out <= F(1, 4 << l), 'overhang')
            require(2 * good >= mass - 2 * out, 'debit')
            if mass >= F(2, 1 << l):
                require(good * 4 >= F(3, 1 << l), 'covered mass')
                good_cases += 1
            cases += 1
    chk.check('covered scales', good_cases > 0 and cases == 13 * (bound // 2))
    if bound == 4096:
        chk.check('coverage counts', (cases, good_cases) == (26624, 21447))


def main() -> int:
    """Run the checks in the selected ranges."""
    args = evidence_parser(__doc__ or 'Check carry words and separation.').parse_args()
    chk = Checker()
    if args.quick:
        print('Quick mode uses starts below 256 and every separation cell.')
    separation(chk)
    clock_samples(chk, 256 if args.quick else 8192)
    debit_samples(chk, 256 if args.quick else 4096)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
