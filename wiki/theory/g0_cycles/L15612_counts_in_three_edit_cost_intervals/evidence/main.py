"""Check separated edits with exact arithmetic.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15612_counts_in_three_edit_cost_intervals/evidence/main.py
Add --quick for a small sample. Allow a few seconds locally.
These finite tests do not establish the limiting assertions.
"""

from fractions import Fraction
from itertools import product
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


def edit(base, action):
    row = bytearray(base)
    if action == 'insert':
        row.insert(0, 0)
    elif action == 'delete':
        row.remove(1)
    elif action == 'up':
        row[row.index(0)] = 1
    elif action == 'down':
        row[row.index(1)] = 0
    return row


def changes(j):
    paired = ('up', 'down')
    if j % 2:
        return paired + ('insert', 'up', 'delete') + paired * ((j - 3) // 2)
    return paired + paired * (j // 2)


def test(base, j, u, v, positions, g):
    """Test the separate replacements and identify their joint cycle."""
    m = u * v * g
    p, q = (v * g, u * g)
    schedule = changes(j)
    length = len(base)
    first = dict(zip(positions[:2], schedule[:2], strict=True))
    second = dict(zip(positions[2:], schedule[2:], strict=True))

    def build(count, use_first, use_second):
        word = bytearray()
        for i in range(count):
            left = first.get(i % p) if use_first else None
            right = second.get(i % q) if use_second else None
            if left and right:
                raise ArithmeticError('failed check for not (left and right)')
            word.extend(edit(base, left or right))
        if len(word) != length * count:
            raise ArithmeticError('failed check for len(word) == length * count')
        if sum(word) != sum(base) * count:
            raise ArithmeticError('failed check for sum(word) == sum(base) * count')
        return word

    word = build(m, True, True)
    if period(word) != len(word):
        raise ArithmeticError('failed check for period(word) == len(word)')
    state = fixed_point(word)
    baseline = fixed_point(base)
    change1 = fixed_point(build(p, True, False)) - baseline
    change2 = fixed_point(build(q, False, True)) - baseline
    if state != baseline + change1 + change2:
        raise ArithmeticError('failed check for state == baseline + change1 + change2')
    b, c = (change1.denominator, change2.denominator)
    if not b * c // gcd(b, c) ** 2 <= (state - baseline).denominator <= lcm(b, c):
        raise ArithmeticError(
            'failed check for b * c // gcd(b, c) ** 2 <= (state - baseline).denominator <= lcm(b, c)'
        )
    defects = [i for i, bit in enumerate(word) if bit != word[(i + length) % len(word)]]
    starts = [
        i
        for h, i in enumerate(defects)
        if (i - defects[h - 1]) % len(word) > 5 * length + 5
    ]
    if len(starts) != 2 * u + j * v:
        raise ArithmeticError('failed check for len(starts) == 2 * u + j * v')
    residues = sorted({i % (g * length) for i in starts})
    if len(residues) != j + 2:
        raise ArithmeticError('failed check for len(residues) == j + 2')
    if not all(
        (
            abs(a - b * length) <= 2 * length + 2
            for a, b in zip(residues, positions, strict=True)
        )
    ):
        raise ArithmeticError(
            'failed check for the distance from each recovered position'
        )
    if cyclic_distance(word, base, len(word)) != 2 * u + j * v:
        raise ArithmeticError(
            'failed check for cyclic_distance(word, base, len(word)) == 2 * u + j * v'
        )
    a, b = (state.numerator, state.denominator)
    smallest = a
    for bit in word:
        if a % 2 != bit:
            raise ArithmeticError('failed check for a % 2 == bit')
        a = (3 * a + b) // 2 if bit else a // 2
        smallest = min(a, smallest)
    if a != state.numerator:
        raise ArithmeticError('failed check for a == state.numerator')
    return Fraction(smallest, b)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    for j in (2,) if args.quick else (2, 3, 4, 5):
        g = 48 * (j + 3)
        for base in ((0, 1), (1, 1, 0), (0, 0, 1, 1)):
            points = set()
            for delta in product((0, 1), repeat=3):
                positions = [g // 8 + 12 * (i + 1) for i in range(j + 2)]
                for i, offset in enumerate(delta):
                    positions[i + 1] += offset
                point = test(base, j, 3, 2, positions, g)
                if point in points:
                    raise ArithmeticError('failed check for point not in points')
                points.add(point)
            checker.check(str((j, base)), len(points) == 8, str(len(points)))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
