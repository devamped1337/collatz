"""Test the two rational endpoint evaluations and balanced meetings.

Use uv run --no-sync python and this file from the repository root.
Both modes take a few seconds or less with exact integer and fractional
arithmetic. The checks do not estimate an asymptotic constant.
"""

from collections import defaultdict
from fractions import Fraction

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1 if x % 2 else x) // 2


def odd_step(x):
    z = 3 * x + 1
    return z // (z & -z)


def sign(x):
    s = 1
    while x % 3 == 0:
        x //= 3
        s = -s
    return s


def character(v):
    return sign(v.numerator) * sign(v.denominator)


def path(x, n):
    """Use individual shortcuts and multiply the correction at odd steps."""
    duration = 0
    correction = Fraction(1)
    while n or x % 2 == 0:
        if x % 2:
            correction *= Fraction(3 * x, 3 * x + 1)
            n -= 1
        x = step(x)
        duration += 1
    return x, duration, correction


def short_period(y, n):
    z = y
    for _ in range(n):
        z = odd_step(z)
        if z == y:
            return True
    return False


def evaluate(limit, n, check):
    positive = defaultdict(Fraction)
    signed = defaultdict(Fraction)
    first = defaultdict(Fraction)
    difference = defaultdict(Fraction)
    correct = True
    for x in range(1, limit + 1, 2):
        y = x
        for _ in range(n):
            y = odd_step(y)
        positive[y] += Fraction(1, x)
        signed[y] += Fraction(sign(x), x)
        signed[odd_step(y)] += Fraction(sign(x), x)
        for e in (0, 1):
            z, h, factor = path(x, n + e)
            correct &= factor == Fraction(3 ** (n + e) * x, (1 << h) * z)
            if not e:
                first[z] += Fraction(1, x)
            difference[z] += Fraction((-1) ** e * character(factor), x)
    check.check(f'correction products at {n}', correct)
    check.check(f'positive rows at {n}', positive == first)
    check.check(
        f'character and common phase at {n}',
        signed.keys() == difference.keys()
        and all(
            difference[z] == character(Fraction(3**n, z)) * w
            for z, w in signed.items()
        ),
    )
    check.check(
        f'period test on the sample at {n}',
        all(short_period(z, n) == (z == 1) for z in signed),
    )
    return tuple(
        sum(w * w for z, w in row.items() if short_period(z, n) == cyclic)
        for cyclic in (False, True)
        for row in (positive, signed)
    )


def balanced(limit, check):
    hits = 0
    for x in range(1, limit + 1, 2):
        y, z = 3 * x, 3 * x + 1
        a = b = 0
        for _ in range(20):
            a += y % 2
            b += z % 2
            y, z = step(y), step(z)
            if y == z and a == b:
                hits += 1
                for q in (a + 1, a + 3):
                    check.check(
                        f'alignment for {x} at {q}',
                        path(3 * x, q)[:2] == path(x, q + 1)[:2],
                    )
                break
    return hits


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    sample = evaluate(15, 2, check)
    expected = (
        Fraction(545836, 12006225),
        Fraction(1784672, 12006225),
        Fraction(98596, 38025),
        Fraction(135424, 38025),
    )
    check.check('depth two squares', sample == expected, str(sample))
    print('Squares through 15 at depth two', sample)
    for n in range(1, 5 if args.quick else 11):
        evaluate(31 if args.quick else 127, n, check)
    hits = balanced(255 if args.quick else 2047, check)
    check.check('number of balanced meetings', hits == (24 if args.quick else 245))
    print('Balanced meetings by shortcut date 20', hits)
    check.check(
        'common endpoint without equal duration',
        path(3, 2)[:2] == (1, 5) and path(1, 3)[:2] == (1, 6),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
