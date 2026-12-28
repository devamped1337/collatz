"""Check adjacent counts, strict cuts and the sign change on repeated laps.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15694_adjacent_odd_counts_at_one_date/evidence/main.py
from the repository root. Python and repository tools suffice. Allow a few
seconds for dates 6 through 16, sites 3 through 48 and three lap tests.
Use --quick for smaller ranges. All masses are exact rationals. The lap
example tests the kernel, without certifying the asymptotics or a cycle.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb, isqrt

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Advance the positive shortcut."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def forward(n: int, j: int, bound: int) -> dict[tuple[int, int, int, int], Fraction]:
    """Group reciprocal mass by count, target, cut site and remaining length."""
    masses: dict[tuple[int, int, int, int], Fraction] = defaultdict(Fraction)
    for x in range(1, bound * 2**n // 3 ** (j - 1) + 1):
        y, count, score, z, t = x, 0, x**16, x, n
        for i in range(1, n + 1):
            count += y % 2
            y = step(y)
            tilted = y**16 << i
            if tilted < score:
                score, z, t = tilted, y, n - i
        if 3 <= y <= bound and count in (j - 1, j):
            masses[count, y, z, t] += Fraction(1, x)
    return dict(masses)


def inverse(n: int, k: int, bound: int) -> dict[int, Fraction]:
    """Sum by reversed parity words and all positive lifts in the site range."""
    masses: dict[int, Fraction] = defaultdict(Fraction)
    modulus = 3**k
    scale = 2**n
    unit = pow(scale, -1, modulus)
    for positions in combinations(range(1, n + 1), k):
        offset = sum(3**i * 2 ** (n - b) for i, b in enumerate(positions))
        for y in range(offset * unit % modulus, bound + 1, modulus):
            if y >= 3:
                x, remainder = divmod(scale * y - offset, modulus)
                if remainder or x <= 0:
                    raise ArithmeticError(f'bad lift at {positions}, {y}')
                masses[y] += Fraction(1, x)
    return dict(masses)


def parents(y: int) -> tuple[int, ...]:
    """Return the complete list of inverse steps."""
    return (2 * y, (2 * y - 1) // 3) if y % 3 == 2 else (2 * y,)


def strict(m: int, z: int) -> dict[int, Fraction]:
    """Enumerate strict arrivals with the strict height test at every step."""
    states = [(z, 0)]
    for b in range(1, m + 1):
        threshold = z**16 << b
        states = [
            (x, k + x % 2) for y, k in states for x in parents(y) if x**16 > threshold
        ]
    masses: dict[int, Fraction] = defaultdict(Fraction)
    for x, k in states:
        masses[k] += Fraction(1, x)
    if z % 3 == 0 and masses != {0: Fraction(1, z << m)}:
        raise ArithmeticError(f'nonunit strict row at {m}, {z}')
    return dict(masses)


def cut(n: int, j: int, bound: int) -> dict[tuple[int, int, int, int], Fraction]:
    """Attach whole strict rows to suffixes passing the weak tilt condition."""
    masses = {}
    for y in range(3, bound + 1):
        # Carry the minimum tilted score measured from the front of the suffix.
        states = [(y, 0, y**16)]
        for t in range(n + 1):
            longer = []
            for z, odd, minimum in states:
                if minimum == z**16:
                    for k, weight in strict(n - t, z).items():
                        if k + odd in (j - 1, j):
                            masses[k + odd, y, z, t] = weight
                if t < n:
                    for x in parents(z):
                        longer.append((x, odd + x % 2, min(x**16, 2 * minimum)))
            states = longer
    return masses


def rows(checker: Checker, last: int, bound: int) -> None:
    """Compare two independent ways to invert each direct count."""
    groups = nonunits = positives = negatives = 0
    for n in range(6, last + 1):
        j = (n + isqrt(n)) // 2
        totals = forward(n, j, bound)
        checker.check(f'cut at date {n}', totals == cut(n, j, bound))
        groups += len(totals)
        nonunits += sum(z % 3 == 0 for _, _, z, _ in totals)
        difference: dict[int, Fraction] = defaultdict(Fraction)
        for k in (j - 1, j):
            row: dict[int, Fraction] = defaultdict(Fraction)
            for (r, y, _, _), weight in totals.items():
                if r == k:
                    row[y] += weight
                    difference[y] += n * (1 if k < j else -1) * weight
            checker.check(f'inverse at {n}, {k}', row == inverse(n, k, bound))
        positives += sum(v > 0 for v in difference.values())
        negatives += sum(v < 0 for v in difference.values())
    checker.check('some cut sites divisible by three', nonunits > 0)
    checker.check('both signs occur', positives > 0 and negatives > 0)
    print(
        f'{groups} groups, {nonunits} nonunit cuts, {positives} positive, {negatives} negative'
    )


def laps(checker: Checker, quick: bool) -> None:
    """Use the five-step lap at 19 for the shortcut with offset five."""
    x, odd = 19, 0
    for _ in range(5):
        odd += x % 2
        x = (3 * x + 5) // 2 if x % 2 else x // 2
    checker.check('five-step example', (x, odd) == (19, 3))
    for n in (100,) if quick else (100, 400, 1600):
        j = (n + isqrt(n)) // 2
        terms = []
        for i in range(n // 5 + 1):
            m, k = n - 5 * i, j - odd * i
            left = comb(m, k - 1) if k >= 1 else 0
            right = comb(m, k) if k >= 0 else 0
            terms.append(Fraction(left - right, 2**m))
        checker.check(f'first kernel at {n}', Fraction(9, 10) < n * terms[0] < 1)
        checker.check(
            f'lap kernel at {n}', Fraction(-5, 4) < isqrt(n) * sum(terms) < -1
        )


def main() -> int:
    """Run the specified finite checks."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    last, bound = (10, 24) if args.quick else (16, 48)
    rows(checker, last, bound)
    laps(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
