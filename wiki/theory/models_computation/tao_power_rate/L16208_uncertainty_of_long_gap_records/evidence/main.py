"""Check L16208 on coding and classification.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16208_uncertainty_of_long_gap_records/evidence/main.py

Allow a few seconds. Check native codes for odd starts through 199,
104 windows of lengths through 13 from 27, the 200 integral cells
and all 37 edited chains. Use --quick for starts through 29 and fewer
window lengths. Finite samples do not establish asymptotic bounds.
Use exact Python integers and fractions, the repository checker and
the local gap_records helper in L16206. No external files are needed.
"""

from __future__ import annotations

import sys
from collections import Counter
from fractions import Fraction as F
from math import prod
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(
    0,
    str(
        Path(__file__)
        .resolve()
        .parents[2]
        .joinpath('L16206_contraction_for_random_gaps', 'evidence', 'util')
    ),
)
from gap_records import check, probabilities, record, step, v2


def escape_controls(chk: Checker) -> None:
    """Test the forced edits and congruences on finite prefixes."""
    links = edits = chains = visible = 0
    for q in [-1] + [w << s for w in (3, 9, 15, 75) for s in range(9)]:
        s = v2(abs(q))
        m = 2 << s
        if q > 0:
            for a in (5, 7, 11, 13, 17, 23):
                hits = 0
                for j in range(m):
                    y = step(a) + j * q
                    for _ in range(s):
                        y = step(y)
                    hits += (y + 1) % m == 0
                check(hits == 1, 'link')
                links += 1
        x = 9 * m - 1
        sources, targets = [], []
        local = 0
        power = 1
        while q % (power * 3) == 0:
            power *= 3
        for _ in range(128):
            check((x + 1) % m == 0 and x % 3, 'readiness')
            z = step(x)
            y = z + q * (((x + 1) // m) & 1)
            check((y + 1) % m == 0 and y % 3 and 3 * y >= 4 * x, 'chain')
            check((y - z) % q == 0 and (y - z) % power == 0, 'output residue')
            sources.append(z)
            targets.append(y)
            local += y != z
            if local % 3:
                mod = 3 * power
                check(sum(targets) - sum(sources) == local * q, 'total edit')
                check(
                    Counter(y % mod for y in targets)
                    != Counter(z % mod for z in sources),
                    'edited marginals',
                )
                visible += 1
            x = y
        check(local > 0, 'no edits')
        edits += local
        chains += 1
    chk.check(
        'edited chains, preliminary links, edits and visible prefixes',
        (chains, links, edits, visible) == (37, 216, 2367, 3203),
    )


def window_tests(
    xs: list[int], ys: list[int], gaps: list[int], prob: list[F], depth: int, limit: int
) -> int:
    """Price distinct windows with the geometric prior of parameter two thirds."""
    tests = 0
    for length in range(1, limit + 1):
        size = length + depth
        weights = {}
        for i in range(depth, len(xs) - length + 1):
            if ys[i + length - 1] >= 3**size:
                continue
            word = tuple(gaps[i - depth : i + length])
            check(word not in weights, 'unique window')
            record = prod(F(2, 3**g) for g in word[:depth])
            weights[word] = record * prod(prob[i : i + length])
        w = len(weights)
        if w:
            check(sum(weights.values()) <= 1, 'window probability')
            check(w**w * prod(weights.values()) <= 1, 'window inequality')
            tests += 1
    return tests


def check_codes(chk: Checker, quick: bool) -> None:
    """Compare terminal residues for equal words and price windows from 27."""
    limit = 29 if quick else 199
    length = 4 if quick else 13
    windows = 0
    for x0 in range(1, limit + 1, 2):
        xs, ys, gaps, _ = record(x0)
        n = len(xs)
        if x0 == 27:
            for k in range(1, 9):
                prob = probabilities(xs, gaps, k)
                windows += window_tests(xs, ys, gaps, prob, k - 1, length)
        for width in range(1, min(10, n) + 1):
            code = {}
            for i in range(width, n + 1):
                w = tuple(gaps[i - width : i])
                end = ys[i - 1] % (3**width)
                check(code.setdefault(w, end) == end, 'ternary code')
    chk.check(
        f'ternary codes through start {limit}, {windows} nonempty window tests',
        windows == 8 * length,
    )


def arithmetic(chk: Checker) -> None:
    """Check the height and classification constants with integers."""
    for r in range(30):
        value = r - r // 2 - r // 3 - r // 5 + r // 30
        check(value >= int(1 <= r < 6), 'factorial valuation')
    check((2**15 * 3**10 * 5**6) ** 10 < 2**399 * 30**10, 'factorial exponent')
    upper = []
    for k in range(200, 400):
        p = prod(
            max(abs(a * k - b * 100), abs(a * (k + 1) - b * 100)) ** j
            for a, b, j in ((1, 2, 2), (1, 3, 3), (1, 4, 2), (5, 12, 1))
        )
        check(288 * p < k**4 * 100**4, 'integral upper bound')
        upper.append(F(p, k**4 * 100**4))
    chk.check('largest cell bound', max(upper) == upper[364 - 200] == F(441045, 127848448))
    check(512 * 160**2 * 60**3 * 39**2 * 600 > 361**4 * 100**4, 'integral lower')
    check(5**2 * 6**3 * 7**2 * 27 < (1 << 17) * 3**4, 'coefficient height')
    check(288**75 > 2**611 and 26 * 3 < 16 * 5, 'log margins')
    check(3**200 < 2**317 and 317**3 < 4 * 200**3, 'geometric constant')
    check(
        3**6309 < 2**10000 and 10000**10000 < 2**9500 * 6309**6309 * 3691**3691,
        'critical entropy',
    )
    chk.check(
        'quadratic envelope and one error in 200',
        3**50 > 2**79 and 200**200 < 2**10 * 199**199,
    )


def main() -> int:
    """Run the selected finite checks."""
    args = evidence_parser(__doc__ or 'Check gap records.').parse_args()
    chk = Checker()
    check_codes(chk, args.quick)
    arithmetic(chk)
    escape_controls(chk)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
