"""Check the finite counts in L15337, using exact integers and fractions.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15337_band_visits_at_every_depth/evidence/main.py
Both modes need the standard library and tools only. Both check the class
coefficients and the strict powers for the two blocks of shortcut steps.
The full mode also checks 40 intervals, the infinite tail majorant at ten
ternary digits, five exceptional progressions, and both sides at 9/128.
Allow about three CPU seconds, less than one with --quick.
The reduction to these finite checks and the limit arguments are in the
proof. Neither mode iterates an infinite orbit.
"""

from __future__ import annotations

from fractions import Fraction as F
from functools import cache
from itertools import pairwise
from math import comb

from tools import Checker, evidence_parser

E, H = 10, 48
Q, U = 3**E, 2 * 3 ** (E - 1)
EDGE = F(9, 128)
ROWS = {
    EDGE: (F(1, 200), F(1, 12)),
    F(9, 32): (F(17, 100), F(5, 64)),
    F(1, 2): (F(7, 25), F(1, 16)),
}
# Number of lifts visited in I_9 and a lower bound on the infinite missed fraction.
LINE = {
    223: (2, F(3, 4)),
    709: (10, F(4, 9)),
    871: (16, F(2, 9)),
    1033: (8, F(4, 9)),
    1195: (2, F(7, 10)),
}
Table = dict[tuple[int, int], tuple[F, F, list[int]]]


def word_tables(checker: Checker, depth: int) -> tuple[Table, list[int]]:
    """Count two starting digits, reducing the output modulo min(3^(k+1), Q)."""
    moduli = [min(3 ** (k + 1), Q) for k in range(depth + 1)]
    old = [[0] * p for p in moduli]
    old[0] = [0, 1, 1]
    sums = [0] * Q if depth == E else []
    spans = {(0, 0): (F(1), F(3, 2), old[0])}
    totals = True
    erased = True
    for h in range(1, H + 1):
        new = [[0, 0, 0]]
        for k in range(1, depth + 1):
            p = moduli[k]
            # Extend the last gap by one or append a new gap one.
            row = [old[k][2 * a % p] for a in range(p)]
            for a, n in enumerate(old[k - 1]):
                if n:
                    row[(3 * a + 1) * ((p + 1) // 2) % p] += n
            totals &= sum(row) == 2 * comb(h - 1, k - 1)
            new.append(row)
            left = F(3**k, 2**h)
            right = 3 * left / 2
            if k <= 5 or (k < E and left <= 1 and right >= EDGE):
                spans[k, h] = (left, right, row)
        if depth == E:
            erased &= all(n % 2 == 0 for n in new[E])
            for a, n in enumerate(new[E]):
                sums[a] = 4 * sums[a] + n // 2
        old = new
    checker.check('The row sums are twice the composition counts', totals)
    checker.check(
        'The duration cutoffs cover the class counts and all short intervals',
        H >= 2 * 5 + 38 and 24 * 3 ** (E - 1) < 2**H,
    )
    if depth == E:
        checker.check(
            'Both initial digits lead to the same residue after ten gaps', erased
        )
    # Numerators of C_a over the common denominator 4^(H+1).
    return spans, [9 * Q * U * (n + 2 ** (H - 1)) for n in sums]


def admitted(masks: list[list[int]], a: int) -> bool:
    """Test whether at least one of the listed rows admits the target."""
    return any(row[a % len(row)] for row in masks)


def class_counts(checker: Checker, spans: Table) -> None:
    """Compute the increments of the terminal values for depths four to six."""
    mod = 3**6
    masses = []
    for n in (4, 5, 6):
        total = F(0)
        for a in range(mod):
            if a % 3 == 0:
                continue
            intervals = [(F(0), F(1, 2**38))]
            for (k, h), (left, right, row) in spans.items():
                if k < n and h < 2 * k + 39 and row[a % len(row)]:
                    intervals.append((left, right))
            end = F(0)
            for left, right in sorted(intervals):
                total += max(0, right - max(end, left))
                end = max(end, right)
        masses.append(total / (2 * mod))
    a, b, c = masses
    checker.check(
        'Full class coefficients at four and five returns',
        b - a == F(276395, 5308416) and c - b == F(337579, 10616832),
    )


@cache
def inverse(a: int, k: int, h: int) -> bool:
    """Check a single residue by removing the last gap, independently of the table."""
    if k == 0:
        return h == 0 and bool(a % 3)
    for g in range(1, h - k + 2):
        z = (a << g) - 1
        if z % 3 == 0 and z % 9 and inverse(z // 3 % (3**k), k - 1, h - g):
            return True
    return False


def small_crosscheck(checker: Checker, spans: Table) -> None:
    """Compare small rows with the direct inverse condition."""
    checker.check(
        'Every residue through five returns and duration eight agrees with inversion',
        all(
            bool(n) == inverse(a, k, h)
            for (k, h), (_, _, row) in spans.items()
            if h <= 8 and k <= 5
            for a, n in enumerate(row)
        ),
    )


def boundary(checker: Checker, spans: Table) -> None:
    """Check the exact small cutoffs, exceptional progressions and ideal endpoints."""
    surviving = set()
    margins = True
    for k in range(1, 10):
        for h in range(k, 2 * k + 5):
            slope = F(2**h, 3**k)
            ratio = EDGE * slope
            # Extremal prefix durations for h steps and k odd departures.
            low_offset = 3**k - 2**k
            high_offset = 3 ** (k - 1) + 2 ** (h - k + 1) * (
                3 ** (k - 1) - 2 ** (k - 1)
            )
            lo = F(2**h * 223 - high_offset, 3**k)
            hi = F(2**h * 223 - low_offset, 3**k)
            start = F(128 * 223 - 5, 9)
            if (ratio < 1 and hi < start) or (ratio > F(3, 2) and lo >= 3 * start / 2):
                continue
            surviving.add((k, h))
            if k >= 3:
                margins &= 1 < ratio < F(3, 2) and start <= lo <= hi < 3 * start / 2
    checker.check(
        'Affine margins on the equality line',
        margins and surviving == {(1, 6), (2, 7), (3, 9), (5, 12), (7, 15), (8, 17)},
    )
    checker.check(
        'The lower endpoint allows first gap one only',
        {g for g in range(1, 7) if (2 - 2**g) % 9 == 0} == {1},
    )
    small = True
    for y, x, gaps in [
        (7, 131, (1, 4, 4)),
        (61, 1025, (2, 2, 2, 2, 4)),
        (115, 2179, (1, 4, 4)),
        (169, 3203, (1, 4, 4)),
    ]:
        scale = (128 * y - 5) // 9
        small &= x % 2 == 1 and x % 3 != 0 and scale <= x < F(3 * scale, 2)
        for gap in gaps:
            z = 3 * x + 1
            small &= z % 2 ** (gap + 1) == 2**gap
            x = z >> gap
        small &= x == y
    checker.check('Four targets below the main margin have the stated witnesses', small)
    right = {(k, h): row for (k, h), (lo, hi, row) in spans.items() if lo <= EDGE < hi}
    checker.check(
        'Short intervals on the right, including the test at k = 9',
        set(right) == surviving - {(1, 6)},
    )
    early = [row for (k, _), row in right.items() if k <= 6]
    mod = 3**9
    misses = {a for a in range(mod) if a % 3 and not admitted(list(right.values()), a)}
    checker.check(
        'Exactly 97 right survivors at I_9, all on the equality progression',
        len(misses) == 97 and all(a % 9 == 7 for a in misses),
    )
    checker.check(
        'Exactly five progressions at I_7',
        {a for a in range(7, 1458, 18) if not admitted(early, a)} == set(LINE),
    )
    checker.check(
        'The five I_9 counts over 27 lifts',
        all(
            sum((y + 1458 * i) % mod not in misses for i in range(27)) == j
            for y, (j, _) in LINE.items()
        ),
    )
    checker.check(
        'At 223 the word with seven gaps and duration fifteen is absent',
        not inverse(223, 7, 15),
    )
    left_masks = [row for lo, hi, row in spans.values() if lo < EDGE <= hi]
    left = {a for a in range(mod) if a % 3 and not admitted(left_masks, a)}
    checker.check('The two left survivors through eight returns', left == {7061, 7790})
    history = []
    for k in range(9, 14):
        left = {a + b * 3**k for a in left for b in range(3)}
        for h in range(k, 2 * k + 5):
            if F(3**k, 2**h) < EDGE <= F(3 ** (k + 1), 2 ** (h + 1)):
                left = {a for a in left if not inverse(a, k, h)}
        history.append(len(left))
    checker.check(
        'All left survivors disappear through thirteen returns',
        history == [6, 2, 6, 2, 0],
    )


def omissions(checker: Checker, spans: Table, costs: list[int]) -> None:
    """Use v squared for a minimum and v times w for a lower bound on the mean."""
    cuts = (
        {p for lo, hi, _ in spans.values() for p in (lo, hi) if EDGE < p < 1}
        | set(ROWS)
        | {F(1)}
    )
    checker.check('Exactly forty cells', len(cuts) == 41)
    bounds = []
    for v, w in pairwise(sorted(cuts)):
        masks = [row for lo, hi, row in spans.values() if lo <= v < hi]
        eligible = {a: costs[a] for a in range(Q) if a % 3 and not admitted(masks, a)}
        means = []
        for t in (v * v, v * w):
            num, den = t.numerator * 4 ** (H + 1), t.denominator
            means.append(
                F(sum(max(0, num - den * c) for c in eligible.values()), U * num)
            )
        bounds.append((v, w, *means))
        if v == EDGE:
            num, den = EDGE.numerator**2 * 4 ** (H + 1), EDGE.denominator**2
            pooled = F(0)
            for y, (j, lower) in LINE.items():
                lifts = [(y + 1458 * i) % Q for i in range(81)]
                hit = sum(a not in eligible for a in lifts)
                val = F(
                    sum(
                        max(0, num - den * eligible[a]) for a in lifts if a in eligible
                    ),
                    81 * num,
                )
                checker.check(
                    f'At {y} the missed fraction exceeds {lower}',
                    hit == 3 * j and val > lower,
                )
                pooled += val / 81
            checker.check(
                'On the entire equality progression the missed fraction exceeds 1/31',
                pooled > F(1, 31),
            )
    for b, (rate, mass) in ROWS.items():
        low = min(u for v, _, u, _ in bounds if v >= b)
        area = sum((w - v) * s / 3 for v, w, _, s in bounds if v >= b)
        checker.check(
            f'From {b} local fraction above {rate} and integrated count above {mass}',
            low > rate and area > mass,
        )


def tail_and_moments(checker: Checker) -> None:
    """Check the integer inequalities for the analytic bounds."""
    checker.check(
        'The two choices of inverse gap use the stated powers of two',
        {pow(2, b, 27) for b in range(1, 19)} == {a for a in range(27) if a % 3}
        and pow(2, 18, 81) == 28
        and 9 * (2**36 + 3) < 2**40,
    )
    checker.check(
        'The exponent log2(1 + 3^(2/5)) is strictly below 811/600',
        194**5 > 9 * 125**5 and 319**600 < 2**811 * 125**600,
    )
    upper = F(811, 600)
    split = F(47, 48)
    goal = F(24, 25)
    checker.check(
        'The high images, small images, and intermediate times admit the power 24/25',
        upper - F(2, 5) * split == goal
        and split * F(5, 7) * upper == F(38117, 40320) < goal
        and 2 * split - 1 == F(23, 24) < goal,
    )
    checker.check(
        'The early ratio has thirteenth power below one half',
        17321**2 > 3 * 10**8 and 14142**2 < 2 * 10**8 and 2 * 17321**13 < 18284**13,
    )
    checker.check(
        'The finite and geometric errors at floor(3L/5) admit the power 24/25',
        3**5 < 2**8
        and F(3, 5) * F(8, 5) == goal
        and 1 - F(3, 5) * F(1, 13) == F(62, 65) < goal,
    )


def main() -> int:
    """Run the exact checks of the arithmetic used in the proof."""
    args = evidence_parser('Check the finite calculations of L15337.').parse_args()
    checker = Checker()
    spans, costs = word_tables(checker, 5 if args.quick else E)
    small_crosscheck(checker, spans)
    class_counts(checker, spans)
    tail_and_moments(checker)
    if args.quick:
        print('Quick mode skips the endpoint and infinite omission bounds.')
    else:
        boundary(checker, spans)
        omissions(checker, spans, costs)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
