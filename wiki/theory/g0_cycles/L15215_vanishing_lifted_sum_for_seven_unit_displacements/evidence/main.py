"""Check the vanishing gap integers of L15215 with exact integers.

Run from the repository root with

    nice -n 19 uv run --no-sync python <claim folder>/evidence/main.py

where the claim folder is the one that holds this evidence folder.

The program uses the standard library and the shared checker. It
recomputes the example at (11,18), the family at (8+3n,13+5n) with its
companions, the census of lists with entries in {-1,0,1} and the
census of lists with three unit changes. The census reduction uses
L15013 (i): a vanishing gap integer forces q = 1 when h ell = 1 mod k.
A direct sweep of every gap, which does not use that reduction, covers
the smaller pairs.
The full run takes about half a minute of processor time and --quick a
few seconds; a loaded machine takes longer.
"""

from __future__ import annotations

import sys
from collections.abc import Callable, Iterable
from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd

from tools import Checker, evidence_parser

# 4 * 2^x for the exponents that occur with entries in {-1, 0, 1}
FOUR_TIMES = {-2: 1, -1: 2, 0: 4, 1: 8}
PREFIX = (0, -1, -1, -1, 0, -1, 0, 1)
COMPANION_PREFIX = (1, 0, 1, 1, -1, -1, -1, 0, -1, 0, 1)


def _pairs(k_min: int, k_max: int) -> list[tuple[int, int]]:
    """List the coprime pairs with k_min <= k <= k_max and k < ell < 2k."""
    return [
        (k, ell)
        for k in range(k_min, k_max + 1)
        for ell in range(k + 1, 2 * k)
        if gcd(k, ell) == 1
    ]


def _floors(k: int, ell: int) -> list[int]:
    """Return E_t = floor(t ell / k) for 0 <= t <= 2k."""
    return [t * ell // k for t in range(2 * k + 1)]


def _coefficients(k: int, ell: int, d: tuple[int, ...]) -> list[int]:
    """Return B_t = 4 (2^d_t - 2^(d_(t-h) - chi_t)) with h ell = 1 mod k."""
    h = pow(ell, -1, k)
    return [FOUR_TIMES[d[t]] - FOUR_TIMES[d[(t - h) % k] - (t == 0)] for t in range(k)]


def _gap_integers(k: int, ell: int, d: tuple[int, ...]) -> list[tuple[int, int, int]]:
    """Return (s, G, M) for every gap between marks at the nonzero B_t."""
    floors = _floors(k, ell)
    coefficients = _coefficients(k, ell, d)
    marks = [t for t in range(k) if coefficients[t]]
    rows = []
    for index, s in enumerate(marks):
        distance = (s - marks[index - 1]) % k or k
        value = 0
        for i in range(k - distance + 1):
            value = 3 * value + coefficients[(s + i) % k] * 2 ** (
                floors[s + i] - floors[s]
            )
        rows.append((s, distance, value))
    return rows


def _orbit(k: int, ell: int, d: tuple[int, ...]) -> tuple[list[int], list[Fraction]]:
    """Return the gaps e_t and the periodic rational states x_t."""
    floors = _floors(k, ell)
    heights = [floors[t] + d[t % k] for t in range(k)] + [ell + d[0]]
    gaps = [heights[t + 1] - heights[t] for t in range(k)]
    start = sum(
        Fraction(3 ** (k - 1 - t)) * Fraction(2) ** (heights[t] - heights[0])
        for t in range(k)
    )
    states = [start / (2**ell - 3**k)]
    for gap in gaps:
        states.append((3 * states[-1] + 1) / Fraction(2) ** gap)
    return gaps, states


def _odd_part(n: int) -> int:
    """Remove all factors two."""
    while n % 2 == 0:
        n //= 2
    return n


def _check_example(checker: Checker) -> None:
    """Recompute every number of part 2 at (11,18)."""
    k, ell = 11, 18
    d = (0, -1, -1, -1, 0, -1, 0, 1, 1, 0, 1)
    denominator = 2**ell - 3**k
    h = pow(ell, -1, k)
    checker.check(
        'D = 84997, h = 8, b = 13, nu = 1',
        (denominator, h, h * ell // k, h * ell % k) == (84997, 8, 13, 1),
    )
    checker.check(
        'B_t at c = 4',
        _coefficients(k, ell, d) == [3, -2, 0, -2, -4, -6, 0, 0, 4, 2, 6],
    )
    rows = _gap_integers(k, ell, d)
    checker.check(
        'gap integers in multiples of D',
        [(s, g, Fraction(m, denominator)) for s, g, m in rows]
        == [
            (0, 1, 3),
            (1, 1, 6),
            (3, 2, 2),
            (4, 1, 4),
            (5, 1, 2),
            (8, 3, 0),
            (9, 1, 2),
            (10, 1, 2),
        ],
        repr(rows),
    )
    terms = [4 * 3**8, 2 * 3**7 * 2, 6 * 3**6 * 2**3, 3 * 3**5 * 2**5, -2 * 3**4 * 2**6]
    terms += [-2 * 3**2 * 2**9, -4 * 3 * 2**11, -6 * 2**13]
    checker.check(
        'the displayed nine-term sum',
        sum(t for t in terms if t > 0) == 93_312 == -sum(t for t in terms if t < 0),
    )
    gaps, states = _orbit(k, ell, d)
    checker.check('gaps', gaps == [0, 2, 1, 3, 1, 2, 3, 2, 0, 3, 1])
    checker.check(
        'states return to 8 and q = 1',
        states == [8, 25, 19, 29, 11, 17, 13, 5, 4, 13, 5, 8]
        and _odd_part(states[0].denominator) == 1,
    )
    positive = sum(max(b, 0) for b in _coefficients(k, ell, d))
    checker.check(
        'the size test of L15013 (i) fails at every gap (W = 15)',
        positive == 15
        and all(3**g * denominator <= 2 * positive * 2**ell for _, g, _ in rows),
    )


def _check_family(checker: Checker, largest: int) -> None:
    """Test each formula of the proof of part 1 for 1 <= n <= largest."""
    bad = []
    for n in range(1, largest + 1):
        k, ell = 8 + 3 * n, 13 + 5 * n
        d = PREFIX + (1, 0, 1) * n
        floors = _floors(k, ell)
        rows = _gap_integers(k, ell, d)
        gaps, states = _orbit(k, ell, d)
        expected_states = [8, 25, 19, 29, 11, 17] + [13, 5, 4] * n + [13, 5, 8]
        tests = (
            gcd(k, ell) == 1 and k < ell < 2 * k and 5 * k - 3 * ell == 1,
            pow(ell, -1, k) == k - 3,
            all(floors[t] == -(-5 * t // 3) - 1 for t in range(1, k + 1)),
            _coefficients(k, ell, d)
            == [3, -2, 0, -2, -4, -6] + [0] * (3 * n - 1) + [4, 2, 6],
            [(s, g) for s, g, m in rows if m == 0] == [(k - 3, 3 * n)],
            max(g for s, g, m in rows if s != k - 3) == 2,
            [floors[k - 3 + i] - floors[k - 3] for i in range(9)]
            == [0, 1, 3, 5, 6, 8, 9, 11, 13],
            gaps == [0, 2, 1, 3, 1, 2, 3, 2] + [0, 3, 2] * (n - 1) + [0, 3, 1],
            states == expected_states and gaps.count(0) == n + 1,
            sum(entry != 0 for entry in d) == 5 + 2 * n,
        )
        if not all(tests):
            bad.append((n, tests))
    checker.check(f'family formulas for 1 <= n <= {largest}', not bad, repr(bad[:2]))


def _check_companions(checker: Checker, largest: int) -> None:
    """Test the shift, the gaps and the return 4 of the companion lists."""
    bad = []
    for n in range(1, largest + 1):
        k, ell = 8 + 3 * n, 13 + 5 * n
        d = PREFIX + (1, 0, 1) * n
        companion = COMPANION_PREFIX + (1, 0, 1) * (n - 1)
        gaps, _ = _orbit(k, ell, d)
        companion_gaps, states = _orbit(k, ell, companion)
        expected_states = [4, 13, 5, 8, 25, 19, 29, 11, 17] + [13, 5, 4] * n
        tests = (
            companion == tuple(d[t - 3] + (t == 3) for t in range(k)),
            companion_gaps == gaps[-3:] + gaps[:-3],
            states == expected_states,
        )
        if not all(tests):
            bad.append((n, tests))
    checker.check(
        f'companions return to 4 for 1 <= n <= {largest}', not bad, repr(bad[:2])
    )


def _closing_lists(k: int, ell: int) -> list[tuple[int, ...]]:
    """Find the q = 1 lists with entries in {-1,0,1} by matching two halves."""
    modulus = abs(2**ell - 3**k)
    weights = [3 ** (k - 1 - t) << (t * ell // k) for t in range(k)]
    half = k // 2
    left: dict[int, list[tuple[int, ...]]] = {}
    for head in product((-1, 0, 1), repeat=half):
        residue = sum(weights[t] << (head[t] + 1) for t in range(half)) % modulus
        left.setdefault(residue, []).append(head)
    found = []
    for tail in product((-1, 0, 1), repeat=k - half):
        residue = (
            sum(weights[half + t] << (tail[t] + 1) for t in range(k - half)) % modulus
        )
        found.extend(head + tail for head in left.get(-residue % modulus, ()))
    return found


def _check_census(checker: Checker, k_max: int) -> None:
    """Find the q = 1 lists with entries in {-1,0,1} and test every gap."""
    counts = {}
    zeros = set()
    for k, ell in _pairs(3, k_max):
        found = _closing_lists(k, ell)
        if found:
            counts[k, ell] = len(found)
        for d in found:
            zeros.update(
                (k, ell, d, s, g) for s, g, m in _gap_integers(k, ell, d) if m == 0
            )
    expected_counts = {
        (3, 5): 5,
        (5, 8): 20,
        (7, 11): 6,
        (8, 13): 4,
        (9, 14): 2,
        (11, 18): 2,
        (12, 19): 89,
    }
    expected_counts.update({(14, 23): 2, (17, 27): 12, (17, 28): 2})
    expected_counts = {
        cell: count for cell, count in expected_counts.items() if cell[0] <= k_max
    }
    checker.check(
        f'lists with q = 1 by pair, k <= {k_max}',
        counts == expected_counts,
        repr(counts),
    )
    expected_zeros = set()
    for n in range(1, 4):
        k, ell = 8 + 3 * n, 13 + 5 * n
        if k <= k_max:
            expected_zeros.add((k, ell, PREFIX + (1, 0, 1) * n, k - 3, 3 * n))
            expected_zeros.add(
                (
                    k,
                    ell,
                    COMPANION_PREFIX + (1, 0, 1) * (n - 1),
                    0,
                    3 * n,
                )
            )
    checker.check(
        f'vanishing gaps, k <= {k_max}, are the listed ones',
        zeros == expected_zeros,
        repr(sorted(zeros)),
    )


def _check_next_pair(checker: Checker) -> None:
    """Find the vanishing lists at (19,31), which the statement leaves out."""
    k, ell = 19, 31
    cycle = [8, 25, 19, 29, 11, 17, 13, 5] * 2 + [4, 13, 5]
    rotations = [cycle[i:] + cycle[:i] for i in range(k)]
    vanishing = []
    for d in _closing_lists(k, ell):
        zeros = [(s, g) for s, g, m in _gap_integers(k, ell, d) if m == 0]
        if zeros:
            _, states = _orbit(k, ell, d)
            closes = states[-1] == states[0] and states[:-1] in rotations
            vanishing.append((d, zeros, closes))
    expected = [
        (PREFIX + PREFIX + (1, 0, 1), [(16, 11)], True),
        (PREFIX + COMPANION_PREFIX, [(8, 11)], True),
        (COMPANION_PREFIX + COMPANION_PREFIX[3:], [(0, 11)], True),
    ]
    checker.check(
        'the three vanishing lists at (19,31)',
        sorted(vanishing) == sorted(expected),
        repr(vanishing),
    )


def _sweep(
    cells: list[tuple[int, int]], lists_at: Callable[[int], Iterable[tuple[int, ...]]]
) -> tuple[int, set, dict]:
    """Compute M at every gap of every list directly, and count q = 1 lists."""
    windows = 0
    zeros = set()
    counts: dict[tuple[int, int], int] = {}
    for k, ell in cells:
        floors = _floors(k, ell)
        h = pow(ell, -1, k)
        modulus = abs(2**ell - 3**k)
        weights = [3 ** (k - 1 - t) << (t * ell // k) for t in range(k)]
        for d in lists_at(k):
            coefficients = [
                FOUR_TIMES[d[t]] - FOUR_TIMES[d[t - h] - (t == 0)] for t in range(k)
            ]
            marks = [t for t in range(k) if coefficients[t]]
            previous = marks[-1] - k
            for s in marks:
                value = 0
                for i in range(k - (s - previous) + 1):
                    value = 3 * value + coefficients[(s + i) % k] * (
                        1 << (floors[s + i] - floors[s])
                    )
                windows += 1
                if value == 0:
                    zeros.add((k, ell, d, s))
                previous = s
            if sum(weights[t] << (d[t] + 1) for t in range(k)) % modulus == 0:
                counts[k, ell] = counts.get((k, ell), 0) + 1
    return windows, zeros, counts


def _check_direct(checker: Checker, k_max: int, with_example_pair: bool) -> None:
    """Sweep every gap of every {-1,0,1} list without the reduction."""
    cells = _pairs(3, k_max) + ([(11, 18)] if with_example_pair else [])
    windows, zeros, counts = _sweep(cells, lambda k: product((-1, 0, 1), repeat=k))
    expected_windows = {8: 215_484, 10: 2_538_078}[k_max] + (
        1_318_761 if with_example_pair else 0
    )
    checker.check(
        f'direct sweep, {{-1,0,1}} lists, k <= {k_max}: gap count',
        windows == expected_windows,
        repr(windows),
    )
    expected_zeros = set()
    if with_example_pair:
        expected_zeros = {
            (11, 18, (0, -1, -1, -1, 0, -1, 0, 1, 1, 0, 1), 8),
            (11, 18, (1, 0, 1, 1, -1, -1, -1, 0, -1, 0, 1), 0),
        }
    checker.check(
        'direct sweep: vanishing gaps', zeros == expected_zeros, repr(sorted(zeros))
    )
    expected_counts = {
        (3, 5): 5,
        (5, 8): 20,
        (7, 11): 6,
        (8, 13): 4,
        (9, 14): 2,
        (11, 18): 2,
    }
    expected_counts = {
        c: n
        for c, n in expected_counts.items()
        if c[0] <= k_max or (with_example_pair and c == (11, 18))
    }
    checker.check(
        'direct sweep: q = 1 counts agree with the census',
        counts == expected_counts,
        repr(counts),
    )


def _three_lists(k: int) -> Iterable[tuple[int, ...]]:
    """Yield every list with exactly three entries in {-1,1} and zeros elsewhere."""
    for places in combinations(range(k), 3):
        for signs in product((-1, 1), repeat=3):
            d = [0] * k
            for place, sign in zip(places, signs):
                d[place] = sign
            yield tuple(d)


def _check_three(checker: Checker, k_max: int, sweep_max: int) -> None:
    """Classify q = 1 among three unit changes and test their gaps."""
    examined = 0
    hits = []
    for k, ell in _pairs(3, k_max):
        modulus = abs(2**ell - 3**k)
        weights = [3 ** (k - 1 - t) << (t * ell // k) for t in range(k)]
        for d in _three_lists(k):
            examined += 1
            if sum(weights[t] << (d[t] + 1) for t in range(k)) % modulus == 0:
                gaps, states = _orbit(k, ell, d)
                vanishing = [s for s, g, m in _gap_integers(k, ell, d) if m == 0]
                hits.append(
                    (
                        k,
                        ell,
                        d,
                        tuple(gaps),
                        states[0],
                        _odd_part(states[0].denominator),
                        vanishing,
                    )
                )
    expected_examined = sum(8 * comb(k, 3) for k, ell in _pairs(3, k_max))
    checker.check(
        f'three unit changes, k <= {k_max}: every list examined',
        examined == expected_examined,
    )
    expected = [
        (3, 5, (-1, 1, 1), (3, 2, 0), Fraction(13), 1, []),
        (3, 5, (1, -1, -1), (-1, 2, 4), Fraction(5, 2), 1, []),
        (5, 8, (-1, -1, 0, -1, 0), (1, 3, 0, 3, 1), Fraction(35), 1, []),
        (5, 8, (-1, 1, 0, 0, 1), (3, 1, 1, 3, 0), Fraction(61), 1, []),
        (5, 8, (1, 0, 1, 1, 0), (0, 3, 1, 1, 3), Fraction(20), 1, []),
        (5, 8, (-1, 0, 1, 0, -1), (2, 3, 0, 1, 2), Fraction(49), 1, []),
        (5, 8, (-1, 0, 0, -1, 1), (2, 2, 0, 4, 0), Fraction(49), 1, []),
        (5, 8, (1, 0, 0, 1, -1), (0, 2, 2, 0, 4), Fraction(16), 1, []),
        (5, 8, (0, 0, -1, 1, -1), (1, 1, 3, 0, 3), Fraction(23), 1, []),
        (7, 11, (1, 1, 0, 0, 0, 0, -1), (1, 1, 1, 2, 1, 1, 4), Fraction(-17), 1, []),
    ]
    checker.check(
        'three unit changes: the ten q = 1 lists, none vanishing',
        hits == expected,
        repr(hits),
    )
    windows, zeros, _ = _sweep(_pairs(5, sweep_max), _three_lists)
    expected_windows = {10: 59_632, 16: 807_024}[sweep_max]
    checker.check(
        f'direct sweep, three unit changes, 5 <= k <= {sweep_max}: no vanishing gap',
        windows == expected_windows and not zeros,
        repr((windows, sorted(zeros))),
    )


def main() -> int:
    """Run the full check, or the reduced ranges with --quick."""
    args = evidence_parser((__doc__ or '').split('\n')[0]).parse_args()
    checker = Checker()
    _check_example(checker)
    _check_family(checker, 20 if args.quick else 60)
    _check_companions(checker, 20 if args.quick else 60)
    _check_census(checker, 14 if args.quick else 18)
    _check_next_pair(checker)
    _check_direct(checker, 8 if args.quick else 10, not args.quick)
    _check_three(checker, 16 if args.quick else 30, 10 if args.quick else 16)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
