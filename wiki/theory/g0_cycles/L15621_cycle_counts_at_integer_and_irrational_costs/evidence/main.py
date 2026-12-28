"""Check integer targets with exact arithmetic.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15621_cycle_counts_at_integer_and_irrational_costs/evidence/main.py
Add --quick for a small sample. Allow a few seconds locally.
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


def numerator(word):
    result = 0
    for i, bit in enumerate(word):
        if bit:
            result = 3 * result + 2**i
    return result


def bounded(base, k, delta):
    """Change only a short prefix and check what survives reduction."""
    span = 10 * (k + 1)
    m = 12 * span
    positions = [10 * (i + 1) for i in range(k)]
    for i, shift in enumerate(delta):
        positions[i] += shift
    copies = [bytearray(base) for _ in range(span)]
    if k % 2:
        copies[positions[0]].insert(0, 0)
        row = copies[positions[1]]
        row[row.index(0)] = 1
        copies[positions[2]].remove(1)
        positions = positions[3:]
    for i, pos in enumerate(positions):
        row = copies[pos]
        row[row.index(i % 2)] = 1 - i % 2
    prefix = bytearray().join(copies)
    word = prefix + base * (m - span)
    if not len(word) == period(word) == m * len(base):
        raise ArithmeticError(
            'failed check for len(word) == period(word) == m * len(base)'
        )
    if sum(word) != m * sum(base):
        raise ArithmeticError('failed check for sum(word) == m * sum(base)')
    if cyclic_distance(word, base, len(word)) != k:
        raise ArithmeticError(
            'failed check for cyclic_distance(word, base, len(word)) == k'
        )
    full = abs(2 ** len(word) - 3 ** sum(word))
    local = numerator(prefix) - numerator(base * span)
    if local == 0:
        raise ArithmeticError('failed check for local != 0')
    x = fixed_point(word)
    y = fixed_point(base)
    if (x - y).denominator != full // gcd(full, local):
        raise ArithmeticError(
            'failed check for (x - y).denominator == full // gcd(full, local)'
        )
    if x.denominator * y.denominator * abs(local) < full:
        raise ArithmeticError(
            'failed check for x.denominator * y.denominator * abs(local) >= full'
        )
    return min((word[i:] + word[:i] for i in range(len(word))))


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    checker.check('lower bound on log base three of two', 2**8 > 3**5, '5/8')
    # Clear the denominator in (79/19) H_2(5/8) < 4.
    checker.check(
        'entropy',
        2 ** (79 * 24 - 4 * 19 * 8) < 5 ** (5 * 79) * 3 ** (3 * 79),
        'power below four',
    )
    for digits in ('001',) if args.quick else ('001', '110', '01'):
        base = bytes(map(int, digits))
        for k in range(2, 8):
            cycles = {
                bytes(bounded(base, k, delta)) for delta in product(range(2), repeat=2)
            }
            checker.check(
                str((digits, k)), len(cycles) == (3 if k == 2 else 4), str(len(cycles))
            )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
