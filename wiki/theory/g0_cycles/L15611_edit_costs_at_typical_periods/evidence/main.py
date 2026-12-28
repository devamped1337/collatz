"""Check two schedules with exact arithmetic.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15611_edit_costs_at_typical_periods/evidence/main.py
Add --quick for a small sample. Allow a few seconds locally.
These finite tests do not establish the limiting assertions.
"""

from fractions import Fraction
from math import gcd, lcm
from tools import Checker, evidence_parser


def fixed_point(word):
    """Compose the branches and solve the resulting affine equation."""
    carry = 0
    for i, bit in enumerate(word):
        if bit:
            carry = 3 * carry + 2**i
    return Fraction(-carry, 3 ** sum(word) - 2 ** len(word))


def period(word):
    """Return the first rotation that restores the original word."""
    if isinstance(word, bytearray):
        return (word + word).index(word, 1)
    return next((i for i in range(1, len(word) + 1) if word[i:] + word[:i] == word))


def cyclic_distance(word, base, bound):
    """Match a power of the baseline by returning to the initial phase."""
    size = len(base)
    best = bound
    # Keep the minimum cost at each phase, allowing insertions in every gap.
    for phase in range(size):
        costs = [(j - phase) % size for j in range(size)]
        for bit in word:
            steps = [
                min(costs[j] + 1, costs[j - 1] + (bit != base[j - 1]))
                for j in range(size)
            ]
            costs = [min((steps[j - k] + k for k in range(size))) for j in range(size)]
        best = min(best, costs[phase])
    return best


def word(base, periods, offsets, length):
    swapped = bytearray(base)
    i = next((j for j in range(len(base) - 1) if base[j] != base[j + 1]))
    swapped[i], swapped[i + 1] = (swapped[i + 1], swapped[i])
    result = bytearray()
    for j in range(length):
        marked = sum(((j - r) % p == 0 for p, r in zip(periods, offsets, strict=True)))
        if marked > 1:
            raise ArithmeticError('failed check for marked <= 1')
        result.extend(swapped if marked else base)
    return result


def example(base, m, u, v, r):
    g = m // (u * v)
    if not (gcd(u, v) == 1 and g * u * v == m):
        raise ArithmeticError('failed check for gcd(u, v) == 1 and g * u * v == m')
    periods = (m // u, m // v)
    offsets = (0, r)
    w = word(base, periods, offsets, m)
    if period(w) != len(w):
        raise ArithmeticError('failed check for period(w) == len(w)')
    if sum(w) != m * sum(base):
        raise ArithmeticError('failed check for sum(w) == m * sum(base)')
    x = fixed_point(w)
    y = fixed_point(base)

    def den(j):
        return abs(2 ** (len(base) * j) - 3 ** (sum(base) * j))

    expected = y
    for p, shift in zip(periods, offsets, strict=True):
        delta = fixed_point(word(base, [p], [shift], p)) - y
        if delta.denominator != den(p):
            raise ArithmeticError('failed check for delta.denominator == den(p)')
        expected += delta
    if x != expected:
        raise ArithmeticError('failed check for x == expected')
    first, second = map(den, periods)
    if gcd(first, second) != den(g):
        raise ArithmeticError('failed check for gcd(first, second) == den(g)')
    if lcm(first, second) % x.denominator:
        raise ArithmeticError('failed check for not lcm(first, second) % x.denominator')
    if x.denominator * den(g) ** 2 < first * second:
        raise ArithmeticError(
            'failed check for x.denominator * den(g) ** 2 >= first * second'
        )
    if cyclic_distance(w, base, len(w)) != 2 * (u + v):
        raise ArithmeticError(
            'failed check for cyclic_distance(w, base, len(w)) == 2 * (u + v)'
        )
    a, b = (x.numerator, x.denominator)
    smallest = a
    for bit in w:
        if a % 2 != bit:
            raise ArithmeticError('failed check for a % 2 == bit')
        a = (3 * a + b) // 2 if bit else a // 2
        smallest = min(a, smallest)
    if a != x.numerator:
        raise ArithmeticError('failed check for a == x.numerator')
    return Fraction(smallest, b)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    for base in (
        ((0, 1),) if args.quick else ((0, 1), (1, 0, 1), (0, 0, 1, 1), (1, 1, 1, 0))
    ):
        m = 420
        seen = set()
        for u, v in ((3, 2), (4, 3), (5, 2), (5, 3), (7, 2), (7, 3), (5, 4)):
            g = m // (u * v)
            for r in range((g + 2) // 3, 2 * g // 3 + 1):
                point = example(base, m, u, v, r)
                if point in seen:
                    raise ArithmeticError('failed check for point not in seen')
                seen.add(point)
        checker.check(str(base), len(seen) == 85, str(len(seen)))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
