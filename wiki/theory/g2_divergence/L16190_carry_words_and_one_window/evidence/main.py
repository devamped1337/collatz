"""Check carry words, shifted dates and controls on the shortcut rule.

Allow tens of seconds. The repository checker uses integers,
exact fractions and the shortcut and logarithm routines in L16188.
All seven control groups are embedded. Check odd cycles for the
three alternate adders, the rational starts, the multiplier five
and the ordinary return at one. The other traces include 513
distinct sites from seven under the multiplier five, three edited
laps from 445 and the fixed trap with its 162-step native return.
Also check 216 links, 37 fast chains of 128 steps and six linear
chains of 4096 steps.

For odd starts through 8191 check resolutions 1, 2 and 5 at
lengths 1, 2, 3, 5, 8, 13 and 21. Compare the spread of prefix
errors using ratios. Check all 9746 nonmechanical cases for a
changed suffix. Check both windows through the next odd site
using the thousandth power comparison. Through start 4095
check 24 odd dates at each of thirteen dyadic scales. Count
the overhang and check the covered mass.

With '--quick' use odd starts through 255 in both samples and
retain all controls and window constants. These finite tests
do not prove a language bound, escape or convergence.

Run from the repository root with
uv run --no-sync python wiki/theory/g2_divergence/L16190_carry_words_and_one_window/evidence/main.py
"""

import sys
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(
    0,
    str(
        Path(__file__)
        .resolve()
        .parents[2]
        .joinpath('L16188_translated_intervals_on_disjoint_paths', 'evidence', 'util')
    ),
)
from open_paths import M, check, lg_floor, logs, step


def controls():
    # Local fixtures reproduce the seven oracle groups without a file dependency.
    laps = 0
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
                check(
                    x > 0 and x.numerator & 1 and x.denominator & 1 and x not in seen,
                    'odd cycle',
                )
                seen.add(x)
                y = a * x + c
                g = (y.numerator & -y.numerator).bit_length() - 1
                check(g == int(char), 'gaps')
                S += g
                errors.add(y - 3 * x - 1)
                x = y * F(1, 1 << g)
            check(x == start, 'return')
            p = len(gaps)
            D = (1 << S) - 3**p
            check((D < 0) == (c < 0), 'sign')
            check(
                (errors == {0} and all(v.denominator == 1 for v in seen))
                == (title == 'native'),
                'native test',
            )
            if start == 1 and c == 5:
                check(1 << S > 2 * 3**p, 'non-ceiling control')
            laps += 1
    x = 7
    seen = set()
    for _ in range(513):
        check(x not in seen, 'finite 5x+1 trace')
        seen.add(x)
        x = (5 * x + 1) >> 1 if x & 1 else x >> 1
    check(len(seen) == 513, 'distinct sites')
    check(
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
            if z != step(x):
                errors.append(2 * (z - step(x)))
            x = z
        check(
            x == 445 and len(set(lap)) == 27 and next(t for t in lap[1:] if t & 1) == y,
            'relaxed return',
        )
        check(sum(t & 1 for t in lap) == 17 and errors == [err], 'relaxed totals')
    trap = 10**12 + 3

    def tamper(x):
        return trap if x == trap else step(x)

    check(
        tamper(27) == 41
        and tamper(trap) == trap
        and 2 * trap - 3 * trap - 1 == -trap - 1,
        'trap',
    )
    x = trap
    for _ in range(162):
        check(x != 1, 'early trap return')
        x = step(x)
    check(x == 1, 'native trap trace')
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
                check(hits == 1, 'fast link')
                links += 1
        x = m * 1001 - 1
        if x % 3 == 0:
            x += 2 * m
        start_edits = edits
        for _ in range(128):
            check(x % 3 and (x + 1) % m == 0, 'fast readiness')
            z = step(x)
            y = z + q * (((x + 1) // m) & 1)
            check(y % 3 and (y + 1) % m == 0 and 3 * y >= 4 * x, 'fast growth')
            check((y - z) % q == 0 and 2 * y - 3 * x - 1 in (0, 2 * q), 'fast edits')
            edits += y != z
            x = y
        check(edits > start_edits, 'unchanged fast tail')
        chains += 1
    return laps, links, chains, edits


def slow_controls():
    edges = 0
    for modulus in (3, 6, 9, 12, 48, 75):
        first = 2 * modulus * (M + 1) - 1
        x = first
        for _ in range(4096):
            y = x + 2 * modulus
            check(x & 1 and x % 3 and (y - step(x)) % modulus == 0, 'slow unit')
            check(2 * y - 3 * x - 1 == 4 * modulus - x - 1 < 0, 'slow residual')
            x = y
            edges += 1
        check(x == first + 8192 * modulus, 'linear chain')
    return edges


def constants():
    ll, lh = logs(3)
    al, ah = logs(2)
    check(1584 * lh < 1000 * al and 1000 * ah < 1585 * ll, 'theta')
    check(53 * al > 84 * lh and 53 * ah < F(84004, 1000) * ll, 'grid')
    check(lh < F(694, 1000), 'ln2')
    check(F(1585 + 276, 1000) + F(1, 8) < 2, 'zero window')
    check(3 * F(1, 8) * 53 > 1 and F(1, 53) + F(4, 1000) < F(1, 8), 'grid mesh')
    check(F(5, 8) + F(276, 1000) < 1, 'one window')
    return F(1, 8) + F(1, 2) + F(54, 2 * M) < 1


def clock_samples(stop):
    lengths = (1, 2, 3, 5, 8, 13, 21)
    thresholds = {}
    for r in (1, 2, 5):
        nearest = F(2)
        for length in range(1, lengths[-1] + 1):
            u = 3 ** (length * r)
            v = 1 << (u.bit_length() - 1)
            nearest = min(nearest, F(u, v), F(2 * v, u))
            thresholds[r, length] = nearest
    witnesses = 0
    hist = {r: [set() for _ in lengths] for r in (1, 2, 5)}
    missed = {r: [0] * len(lengths) for r in hist}
    windows = [0, 0]
    for x in range(1, stop, 2):
        odd = [x]
        dates = [0]
        while len(odd) <= lengths[-1]:
            z = odd[-1]
            g = (3 * z + 1) & -(3 * z + 1)
            odd.append((3 * z + 1) // g)
            dates.append(dates[-1] + g.bit_length() - 1)
        for r in hist:
            lifted = [r * t + lg_floor(y**r, 9**r) for t, y in zip(dates, odd)]
            jumps = tuple(b - a for a, b in zip(lifted, lifted[1:]))
            for col, n in enumerate(lengths):
                hist[r][col].add(jumps[:n])
                # One intercept exists iff the spread of floor errors is below one.
                lo = hi = F(1)
                for i in range(1, n + 1):
                    ratio = F(1 << (lifted[i] - lifted[0]), 3 ** (r * i))
                    lo, hi = min(lo, ratio), max(hi, ratio)
                if hi >= 2 * lo:
                    missed[r][col] += 1
                    # Find a backwards floor error on a suffix with scaled
                    # correction at least half the minimum rotation distance.
                    witness = False
                    for i in range(n):
                        rot = 3 ** ((n - i) * r)
                        end = odd[n] ** r
                        predicted = r * dates[n] + lg_floor(end, 9**r * rot)
                        if predicted > lifted[i]:
                            prod = F(
                                end << (r * (dates[n] - dates[i])), odd[i] ** r * rot
                            )
                            if prod**2 >= thresholds[r, n]:
                                witness = True
                                break
                    check(witness, 'missing marked suffix')
                    witnesses += 1
            if r != 1:
                continue
            capped = False
            for j, jump in enumerate(jumps):
                y = odd[j]
                check(jump in (1, 2), 'native jump')
                if y >= 9:
                    check(jump == 1 + (y >= 12 << lg_floor(y, 9)), 'carry threshold')
                actual = odd[j + 1] << dates[j + 1]
                pure = x * 3 ** (j + 1)
                if capped or actual**1000 >= (pure**1000 << 276):
                    capped = True
                    continue
                a = x * 3**j
                p = lg_floor(a, 9)
                num = (a << max(0, -p)) ** 8
                den = (9 << max(0, p)) ** 8
                for bit, index in ((0, 0), (1, 4)):
                    if den << index <= num < den << (index + 1):
                        check(jump == bit + 1, 'forced bit')
                        windows[bit] += 1
    check(min(windows) > 0, 'nonempty probes')
    check(witnesses == sum(sum(row) for row in missed.values()), 'suffix tally')
    return {r: [len(a) for a in hist[r]] for r in hist}, missed, witnesses, windows


def debit_samples(stop):
    # A stress test on actual disjoint date allocations inside finite words.
    cases = good_cases = 0
    for x in range(1, stop, 2):
        states = [x]
        odds = []
        while len(odds) < 24:
            if states[-1] & 1:
                odds.append(len(states) - 1)
            states.append(step(states[-1]))
        r = odds[-1] + 1
        while len(states) < r + 40:
            states.append(step(states[-1]))
        for scale in range(13):
            prev = -1
            mass = good = out = F(0)
            for t in odds:
                y = states[t]
                n = max(0, lg_floor(y, 4 << scale))
                j = t + n
                check(j > prev and j < len(states), 'date injection')
                prev = j
                mass += F(1, y)
                if 4 * states[j] > y:
                    good += F(1, y)
                elif j >= r:
                    out += F(1, y)
            check(out <= F(1, 4 << scale), 'overhang')
            check(2 * good >= mass - 2 * out, 'debit')
            if mass >= F(2, 1 << scale):
                check(good * 4 >= F(3, 1 << scale), 'covered mass')
                good_cases += 1
            cases += 1
    check(good_cases > 0, 'covered scales')
    return cases, good_cases


def main() -> int:
    args = evidence_parser(__doc__ or 'Check carry words.').parse_args()
    chk = Checker()
    chk.check(
        'cycles, trap, three relaxed laps, links and fast chains',
        controls() == (13, 216, 37, 2267),
    )
    chk.check('six linear chains', slow_controls() == 6 * 4096)
    chk.check('grid and window comparisons', constants())
    counts, missed, witnesses, windows = clock_samples(256 if args.quick else 8192)
    debit = debit_samples(256 if args.quick else 4096)
    if args.quick:
        chk.check(
            'all resolutions and lengths',
            all(min(row) > 0 for row in counts.values()) and witnesses > 0,
        )
        chk.check('both windows', min(windows) > 0)
        chk.check('shifted dates', debit[0] == 128 * 13 and debit[1] > 0)
    else:
        chk.check(
            'carry word counts',
            counts
            == {
                1: [2, 3, 5, 10, 19, 38, 81],
                2: [2, 4, 7, 14, 26, 58, 130],
                5: [4, 7, 10, 17, 35, 77, 202],
            },
        )
        chk.check(
            'nonmechanical counts',
            missed
            == {
                1: [0, 0, 1, 33, 174, 672, 1654],
                2: [0, 1, 8, 95, 393, 1062, 1881],
                5: [2, 13, 33, 117, 344, 893, 2370],
            },
        )
        chk.check('marked suffixes', witnesses == 9746)
        chk.check('zero and one windows', windows == [9049, 8610])
        chk.check('shifted dates and covered scales', debit == (26624, 21447))
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
