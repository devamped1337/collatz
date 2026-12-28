"""Test determinant intersections and schedules at exact rational points.

From the repository root with the repository tools installed, run
uv run --no-sync python wiki/theory/g0_cycles/L15561_lengths_from_comparable_divisors/evidence/main.py
Both modes take a few seconds or less. Add --quick to reduce the
period lists and the range of determinant indices. These finite tests
do not certify the estimates at translated cuts or the asymptotics.
"""

from fractions import Fraction
from itertools import combinations_with_replacement
from math import gcd, lcm, prod

from tools import Checker, evidence_parser


def intersections(p, q, limit):
    """Check the gcd reduction and each split of the surviving periods."""
    determinant = [q**j - p**j for j in range(limit + 1)]
    count = 0
    for group in combinations_with_replacement(range(1, limit + 1), 3):
        joint = lcm(*(determinant[j] for j in group))
        for m in range(1, limit + 1):
            common = gcd(determinant[m], joint)
            indices = sorted(gcd(m, j) for j in group)
            if common != lcm(*(determinant[i] for i in indices)):
                return group, m, 'intersection'
            for split in range(4):
                small = prod(determinant[i] for i in indices[:split])
                period = lcm(*indices[split:])
                if period > limit or small * determinant[period] % common:
                    return group, m, 'split', split
            count += 1
    return count


def point(word):
    """Compose the chosen branches and solve their fixed point equation."""
    slope = 1
    offset = 0
    for i, bit in enumerate(word):
        if bit == '1':
            slope *= 3
            offset = 3 * offset + 2**i
    return Fraction(offset, 2 ** len(word) - slope)


def schedule(base, periods):
    size, weight = len(base), base.count('1')
    widths = range(size + 1, size + 1 + len(periods))
    length = size * (1 + sum(widths))
    n = lcm(*periods)

    def block(index, active):
        pieces = [base]
        for i, width in enumerate(widths):
            if i in active and index % periods[i] == 0:
                pieces.append(
                    '0' + '1' * (weight * width) + '0' * ((size - weight) * width - 1)
                )
            else:
                pieces.append(base * width)
        return ''.join(pieces)

    word = ''.join(block(j, range(len(periods))) for j in range(n))
    if len(word) != length * n or word.count('1') * size != weight * len(word):
        return 'totals'
    # Test the marked positions on the circle, including runs near the seam.
    doubled = word + word
    for i, width in enumerate(widths):
        pattern = '0' + '1' * (weight * width) + '0'
        starts = [j for j in range(len(word)) if doubled.startswith(pattern, j)]
        first = size * (1 + sum(widths[:i]))
        if starts != list(range(first, len(word), length * periods[i])):
            return 'run', i
    x = point(word)
    a, b = x.numerator, x.denominator
    for j, bit in enumerate(word, 1):
        if a % 2 != int(bit):
            return 'parity', j
        a = (3 * a + b) // 2 if bit == '1' else a // 2
        if (a == x.numerator) != (j == len(word)):
            return 'least period', j
    pieces = []
    determinants = []
    for i, period in enumerate(periods):
        part = ''.join(block(j, {i}) for j in range(period))
        pieces.append(point(part))
        determinants.append(abs(2 ** len(part) - 3 ** part.count('1')))
    if sum(pieces) + (1 - len(pieces)) * point(base) != x:
        return 'superposition'
    if lcm(*determinants) % b:
        return 'denominator'
    return None


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    limit = 6 if args.quick else 12
    expected = limit**2 * (limit + 1) * (limit + 2) // 6
    for p, q in ((3, 4), (8, 9)):
        result = intersections(p, q, limit)
        check.check(
            f'{expected} intersections for {p}/{q}', result == expected, str(result)
        )
    lists = ((6, 10), (6, 10, 15), (5, 7), (8, 12), (6, 12, 18), (9, 9))
    for base in ('01', '101', '0101', '0011', '1110'):
        for periods in lists[:2] if args.quick else lists:
            error = schedule(base, periods)
            check.check(f'base {base}, periods {periods}', error is None, str(error))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
