"""Check independent swaps with exact arithmetic.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word/evidence/main.py
Add --quick for a small sample. Allow a few seconds locally.
These finite tests do not establish the limiting assertions.
"""

from fractions import Fraction
from itertools import product
from math import lcm, prod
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


def check(base, primes):
    r = len(primes)
    count = prod(primes)
    index = next((j for j in range(len(base) - 1) if base[j] != base[j + 1]))
    swapped = bytearray(base)
    swapped[index], swapped[index + 1] = (swapped[index + 1], swapped[index])

    def schedule(slots, copies):
        word = bytearray()
        for j in range(copies):
            for i in range(r):
                word.extend(swapped if i in slots and j % primes[i] == 0 else base)
        return word

    word = schedule(range(r), count)
    if period(word) != len(word):
        raise ArithmeticError('failed check for period(word) == len(word)')
    if len(word) * sum(base) != sum(word) * len(base):
        raise ArithmeticError(
            'failed check for len(word) * sum(base) == sum(word) * len(base)'
        )
    expected = (1 - r) * fixed_point(base)
    denominators = []
    for i, p in enumerate(primes):
        single = schedule([i], p)
        expected += fixed_point(single)
        denominators.append(abs(2 ** len(single) - 3 ** sum(single)))
    actual = fixed_point(word)
    if actual != expected:
        raise ArithmeticError('failed check for actual == expected')
    if lcm(*denominators) % actual.denominator:
        raise ArithmeticError(
            'failed check for not lcm(*denominators) % actual.denominator'
        )
    marks = [j for j in range(count * r) if j // r % primes[j % r] == 0]
    if len(marks) != sum((count // p for p in primes)):
        raise ArithmeticError(
            'failed check for len(marks) == sum((count // p for p in primes))'
        )
    hits = set(marks)
    isolated = sum(
        (
            all(((j + i) % (count * r) not in hits for i in (-3, -2, -1, 1, 2, 3)))
            for j in marks
        )
    )
    distance = cyclic_distance(word, base, len(word))
    if not max(1, isolated - 1) <= distance <= 2 * len(marks):
        raise ArithmeticError(
            'failed check for max(1, isolated - 1) <= distance <= 2 * len(marks)'
        )
    return (len(word), actual.denominator.bit_length(), distance, 2 * len(marks))


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    for primes in ((5, 7),) if args.quick else ((5, 7), (11, 13), (5, 7, 11)):
        results = [
            check(base, primes)
            for size in range(2, 5)
            for base in product((0, 1), repeat=size)
            if period(base) == size
        ]
        checker.check(str(primes), len(results) == 20, str(len(results)))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
