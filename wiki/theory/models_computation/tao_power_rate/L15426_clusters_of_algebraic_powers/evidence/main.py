"""Check recurrence marks, polynomial shifts and the rational lag cover.

Run from the repository root with uv run --no-sync python and this file.
Use integer squares and exact fractions with the standard library and tools.
The full run takes a few seconds. The quick run shortens each window and
uses fewer starts. Neither run tests the asymptotic constants or interpolation.
"""

from fractions import Fraction
from math import isqrt

from tools import Checker, evidence_parser


def critical(n):
    """Use the base sqrt(2) with reciprocal polynomial 1 - 2 X^2."""
    near, marks = [], set()
    for i in range(n):
        square = 1 << i
        a = (isqrt(4 * square) + 1) // 2
        near.append(a)
        if 9 * square <= (3 * a - 1) ** 2 or 9 * square >= (3 * a + 1) ** 2:
            marks.add(i)
    failures = {i for i in range(2, n) if near[i] != 2 * near[i - 2]}
    print('Critical base, distances and recurrence failures', len(marks), len(failures))
    expected = (17, 20) if n == 96 else (68, 101)
    return (len(marks), len(failures)) == expected and all(
        i in marks or i - 2 in marks for i in failures
    )


def lag(p, q):
    """Use a finite lower bound for the threshold to choose an admissible lag."""
    s = Fraction(q, p)
    lower = (1 - s) * sum(s ** (j - 1) for j in range(1, 129) if j.bit_count() % 2)
    threshold = lower - Fraction(1, 100)
    b = 1
    while 4 * s ** (2**b) >= 2 * s * (lower - threshold) or 2 * s ** (2**b) >= 1:
        b += 1
    return threshold, b


def verify(p, q, start, n, threshold, b, width):
    m = 2**b
    beta = Fraction(p, q)
    values = [start * beta**i for i in range(n)]
    near = [round(x) for x in values]
    errors = [x - a for x, a in zip(values, near, strict=True)]
    failures = [i for i in range(1, n) if q * near[i] != p * near[i - 1]]
    for i in failures:
        if max(abs(errors[i]), abs(errors[i - 1])) * (p + q) < 1:
            return False

    # Take three differences after subtracting a quadratic polynomial.
    moved = [x - Fraction(i * i - 7 * i + 1, 41) for i, x in enumerate(values)]
    far = {i for i, x in enumerate(moved) if 8 * (p + q) * abs(x - round(x)) >= 1}
    for i, x in enumerate(values[:-3]):
        y = x * (beta - 1) ** 3
        if (p + q) * abs(y - round(y)) >= 1 and far.isdisjoint(range(i, i + 4)):
            return False

    # Greedily remove intervals covering all bad dates.
    deleted, covered = set(), set(range(m + 1))
    for i, error in enumerate(errors):
        if p * abs(error) > threshold and i not in deleted:
            deleted.update(range(i, i + width + 1))
            covered.update(range(i, i + width + m + 2))

    # A longest periodic prefix needs no more cuts than any valid partition.
    left, pieces = 0, 0
    for i, error in enumerate(errors):
        if i in deleted:
            left, pieces = i + 1, 0
            continue
        if i == left:
            pieces = 1
        elif i - m >= left and (error < 0) != (errors[i - m] < 0):
            left = i
            pieces += 1
            covered.update(range(i, i + m + 1))
        if pieces > 2 * b:
            return False

    scale = 1 - beta ** (-m)
    lagged = [round(scale * x) for x in values[:m]]
    lagged.extend(near[i] - near[i - m] for i in range(m, n))
    if any(abs(x * scale - a) > 1 for x, a in zip(values, lagged, strict=True)):
        return False
    return all(i in covered or q * lagged[i] == p * lagged[i - 1] for i in range(1, n))


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    n = 96 if args.quick else 384
    print('Number of dates', n)
    check.check('critical quadratic base', critical(n))
    for p, q in [(3, 2), (5, 2), (9, 8)]:
        threshold, b = lag(p, q)
        starts = [Fraction(a, 17) for a in range(1, 4 if args.quick else 13)]
        # The first half of this orbit has alternating nearest errors.
        starts.extend([Fraction(-1, 2), Fraction(q ** (n // 2), p + q)])
        print(f'Base {p}/{q}, lag {2**b}, {len(starts)} starts')
        for width in [0, 3, 11]:
            check.check(
                f'{p}/{q} at width {width}',
                all(verify(p, q, x, n, threshold, b, width) for x in starts),
            )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
