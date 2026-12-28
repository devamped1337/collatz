"""Test both constructions by exact rational orbit and word calculations.

From the repository root with the repository tools installed, run
uv run --no-sync python wiki/theory/g0_cycles/L15513_balanced_edits_and_small_denominators/evidence/main.py
Full and --quick runs take a few seconds or less. Both test periods,
parities, superposition, and denominator divisibility. Each minimizes
edit distance in small mixed examples, with fewer cases in quick mode.
These examples do not certify the asymptotic estimates.
"""

from fractions import Fraction
from math import gcd, lcm, prod

from tools import Checker, evidence_parser


def point(word):
    carry = 0
    for i, bit in enumerate(word):
        if bit == '1':
            carry = 3 * carry + 2**i
    return Fraction(carry, 2 ** len(word) - 3 ** word.count('1'))


def verify(check, base, periods, block):
    """Check the joint word against the separate short words at one origin."""
    baseline = block(set())
    length, weight = len(baseline), baseline.count('1')
    blocks = []
    for j in range(prod(periods)):
        current = block({i for i, p in enumerate(periods) if j % p == 0})
        if (len(current), current.count('1')) != (length, weight):
            raise ArithmeticError((base, periods, j))
        blocks.append(current)
    word = ''.join(blocks)
    n = len(word)
    start = point(word)
    a, b = start.numerator, start.denominator
    for i, bit in enumerate(word):
        if a % 2 != int(bit) or gcd(a, b) != 1:
            raise ArithmeticError((base, periods, i))
        a = (3 * a + b) // 2 if bit == '1' else a // 2
        if (a == start.numerator) != (i + 1 == n):
            raise ArithmeticError((base, periods, i, 'return'))

    expected = (1 - len(periods)) * point(baseline)
    for i, p in enumerate(periods):
        expected += point(block({i}) + baseline * (p - 1))
    common = lcm(*(abs(2 ** (length * p) - 3 ** (weight * p)) for p in periods))
    ones = word.count('1')
    if len(base) == 1:
        counts = word.count(base) > n // 2 and min(ones, n - ones) == (
            len(periods) + 2
        ) * prod(periods)
    else:
        counts = ones * len(base) == n * base.count('1')
    check.check(
        f'base {base}, periods {periods}, length {n}, denominator bits {b.bit_length()}',
        counts
        and (word + word).index(word, 1) == n
        and start == expected
        and common % b == 0,
    )
    return word


def constant(bit, count):
    marker = '1' if bit == '0' else '0'

    def block(active):
        slots = ''.join('10' if i in active else '01' for i in range(count))
        return marker + slots + marker + bit * (2 * count + 8)

    return block


def mixed(base):
    size = len(base)
    ones = base.count('1')

    def block(active):
        text = base
        for i, width in enumerate((size + 1, size + 2)):
            if i in active:
                text += '0' + '1' * (width * ones) + '0' * (width * (size - ones) - 1)
            else:
                text += base * width
        return text

    return block


def distance(word, base):
    """Minimize edit cost over every rotation and every power, including empty."""
    phases = range(len(base))
    best = len(word)
    for cut in range(len(word)):
        # The empty input can reach phase i by i insertions.
        costs = list(phases)
        for bit in word[cut:] + word[:cut]:
            step = [
                min(costs[i] + 1, costs[i - 1] + (bit != base[i - 1])) for i in phases
            ]
            # A full cycle of consecutive insertions is never needed.
            costs = [min(step[i - j] + j for j in phases) for i in phases]
        best = min(best, costs[0])
    return best


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    for bit in ('0', '1'):
        for periods in ((3, 5), (3, 5, 7)):
            verify(check, bit, periods, constant(bit, len(periods)))
    for base in ('01', '101', '0011', '1110'):
        for periods in ((3, 5), (5, 7), (11, 13)):
            if args.quick and periods != (3, 5):
                continue
            verify(check, base, periods, mixed(base))
    for base, expected in (('01', 14), ('10', 16), ('001', 29), ('110', 26)):
        if args.quick and len(base) > 2:
            continue
        word = verify(check, base, (2, 3), mixed(base))
        d = distance(word, base)
        size = len(base)
        upper = size * (3 * (size + 1) + 2 * (size + 2))
        check.check(
            f'cyclic edit minimum for {base}', 4 <= d == expected <= upper, str(d)
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
