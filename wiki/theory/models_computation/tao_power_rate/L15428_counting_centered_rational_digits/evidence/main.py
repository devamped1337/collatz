"""Check centered rational digits, tail intervals and shortcut displacements.

Run from the repository root with uv run --no-sync python and this file.
Use the standard library and tools with exact integers and fractions.
The full run takes a few seconds. The quick run reduces the denominator
exponents and parity depths. Neither checks an asymptotic estimate.
"""

from collections import Counter
from fractions import Fraction
from math import comb

from tools import Checker, evidence_parser


def tails(a, d, marks):
    """Generate integer tails backwards, with no trailing zeros."""
    if not marks:
        yield 0, ()
        return

    limit = (a + d) // 2
    for x, word in tails(a, d, marks - 1):
        for c in range(-limit, limit + 1):
            if not c or (a * x + c) % d:
                continue
            y = (a * x + c) // d
            digits = (c, *word)
            yield y, digits
            # Each reversed zero consumes a factor of d.
            while y % d == 0:
                y = a * y // d
                digits = (0, *digits)
                yield y, digits


def interval(a, d, word):
    """Intersect all legal half-open ranges for the incoming state."""
    left, right = Fraction(-1, 2), Fraction(1, 2)
    scale, slope, offset = 1, 1, 0
    for c in word:
        slope, offset = d * slope, d * offset + c * scale
        scale *= a
        left = max(left, Fraction(-scale - 2 * offset, 2 * slope))
        right = min(right, Fraction(scale - 2 * offset, 2 * slope))
        if left >= right:
            return None
    return left, right


def representative(q, modulus):
    residue = q.numerator * pow(q.denominator, -1, modulus)
    return (residue + modulus // 2) % modulus - modulus // 2


def digits(a, d, q):
    """Read the word directly by modular reduction."""
    modulus, previous = 1, 0
    word = []
    while q.denominator != 1 or 2 * abs(q.numerator) >= modulus:
        q *= d
        current = representative(q, a * modulus)
        c, remainder = divmod(current - d * previous, modulus)
        if remainder:
            raise ValueError('nonintegral digit')
        word.append(c)
        previous = current
        modulus *= a
    while word and not word[-1]:
        word.pop()
    return tuple(word)


def count(a, d, depth, terminal):
    """Use every residue and each legal tail with at most three total marks."""
    counts = Counter()
    seen = set()
    scale = Fraction(a, d) ** depth
    for residue in range(a**depth):
        u = Fraction(residue, a**depth)
        if 2 * u >= 1:
            u -= 1
        start = scale * u
        head = digits(a, d, start)
        if len(head) > depth:
            raise ValueError('prefix extends beyond the denominator exponent')
        k = sum(c != 0 for c in head)
        for r in range(4 - k):
            for left, right, x, word in terminal[r]:
                if left <= u < right:
                    q = start + scale * x
                    expected = head + (0,) * (depth - len(head)) + word if r else head
                    if q in seen or digits(a, d, q) != expected:
                        raise ValueError(f'duplicate or incorrect word for {q}')
                    seen.add(q)
                    counts[k + r] += 1
    return [counts[k] for k in range(4)]


def shortcut(q, i):
    """Compare the two paths in each residue class for the first 2i steps."""
    r = representative(q * 3**i, 4**i)
    balanced = 0
    for x in range(4**i):
        first, second = x + q, x + Fraction(r, 3**i)
        odd = 0
        for _ in range(2 * i):
            bit = first.numerator % 2
            if bit != second.numerator % 2:
                return False
            odd += bit
            first = (3**bit * first + bit) / 2
            second = (3**bit * second + bit) / 2
        if odd == i:
            balanced += 1
            if first - second != (q * 3**i - r) / 4**i:
                return False
    return balanced == comb(2 * i, i)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    limits = (
        [
            (4, 3, 4, [1, 12, 56, 132]),
            (5, 4, 2, [1, 8, 18, 6]),
        ]
        if args.quick
        else [
            (4, 3, 7, [1, 21, 191, 984]),
            (5, 4, 4, [1, 16, 98, 278]),
        ]
    )
    for a, d, limit, expected in limits:
        print(f'Base {a}/{d}, denominator exponents 0 through {limit}')
        terminal = []
        for r in range(4):
            cases = []
            for x, word in tails(a, d, r):
                allowed = interval(a, d, word)
                if allowed is not None:
                    cases.append((*allowed, x, word))
            terminal.append(cases)
        if a == 4:
            for r, inner, outer in [(1, 3, 2), (2, 9, 3)]:
                lo, hi = Fraction(1, inner), Fraction(1, outer)
                intervals = sorted((left, right) for left, right, _, _ in terminal[r])
                check.check(
                    f'exact intervals with {r} tail marks',
                    intervals == [(-hi, -lo), (lo, hi)],
                    str(intervals),
                )
        for depth in range(limit + 1):
            counts = count(a, d, depth, terminal)
            print(depth, counts)
            leading = [(a - 1) ** k * comb(depth, k) for k in range(4)]
            check.check(
                f'{a}/{d} prefixes at exponent {depth}',
                counts[0] == 1
                and all(n >= m for n, m in zip(counts, leading, strict=True)),
            )
            if a == 4:
                check.check(
                    f'four thirds at exponent {depth}',
                    counts[1] == 3 * depth
                    and counts[2] == 9 * comb(depth, 2) + min(depth, 2),
                )

        check.check(f'{a}/{d} final census', counts == expected, str(counts))

    check.check(
        'opposite four-thirds shifts share a centered tie',
        digits(4, 3, Fraction(-2, 3)) == (-2,)
        and digits(4, 3, Fraction(2, 3)) == (-2, 3),
    )
    check.check(
        'proper divisor of the composite denominator',
        digits(5, 4, Fraction(1, 2)) == (2,),
    )

    limit = 2 if args.quick else 4
    print(f'Shortcut depths 0 through {2 * limit}')
    for q in [Fraction(-2), Fraction(5), Fraction(-8, 9), Fraction(13, 27)]:
        check.check(f'displacement {q}', all(shortcut(q, i) for i in range(limit + 1)))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
