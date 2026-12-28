"""Enumerate actual and prescribed prefixes and check rational returns.

Run at the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15537_cycle_minima_in_a_prescribed_prefix/evidence/main.py
The repository tools are required. Exact integer and rational calculations
take a few seconds or less. The quick run uses fewer weights. The counts
illustrate finite identities, without estimating an asymptotic constant.
"""

from fractions import Fraction
from itertools import combinations
from math import comb, gcd

from tools import Checker, evidence_parser


def require(condition, detail):
    if not condition:
        raise ArithmeticError(str(detail))


def prefix(x, k, prescribed=None):
    word = []
    y = x
    for i in range(k):
        bit = y.numerator % 2 if prescribed is None else prescribed[i]
        word.append(bit)
        y = (3 * y + 1) / 2 if bit else y / 2
        require(y >= x, (x, word, y))
    return tuple(word), y


def row(x, word, y, t):
    k = len(word)
    ratio = 3**t * (y + 1) / x
    length = ((ratio.numerator - 1) // ratio.denominator).bit_length()
    phase = 1 - ratio / (1 << length)
    require(0 <= phase < Fraction(1, 2), (x, y, length, t))
    delta = (1 << (k + length)) - 3 ** (sum(word) + t)
    require(delta * (3 * x + 1) >= 1 << (k + length), (x, word, delta))
    hits = full = count = 0
    for positions in combinations(range(length), t):
        count += 1
        suffix = tuple(int(i in positions) for i in range(length))
        carry = 0
        for i, bit in enumerate(word + suffix):
            if bit:
                carry = 3 * carry + (1 << i)

        # Iterate at the unreduced denominator, checking every parity.
        value = carry
        least = True
        for i, bit in enumerate(word + suffix):
            require(value % 2 == bit, (word, positions, i))
            if i and value <= carry:
                least = False
            if 0 < i <= k and carry < x * delta:
                require(value > carry, (word, positions, 'weak comparison'))
            value = (3 * value + delta) // 2 if bit else value // 2
        require(value == carry, (word, positions, 'return'))

        # Compute the displacement again using the suffix alone.
        c = sum((1 << i) * 3 ** (t - j - 1) for j, i in enumerate(positions))
        error = (1 << length) * x - 3**t * y - c
        require(delta * x - carry == (1 << k) * error, (word, positions, error))
        if x.denominator == y.denominator == 1:
            require(
                error.denominator == 1
                and gcd(error.numerator, delta) == gcd(carry, delta),
                (x, word, positions),
            )
        if least and x * delta / 2 < carry < x * delta:
            require(0 < error < x * (1 << (length - 1)), (x, positions, error))
            hits += 1
            full += gcd(carry, delta) == 1
    require(count == comb(length, t), (word, length, t, count))
    return count, hits, full, int(0 < phase < 1 / (6 * (3 * x + 1)))


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    rows = []
    for x, k in ((1, 6), (3, 2), (7, 3), (27, 9), (31, 8)):
        x = Fraction(x)
        word, y = prefix(x, k)
        for t in range(2, 5 if args.quick else 8):
            rows.append(row(x, word, y, t))
    totals = tuple(map(sum, zip(*rows, strict=True)))
    formal = Fraction(8, 17)
    word, y = prefix(formal, 2, (1, 0))
    sample = row(formal, word, y, 2)
    expected = (682, 49, 43, 0) if args.quick else (18196, 599, 528, 0)
    check.check(
        'integer centers, minima, full denominators and phases',
        totals == expected,
        str(totals),
    )
    check.check('six steps from one with three extra ones', rows[1] == (20, 3, 2, 0))
    check.check(
        'formal input with phase in the stated range',
        sample == (10, 2, 2, 1),
        str(sample),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
