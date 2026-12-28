"""Check the odd-return update and length variation by integer arithmetic.

Use uv run --no-sync python and this file from the repository root.
Both runs take a few seconds or less. The full octave starts at 1024,
the --quick octave at 128. These finite checks do not test a limit or
rule out exceptional orbits.
"""

from fractions import Fraction

from tools import Checker, evidence_parser


def updates(y, n):
    values = [y]
    for _ in range(n):
        y = 3 * y + (y & -y)
        values.append(y)
    return values


def follow(x, n, errors):
    values = updates(x, n)
    y, j = x, 0
    product = Fraction(1)
    entry = None
    record = None
    for t in range(401):
        if y in (1, 2) and entry is None:
            entry = j
        if values[j] != y << t or values[j] != x * 3**j * product:
            errors.append(('product', x, j, t))
        if t == n // 2:
            record = y, j
            continuation = updates(y, n - j)
            if values[j:] != [z << t for z in continuation]:
                errors.append(('restart', x, j, t))

        # Count one factor 4/3 for each departure after cycle entry.
        # A product on s distinct transient odd sites is at most s+1.
        transient = j if entry is None else entry
        ratio = product / Fraction(4, 3) ** (j - transient)
        if not 1 <= ratio <= transient + 1:
            errors.append(('transient', x, j, t))
        if y % 2 == 0:
            y //= 2
        elif j == n:
            return record, values[n].bit_length() - 1
        else:
            product *= Fraction(3 * y + 1, 3 * y)
            j += 1
            y = (3 * y + 1) // 2
    raise ValueError(f'not enough odd departures from {x} by date 400')


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    start = 128 if args.quick else 1024
    # N is the largest integer with (4/3)^N <= X^2.
    n = 0
    while 4 ** (n + 1) <= start**2 * 3 ** (n + 1):
        n += 1
    errors = []
    rows = [follow(x, n, errors) for x in range(start, 2 * start + 1)]
    check.check(
        'shortcut, product, transient, and restart checks', not errors, str(errors[:1])
    )
    check.check(
        'first five updates from seven', updates(7, 5) == [7, 22, 68, 208, 640, 2048]
    )

    merged = total = squares = 0
    for (left, a), (right, b) in zip(rows, rows[1:]):
        if left == right:
            merged += 1
            if a != b:
                errors.append(('agreement', left, a, b))
        total += abs(a - b)
        squares += (a - b) ** 2
    check.check('agreement by the observation date implies equal lengths', not errors)
    expected = (33, 46, 621, 6009) if args.quick else (48, 401, 5535, 66407)
    actual = n, merged, total, squares
    check.check(
        'odd count, merged pairs, and two sums of powers',
        actual == expected,
        str(actual),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
