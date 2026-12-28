"""Check strict root order, record sums, and one periodic rational control.

From the repository root run
uv run --no-sync python \
wiki/theory/models_computation/tao_power_rate/L15449_visits_cycles_and_escape_from_class_counts/evidence/main.py
The only dependencies are the standard library and the repository tools.
Both modes use exact fractions and take a few seconds or less.
The quick mode shortens the words. The infinite extensions used here
are test paths. These checks do not determine a limiting measure.
"""

from fractions import Fraction as Q
from itertools import product
from math import gcd

from tools import Checker, evidence_parser


def enclose(word):
    """Enclose the infinite root with this prefix and a tail of zeros."""
    terms = []
    power = slope = Q(1)
    for bit in word + '0' * 10:
        if bit == '1':
            terms.append((power, slope))
            power *= 2
            slope *= Q(3, 2)
        else:
            terms.append((4 * power, 3 * slope))
            power /= 2
            slope /= 2

    # For the remaining sum, bound each denominator by the first and by one.
    left, right = Q(0), Q(1)
    for _ in range(20):
        u = (left + right) / 2
        value = sum(a * u / (1 + b * u) for a, b in terms)
        tail = 8 * power * u
        if value + tail < 1:
            left = u
        elif value + tail / (1 + 3 * slope * u) > 1:
            right = u
        else:
            break
    return left, right


def records(word):
    level = maximum = 0
    r = total = Q(0)
    for i, bit in enumerate(word, 1):
        step = 1 if bit == '1' else -1
        r = (r + 1) * Q(2) ** (-step)
        level += step
        if level > maximum:
            maximum = level
            total += r
            if r < 1 - Q(1, 1 << level) or total > i:
                raise ArithmeticError(('record bound', word, i))
    return maximum


def order(n, check):
    roots = {w: enclose(w) for w in map(''.join, product('01', repeat=n))}
    flips = swaps = heights = 0
    for word, (lower, _) in roots.items():
        heights += records(word)
        for i, bit in enumerate(word):
            if bit == '0':
                new = word[:i] + '1' + word[i + 1 :]
                if roots[new][1] >= lower:
                    raise ArithmeticError(('flip', word, i))
                flips += 1
            if word[i : i + 2] == '01':
                new = word[:i] + '10' + word[i + 2 :]
                if roots[new][1] >= lower:
                    raise ArithmeticError(('swap', word, i))
                swaps += 1
    check.check('all single changes', flips == n * (1 << (n - 1)))
    check.check('all adjacent swaps', swaps == (n - 1) * (1 << (n - 2)))
    print('First records', heights)


def rational_control(check):
    word = '10' + '1' * 8 + '0101' + '1' * 472 + '0' * 280
    # Evaluate the formal word on zero, then solve for its fixed point.
    offset = Q(0)
    for bit in word:
        offset = (3 * offset + 1) / 2 if bit == '1' else offset / 2
    y = offset / (1 - Q(3 ** word.count('1'), 1 << len(word)))
    x = (2 * y - 1) / 3
    check.check('nonintegral below three', Q(11, 4) < x < 3 and x.denominator > 1)
    check.check('denominator coprime to 720', gcd(x.denominator, 720) == 1)
    check.check('congruence to three', (x - 3).numerator % 120 == 0)
    z = x
    for i, bit in enumerate('1' + word):
        parity = z.numerator % 2
        if parity != int(bit):
            raise ArithmeticError(('parity', i))
        z = (3 * z + 1) / 2 if parity else z / 2
        if z <= x:
            raise ArithmeticError(('minimum', i))
    check.check('periodic after one step', z == y)
    check.check('window constant', 3**251 < 2**400)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    n = 4 if args.quick else 6
    print('Word length', n)
    order(n, check)
    rational_control(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
