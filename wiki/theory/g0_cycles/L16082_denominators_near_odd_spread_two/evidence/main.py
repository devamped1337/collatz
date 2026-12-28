"""Test boundary words, opposite returns, and cycle decoding in L16082.

From the repository root run
uv run --no-sync python -O wiki/theory/g0_cycles/L16082_denominators_near_odd_spread_two/evidence/main.py
Use Python integers, Fraction, and tools. Full and --quick take a few
seconds or less. Exact grids are on the evidence page. These checks
do not test the logarithm input or any eventual rate.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations, pairwise, product

from tools import Checker, evidence_parser

Word = tuple[int, ...]


def feasible(word: Word, low: Fraction, high: Fraction, sign: int) -> bool:
    """Intersect all constraints on the starting value."""
    left, right = low, high
    power = scale = 1
    offset = 0
    for gap in word:
        offset = 3 * offset + sign * scale
        power *= 3
        scale <<= gap
        left = max(left, (scale * low - offset) / power)
        right = min(right, (scale * high - offset) / power)
        if left > right:
            return False
    return True


def boundary(check: Checker, low: Fraction, high: Fraction, sign: int, n: int) -> None:
    """Count words by real continuation from each possible boundary date."""
    gaps = range(1, int((3 * high + sign) / low).bit_length())
    actual = {w for w in product(gaps, repeat=n) if feasible(w, low, high, sign)}
    found = set()
    for start in (low, high):
        paths = {}
        for backward in (True, False):
            states = {(): start}
            paths[backward, 0] = [()]
            for length in range(1, n + 1):
                children = {}
                for prefix, x in states.items():
                    values = []
                    for gap in gaps:
                        if backward:
                            y = (2**gap * x - sign) / 3
                        else:
                            y = (3 * x + sign) / 2**gap
                        if low <= y <= high:
                            children[(*prefix, gap)] = y
                            values.append(y)
                    check.check(f'binary at {x}, {sign}, {backward}', len(values) <= 2)
                    if len(values) == 2:
                        a, b = sorted(values)
                        if backward:
                            check.check(
                                'reverse choice', 3 * b + sign == 2 * (3 * a + sign)
                            )
                        else:
                            check.check('forward choice', b == 2 * a)
                states = children
                paths[backward, length] = list(states)
        for j in range(n + 1):
            for a, b in product(paths[True, j], paths[False, n - j]):
                found.add(a[::-1] + b)
    check.check(f'boundary count {low}, {high}, {sign}, {n}', found == actual)
    if sign == 1 and high < 2 * low:
        check.check('unique continuations', len(actual) <= 2 * (n + 1))


def returns(check: Checker, depth: int) -> None:
    """Recover the parameter giving an exact return by reversing each word."""
    parameters = {1: set(), 2: set()}
    for length in range(1, depth + 1):
        for word in product(range(1, 5), repeat=length):
            for end in (1, 2):
                constant = Fraction(end)
                coefficient = Fraction(0)
                for gap in reversed(word):
                    constant = 2**gap * constant / 3
                    coefficient = (2**gap * coefficient + 1) / 3
                for start in (1, 2):
                    value = (constant - start) / coefficient
                    parameters[start].add(value)
                    check.check(
                        f'return {start}, {word}, {end}',
                        value.denominator % 2 == 1 and value.numerator % 2 == start % 2,
                    )
    check.check('incompatible returns', parameters[1].isdisjoint(parameters[2]))


def cycles(check: Checker, limit: int) -> None:
    """Construct each composition once, retaining all rotations."""
    count = 0
    signs = set()
    for period in range(1, limit + 1):
        for k in range(1, period + 1):
            delta = 2**period - 3**k
            sign = 1 if delta > 0 else -1
            for cuts in combinations(range(1, period), k - 1):
                dates = (0, *cuts, period)
                gaps = tuple(b - a for a, b in pairwise(dates))
                carry = sum(2**j * 3 ** (k - 1 - i) for i, j in enumerate(dates[:-1]))
                first = Fraction(carry, abs(delta))
                x = first
                sites = set()
                for gap in gaps:
                    sites.add(x)
                    x = (3 * x + sign) / 2**gap
                count += 1
                check.check(
                    f'lap {gaps}',
                    x == first
                    and all(
                        y.numerator % 2 and y.denominator == first.denominator
                        for y in sites
                    ),
                )
                if len(sites) != k:
                    continue
                signs.add(sign)
                maximum = max(y.numerator for y in sites)
                for base in (3, 2 ** min(gaps)):
                    t = 1
                    while base**t <= maximum:
                        t += 1
                    words = {
                        tuple(gaps[(j + i) % k] for i in range(t)) for j in range(k)
                    }
                    check.check(f'decoding {gaps}, {base}', len(words) == k)
    check.check(
        'all compositions and both signs', count == 2**limit - 1 and signs == {-1, 1}
    )


def main() -> int:
    """Run both sign tests with shorter ranges in quick mode."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    n = 4 if args.quick else 7
    for sign in (-1, 1):
        for low in map(Fraction, ('1/4', '1', '2', '8')):
            if low < 1 and sign < 0:
                continue
            for ratio in map(Fraction, ('7/4', '2', '9/4')):
                boundary(check, low, low * ratio, sign, n)
    returns(check, 2 if args.quick else 4)
    cycles(check, 8 if args.quick else 11)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
