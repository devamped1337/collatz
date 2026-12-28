"""Test grid inversion, the long-gap sum and the stopped clock.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15588_terminal_clock_and_site_on_odd_grids/evidence/main.py
from the repository root. Requires Python and the repository tools.
The full check takes a few seconds. Use --quick for smaller ranges.
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Iterator
from fractions import Fraction
from itertools import combinations
from math import comb

from tools import Checker, evidence_parser


def compositions(n: int, total: int) -> Iterator[tuple[int, ...]]:
    """Cut a row of total units into n positive parts."""
    for cuts in combinations(range(1, total), n - 1):
        yield tuple(b - a for a, b in zip((0, *cuts), (*cuts, total), strict=True))


def lift(a: int, b: int) -> int:
    """Least positive odd integer in a modulo odd b."""
    residue = a % b
    return residue if residue % 2 else residue + b


def forward(b: int, a: int, q: int, low: int, high: int) -> Counter[tuple[int, int]]:
    """Count durations and terminal numerators using the reduced odd return."""
    law = Counter()
    modulus = b * 3**q
    for u in range(lift(a, b), high + 1, 2 * b):
        if u <= low:
            continue
        x = Fraction(u, modulus)
        h = 0
        for _ in range(q):
            x = 3 * x + 1
            factor = x.numerator & -x.numerator
            h += factor.bit_length() - 1
            x /= factor
        y = b * x
        if y.denominator != 1 or y.numerator % 2 == 0 or ((y.numerator << h) - a) % b:
            raise ArithmeticError(f'terminal grid at {u}/{modulus}')
        law[h, y.numerator] += 1
    return law


def grids(checker: Checker, depth: int, limit: int) -> None:
    """Invert all words up to the time limit, including empty images."""
    cases = starts = images = empty = largest = 0
    for b in (1, 3, 7, 9, 35, 2**89 - 1):
        for a in sorted({0, 1 % b, b // 2, pow(2, 87, b)}):
            for q in range(1, depth + 1):
                den = b * 3**q
                for low, high in ((0, den), (0, b * 4**q), (den // 3, 2 * den + b)):
                    law = forward(b, a, q, low, high)
                    cases += 1
                    starts += law.total()
                    largest = max(largest, max(h for h, _ in law))
                    for h in range(q, limit + 1):
                        first = lift(a * pow(2, -h, b), b)
                        for gaps in compositions(q, h):
                            offset = 0
                            elapsed = 0
                            for gap in gaps:
                                offset = 3 * offset + (1 << elapsed)
                                elapsed += gap
                            left = (low + b * offset) >> h
                            right = (high + b * offset) >> h
                            y = first + 2 * b * ((left - first) // (2 * b) + 1)
                            images += 1
                            empty += y > right
                            for numerator in range(y, right + 1, 2 * b):
                                law[h, numerator] -= 1
                    if any(count for (h, _), count in law.items() if h <= limit):
                        raise ArithmeticError(
                            f'inverse image at {b}, {a}, {q}, {low}, {high}'
                        )
    checker.check(
        'nonempty and empty inverse images', images > empty > 0 and starts > 0
    )
    checker.check('actual gap beyond the comparison window', largest > limit)
    print(
        f'{cases} grids, {starts} starts, {images} word images, {empty} empty, max time {largest}'
    )


def scaled_grids(checker: Checker, depth: int) -> None:
    """Compare the union over gap tails to a single congruence class."""
    cases = terms = 0
    for b in (1, 3, 11, 25, 511):
        for a in sorted({0, 1 % b, b // 2}):
            for d in (-16, 0, 7):
                for k in range(depth + 1):
                    bound = 5 * b * 3**k
                    for threshold in (0, 1, 4):
                        counts = Counter()
                        for u in range(threshold, bound.bit_length()):
                            start = lift(a * pow(2, -d - u, b), b)
                            for y in range(start, (bound >> u) + 1, 2 * b):
                                counts[y << u] += 1
                        residue = a * pow(2, -d, b) % b
                        direct = Counter(
                            w
                            for w in range(residue or b, bound + 1, b)
                            if w % (1 << threshold) == 0
                        )
                        if counts != direct:
                            raise ArithmeticError(
                                f'scaled numerators at {b}, {a}, {d}, {k}'
                            )
                        cases += 1
                        terms += counts.total()
    checker.check('distinct scaled numerators in each tail', terms > cases > 0)
    print(f'{cases} tail comparisons, {terms} scaled terms')


def transfers(m: int, limit: int, y: Fraction) -> Iterator[tuple[int, Fraction]]:
    """Read inverse words from a fixed endpoint."""
    if not m:
        yield 0, y
        return
    for g in range(1, limit - m + 2):
        x = ((1 << g) * y - 1) / 3
        if x > 0:
            for h, start in transfers(m - 1, limit - g, x):
                yield h + g, start


def first_image(x: Fraction) -> int:
    """Three times L applied to the unit interval density at x."""
    count = 0
    value = 2 * x
    while value <= 4:
        count += value > 1
        value *= 2
    return count


def primitive(checker: Checker, depth: int, limit: int) -> None:
    """Check the cumulative identity with a compact first input."""
    cases = positive = negative = 0
    for y in (
        Fraction(1, 27),
        Fraction(1, 3),
        Fraction(1),
        Fraction(3, 5),
        Fraction(5),
    ):
        for m in range(1, depth + 1):
            arrivals = Counter(h for h, x in transfers(m, limit, y) if x <= 1)
            suffixes = list(transfers(m - 1, limit, y))
            for h in range(m, limit + 1):
                # Clear the common factor 3^(-m) and all geometric probabilities.
                direct = sum(count for t, count in arrivals.items() if t <= h) << h
                tail = 0
                for t, x in suffixes:
                    if t <= h:
                        weight = first_image(x)
                        direct -= weight * sum(
                            1 << (h - g) for g in range(1, h - t + 1)
                        )
                        tail += (weight << t) - (first_image(x * (1 << (h - t))) << h)
                if direct != tail:
                    raise ArithmeticError(f'primitive at {m}, {h}, {y}')
                positive += direct > 0
                negative += direct < 0
                cases += 1
    checker.check('both signs in the cumulative identity', min(positive, negative) > 0)
    print(f'{cases} primitive values, {positive} positive, {negative} negative')


def first_cut(gaps: tuple[int, ...], q: int, x: int) -> int | None:
    """Step the width as a fraction from its initial value."""
    width = Fraction(x, 3**q)
    if width <= 1:
        return 0
    for t, gap in enumerate(gaps, 1):
        width *= Fraction(3, 1 << gap)
        if width <= 1:
            return t
    return None


def stopped_clocks(checker: Checker, depth: int, limit: int) -> None:
    """Test monotonicity, the coupling weights and the sum over first cuts."""
    cases = rows = recross = 0
    for q in range(1, depth + 1):
        for x in (3**q, 2 * 3**q, 4**q, 5**q):
            cut = Counter()
            for n in range(q + 1):
                previous = Fraction(0)
                for h in range(n, limit + 1):
                    if n == 0 and h != 0:
                        continue
                    hits = 0
                    incoming = Counter()
                    words = compositions(n, h) if n else iter([()])
                    for word in words:
                        cases += 1
                        t = first_cut(word, q, x)
                        if t is not None:
                            hits += 1
                            recross += x > (3 ** (q - n) << h)
                            if t == n:
                                cut[n, h] += 1
                        for i, g in enumerate(word):
                            longer = (*word[:i], g + 1, *word[i + 1 :])
                            incoming[longer] += g
                    if n and (
                        len(incoming) != comb(h, n - 1)
                        or set(incoming.values()) != {h + 1 - n}
                    ):
                        raise ArithmeticError(f'composition weights at {n}, {h}')
                    prob = Fraction(hits, comb(h - 1, n - 1) if n else 1)
                    if prob < previous:
                        raise ArithmeticError(
                            f'crossing probability at {q}, {x}, {n}, {h}'
                        )
                    previous = prob
                    expanded = cut[n, h] + sum(
                        count * comb(h - d - 1, n - t - 1)
                        for (t, d), count in cut.items()
                        if t < n and h - d >= n - t
                    )
                    if expanded != hits:
                        raise ArithmeticError(f'first-cut sum at {q}, {x}, {n}, {h}')
                    rows += 1
    checker.check(
        'cut and clock comparisons include recrossings',
        cases > rows > 0 and recross > 0,
    )
    print(f'{cases} compositions, {rows} rows, {recross} recrossings')


def main() -> int:
    """Run all finite comparisons, including the moving grid and the cut."""
    args = evidence_parser(__doc__).parse_args()
    depth, limit = (3, 9) if args.quick else (5, 13)
    checker = Checker()
    grids(checker, depth, limit)
    scaled_grids(checker, depth)
    primitive(checker, depth, limit)
    stopped_clocks(checker, depth, limit)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
