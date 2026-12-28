"""Check finite length polynomials on odd starts and an altered cycle.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16022_reading_adjacent_coefficients_of_length_polynomials/evidence/main.py
Use exact integer comparisons and rational weights on the first 2048
odd starts, reduced to 64 with --quick. Both modes add four test
starts and check every rotation of the altered cycle. Expect a
few seconds or less. No limit law follows from these checks.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from itertools import pairwise
from math import prod

from tools import Checker, evidence_parser


def numerator(u: int, changed: bool) -> int:
    """Give the odd numerator."""
    return 3 * u + (35 if changed and u == 1201 else 1)


def cut(x: int, changed: bool) -> tuple[int, int]:
    """Take the first minimizing date by exact sixteenth powers."""
    limit = 16 * x.bit_length()
    best, v = x**16, x
    depth = count = 0
    for t in range(1, limit + 1):
        if x % 2:
            count += 1
            x = numerator(x, changed)
        x //= 2
        value = x**16 << t
        if value < best:
            best, v, depth = value, x, count
    return depth, v


def length_marks(
    check: Checker, v: int, m: int, changed: bool
) -> tuple[list[int], list[int]]:
    """Check the lift against odd returns and compute both sets of marks."""
    lifted = [v]
    odds = [v]
    for _ in range(2 * m):
        y = lifted[-1]
        d = y & -y
        lifted.append(3 * y + d * (35 if changed and y == 1201 * d else 1))
        u = numerator(odds[-1], changed)
        odds.append(u // (u & -u))
        y = lifted[-1]
        check.check('odd part', y == (y & -y) * odds[-1])

    bits = [2 + x.bit_length() - y.bit_length() for x, y in pairwise(lifted)]
    check.check('binary lengths', set(bits) <= {0, 1})
    marks = []
    for t in range(m):
        triple = t >= 3 and not any(bits[t - 3 : t])
        if triple:
            check.check(f'forced hit for {v}, {t}', odds[t] == 1 and not any(bits[t:]))
        marks.append(int(t % 2 == 0 or triple))

    if not m % 2:
        for j in (1, 2):
            last = m + 1 - 2 * j
            check.check(
                f'last {j} odd marks for {v}',
                (sum(marks) >= m // 2 + j) == (not any(bits[last - 3 : last])),
            )

    # Evaluate the common phase before flooring by integer division.
    h = (3**m).bit_length() - m
    counts = []
    for t in range(m + 1):
        a = lifted[m + t] << (h + m)
        b = (lifted[m] * 3**m) << t
        counts.append((a // b).bit_length() - 1)
    jumps = [y - x for x, y in pairwise(counts)]
    check.check('binary clock', not counts[0] and set(jumps) <= {0, 1})
    a = prod(numerator(u, changed) for u in odds[m : 2 * m])
    b = prod(3 * u for u in odds[m : 2 * m])
    check.check('correction product', sum(jumps) == h + (a // b).bit_length() - 1)
    return marks, jumps


def check_rows(check: Checker, changed: bool, quick: bool) -> None:
    """Group by first minimum and compare both polynomials coefficient by coefficient."""
    controls = (1201, 626331, 837799, 1117065)
    starts = sorted({*range(1, 129 if quick else 4097, 2), *controls})
    paths = {x: cut(x, changed) for x in starts}
    rows = defaultdict(Fraction)
    for x, pair in paths.items():
        rows[pair] += Fraction(1, x)
    heads = {v for _, v in rows}
    check.check('odd heads', all(v % 2 for v in heads))
    check.check('nonunit head', paths[626331] == (0, 626331))
    check.check('unit head', paths[837799] == (0, 837799))
    check.check('strict arrival', paths[1117065] == (1, 837799))
    windows = (6, 7, 16) if quick else (6, 7, 8, 16, 31, 32, 64)
    tables = 0
    for m in windows:
        rules = {v: length_marks(check, v, m, changed) for v in heads}
        for low in (0, 1) if quick else (0, 1, 3, 8, 13):
            n = low + m - 1
            for method in (0, 1):
                direct = [Fraction() for _ in range(m)]
                grouped = [Fraction() for _ in range(m)]
                for x, (i, v) in paths.items():
                    if low <= i <= n:
                        t = n - i
                        word = rules[v][method]
                        if word[t]:
                            direct[sum(word[:t])] += Fraction(1, x)
                for v in heads:
                    dates = [t for t, bit in enumerate(rules[v][method]) if bit]
                    for degree, t in enumerate(dates):
                        grouped[degree] += rows.get((n - t, v), Fraction())
                check.check(f'row {changed}, {m}, {low}, {method}', grouped == direct)
                tables += 1
    check.check('complete table grid', tables == (12 if quick else 70))
    print('Changed, starts, heads, tables', changed, len(starts), len(heads), tables)


def check_cycle(check: Checker) -> None:
    """Rotate the altered cycle, including the coincidence with the escape rank."""
    x = 1201
    cycle = []
    for _ in range(41):
        cycle.append(x)
        y = numerator(x, True)
        x = y // (y & -y)
    check.check('altered period', x == 1201 and len(set(cycle)) == 41)
    for v in cycle:
        y = v
        for _ in cycle:
            d = y & -y
            y = d * numerator(y // d, True)
        check.check(f'period multiplier at {v}', y == v << 65)
        gate, slope = length_marks(check, v, 82, True)
        check.check(f'no marked odd date at {v}', sum(gate) == 41)
        check.check(f'cycle slope at {v}', sum(slope) == 48)
    check.check('coincidence at 82', (3**82).bit_length() - 82 == 48)


def main() -> int:
    """Test both maps and all rotations."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    check_cycle(check)
    for changed in (False, True):
        check_rows(check, changed, args.quick)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
