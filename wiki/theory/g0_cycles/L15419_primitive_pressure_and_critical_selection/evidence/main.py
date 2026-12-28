"""Check the cycle inequality and the primitive denominators by exact iteration.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15419_primitive_pressure_and_critical_selection/evidence/main.py
The full run takes a few seconds with the repository tools. The quick
run keeps lengths through 12 and three constructions. Neither checks a
pressure limit or an asymptotic rate.
"""

from fractions import Fraction
from math import gcd, prod

from tools import Checker, evidence_parser


def magnitude(word):
    carry = 0
    for i, bit in enumerate(word):
        if bit:
            carry = 3 * carry + 2**i
    return Fraction(carry, 3 ** sum(word) - 2 ** len(word))


def cycles(limit, expected, check):
    """Walk every surviving prefix and iterate the claimed fixed point."""
    stack = [(b'', 1)]
    marks = 0
    while stack:
        word, power = stack.pop()
        if len(word) < limit:
            for bit in (0, 1):
                new_power = power * 3**bit
                if new_power > 2 ** (len(word) + 1):
                    stack.append((word + bytes([bit]), new_power))
        if not word:
            continue
        marks += 1
        start = magnitude(word)
        b = start.denominator
        a = start.numerator
        r = sum(word)
        d = len(word) - r
        valid = gcd(b, 6) == 1
        for bit in word:
            valid &= a % 2 == bit and (d == 0 or a > b)
            a = (3 * a - b) // 2 if bit else a // 2
        if not valid or a != start.numerator or (d and power > 2**r * (2 + b) ** d):
            check.check(f'cycle inequality and marked orbit of {tuple(word)}', False)
            return
    check.check(
        f'cycle inequality and marked orbits through {limit} ({marks} words)',
        marks == expected,
    )


def primitive(periods, weight, check):
    """Compare the actual period and reduced denominator with the slot formula."""
    blocks = prod(periods)
    size = weight + len(periods)
    word = bytearray()
    for j in range(blocks):
        for q in periods:
            word.extend((1, 0) if j % q == 0 else (0, 1))
        word.extend([1] * (weight - len(periods)))
    x = 2**size
    y = 3**weight
    base = bytearray([0, 1] * len(periods) + [1] * (weight - len(periods)))
    expected = magnitude(base)
    factors = 1
    for i, q in enumerate(periods, 1):
        change = -(2 ** (2 * i - 2)) * 3 ** (weight - i)
        expected += Fraction(change * y ** (q - 1), y**q - x**q)
        factors *= (y**q - x**q) // (y - x)
    value = magnitude(word)
    b = value.denominator
    label = f'periods {periods}, weight {weight}'
    check.check(
        f'{label} gives the predicted magnitude and least period',
        value == expected and (word + word).index(word, 1) == size * blocks,
    )
    check.check(
        f'{label} gives both denominator divisibilities',
        b % factors == 0 and (y - x) * factors % b == 0,
    )

    # Rotate after a minimum of the prefix multipliers.
    start = count = minimum = 0
    for i, bit in enumerate(word, 1):
        count += bit
        if 3 ** (count - minimum) < 2 ** (i - start):
            start, minimum = i, count
    rotated = word[start:] + word[:start]
    power = 1
    for i, bit in enumerate(rotated, 1):
        power *= 3**bit
        if power <= 2**i:
            check.check(f'{label} survives at position {i}', False)
            return
    check.check(
        f'{label} survives with the same denominator',
        magnitude(rotated).denominator == b,
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    limit, marks = (12, 507) if args.quick else (18, 16740)
    cycles(limit, marks, check)
    cases = [((2,), 2), ((3, 5), 5), ((4, 9), 4), ((3, 5, 7), 6), ((3, 5, 7, 11), 8)]
    for periods, weight in cases[:3] if args.quick else cases:
        primitive(periods, weight, check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
