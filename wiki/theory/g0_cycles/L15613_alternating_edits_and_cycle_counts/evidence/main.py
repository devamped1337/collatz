"""Check alternating schedules with exact arithmetic.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15613_alternating_edits_and_cycle_counts/evidence/main.py
Add --quick for a small sample. Allow up to a minute locally.
These finite tests do not establish the limiting assertions.
"""

from fractions import Fraction
from itertools import product
from math import gcd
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


def example(u, v, g, a, positions):
    if not (u % 2 == 0 and gcd(u, v) == 1):
        raise ArithmeticError('failed check for u % 2 == 0 and gcd(u, v) == 1')
    m = g * u * v
    p, q = (g * v, g * u)
    copies = [b'\x00\x00\x01'] * m
    for i in range(u):
        copies[a + i * p] = b'\x00\x00\x01\x01' if i % 2 == 0 else b'\x00\x00'
    branches = set()
    for k in range(v):
        active = k * q // p % 2 == 0
        branches.add(active)
        for i, r in enumerate(positions):
            index = r + k * q
            if active:
                copies[index] = b'\x00\x00\x01\x01' if i % 2 == 0 else b'\x00\x00'
            else:
                copies[index + 1] = b'\x00\x01' if i % 2 == 0 else b'\x00\x00\x00\x01'
    if branches != ({True} if v == 1 else {False, True}):
        raise ArithmeticError(
            'failed check for branches == ({True} if v == 1 else {False, True})'
        )
    word = bytearray().join(copies)
    if not (len(word) == 3 * m and sum(word) == m):
        raise ArithmeticError('failed check for len(word) == 3 * m and sum(word) == m')
    if period(word) != 3 * m:
        raise ArithmeticError('failed check for period(word) == 3 * m')
    x = fixed_point(word)
    ratio = Fraction(8, 3)
    alternating = -Fraction(8, 5) * ratio**a / (1 + ratio**p)
    common = sum(((-1) ** i * ratio**r for i, r in enumerate(positions)))
    repeating = -Fraction(16, 15) * common / (1 - ratio**q)
    if x != Fraction(4, 5) + alternating + repeating:
        raise ArithmeticError(
            'failed check for x == Fraction(4, 5) + alternating + repeating'
        )
    den = (8**p + 3**p) * (8**q - 3**q)
    if 15 * den % x.denominator:
        raise ArithmeticError('failed check for not 15 * den % x.denominator')
    if gcd(8**p + 3**p, 8**q - 3**q) != 8**g + 3**g:
        raise ArithmeticError(
            'failed check for gcd(8 ** p + 3 ** p, 8 ** q - 3 ** q) == 8 ** g + 3 ** g'
        )
    if 15 * (8**g + 3**g) ** 2 * 8 ** (2 * g) * x.denominator < den:
        raise ArithmeticError(
            'failed check for 15 * (8 ** g + 3 ** g) ** 2 * 8 ** (2 * g) * x.denominator >= den'
        )
    mismatches = [i for i in range(len(word)) if word[i] != word[i - 3]]
    if {i // (3 * g) for i in mismatches} != set(range(0, u * v, v)) | set(
        range(0, u * v, u)
    ):
        raise ArithmeticError('failed check for the mismatch blocks')
    if not all(
        (
            min((abs(i % (3 * g) - 3 * r) for r in [a, *positions])) <= 8
            for i in mismatches
        )
    ):
        raise ArithmeticError(
            'failed check for the distance from each recovered position'
        )
    edits = u + len(positions) * v
    if cyclic_distance(word, (0, 0, 1), len(word)) != edits:
        raise ArithmeticError(
            'failed check for cyclic_distance(word, (0, 0, 1), len(word)) == edits'
        )
    num = x.numerator
    smallest = num
    for bit in word:
        if num % 2 != bit:
            raise ArithmeticError('failed check for num % 2 == bit')
        num = (3 * num + x.denominator) // 2 if bit else num // 2
        smallest = min(num, smallest)
    if num != x.numerator:
        raise ArithmeticError('failed check for num == x.numerator')
    return Fraction(smallest, x.denominator)


def pattern(base, u, v, j, g):
    """Compare direct and predicted points across the two phase choices."""
    size = len(base)
    ones = sum(base)
    m = g * u * v
    p, q = (g * v, g * u)
    if period(base) != size:
        raise ArithmeticError('failed check for period(base) == size')
    if not (u % 2 == 0 and gcd(u, v) == 1 and (j % 2 == 0)):
        raise ArithmeticError(
            'failed check for u % 2 == 0 and gcd(u, v) == 1 and (j % 2 == 0)'
        )
    r = (base * 2).index(b'\x00\x00')
    s = (base * 2).index(b'\x01\x00\x01')
    a = g // 8 + 1
    positions = [a + 10 + 8 * i for i in range(j)]
    changes = {}
    for i in range(u):
        changes[size * (a + i * p) + r] = b'' if i % 2 else b'\x00\x00'
    for k in range(v):
        active = k * q // p % 2 == 0
        for i, t in enumerate(positions):
            start = size * (k * q + t)
            if active:
                if i % 2:
                    changes[start + s] = b''
                else:
                    changes[start + r] = b'\x01\x00'
            elif i % 2:
                changes[start + s + 2] = b'\x00'
            else:
                changes[start + r + 1] = b'\x01'
    word = bytearray()
    for i, bit in enumerate(base * m):
        if i in changes:
            word.extend(changes[i])
        else:
            word.append(bit)
    if not period(word) == len(word) == size * m:
        raise ArithmeticError('failed check for period(word) == len(word) == size * m')
    if sum(word) != ones * m:
        raise ArithmeticError('failed check for sum(word) == ones * m')
    state = fixed_point(word)
    if (state > 0) != (2**size > 3**ones):
        raise ArithmeticError('failed check for (state > 0) == (2 ** size > 3 ** ones)')
    ratio = Fraction(2**size, 3**ones)
    x = fixed_point(base[r:] + base[:r])
    y = fixed_point(base[s:] + base[:s])
    left = Fraction(2**r, 3 ** sum(base[:r]))
    right = Fraction(2**s, 3 ** sum(base[:s]))
    first = left * x * ratio**a / (1 + ratio**p)
    coeffs = (-2 * left * (x + 1) / 3, 2 * right * (y + 1) / 3)
    common = sum((coeffs[i % 2] * ratio**t for i, t in enumerate(positions)))
    if state != fixed_point(base) + first + common / (1 - ratio**q):
        raise ArithmeticError(
            'failed check for state == fixed_point(base) + first + common / (1 - ratio ** q)'
        )
    if j == 2:
        if cyclic_distance(word, base, len(word)) != u + j * v:
            raise ArithmeticError(
                'failed check for cyclic_distance(word, base, len(word)) == u + j * v'
            )
    defects = [i for i in range(len(word)) if word[i] != word[i - size]]
    if {i // (size * g) for i in defects} != set(range(0, u * v, v)) | set(
        range(0, u * v, u)
    ):
        raise ArithmeticError('failed check for the mismatch blocks')
    num = state.numerator
    for bit in word:
        if num % 2 != bit:
            raise ArithmeticError('failed check for num % 2 == bit')
        num = (3 * num + state.denominator) // 2 if bit else num // 2
    if num != state.numerator:
        raise ArithmeticError('failed check for num == state.numerator')
    return int(state > 0)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    for j in (2,) if args.quick else (2, 4, 6, 8):
        g = 4 * (8 * j + 16)
        for u, v in ((2, 1), (2, 3), (4, 3), (6, 5)):
            seen = set()
            for d, e in product((0, 1), repeat=2):
                positions = [g // 8 + 12 + 8 * i for i in range(j)]
                positions[0] += d
                positions[-1] += e
                point = example(u, v, g, g // 8 + 1, positions)
                if point in seen:
                    raise ArithmeticError('failed check for point not in seen')
                seen.add(point)
            checker.check(str((j, u, v)), len(seen) == 4, str(len(seen)))
    for j in (2,) if args.quick else (2, 4, 6):
        positive, total = (0, 0)
        for row in ('00101', '10100', '01010', '1001011', '001011111', '0101111110'):
            base = bytes(map(int, row))
            for u, v in ((2, 3), (4, 3)):
                positive += pattern(base, u, v, j, 4 * (8 * j + 16))
                total += 1
        checker.check(str(j), total == 12 and positive == 8, str(positive))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
