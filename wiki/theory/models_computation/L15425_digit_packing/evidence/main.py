"""Check finite digit reductions with integers, using the repository tools.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/L15425_digit_packing/evidence/main.py
Allow a few seconds. With --quick use shorter lists and fewer shifts.
These tests do not bound the number of exceptional scales or verify (H).
"""

from itertools import pairwise, product

from tools import Checker, evidence_parser


def centered(n, modulus):
    r = n % modulus
    return r - modulus if 2 * r >= modulus else r


def groups(marks, width):
    start = end = marks[0]
    for i in marks[1:]:
        if i - end > width:
            yield start, end
            start = i
        end = i
    yield start, end


def check_lists(length):
    """Compare the forward recurrence with grouping in reverse order."""
    total = accepted = 0
    for digits in product(range(-3, 4), repeat=length):
        if not digits[0]:
            continue
        total += 1
        sums = [0]
        for i, digit in enumerate(digits):
            sums.append(4 * sums[-1] + 3**i * digit)
        if abs(sums[-1]) > 3**length:
            continue
        accepted += 1
        if any(abs(s) > 4 * 3**i for i, s in enumerate(sums)):
            return total, accepted, digits
        marks = [i for i, c in enumerate(reversed(digits)) if c]
        for width in range(3):
            prefix = -sums[-1]
            for u, v in groups(marks, width):
                if not prefix:
                    return total, accepted, digits
                g = sum(
                    4 ** (i - u) * 3 ** (v - i) * digits[-1 - i]
                    for i in range(u, v + 1)
                )
                if g % 4 == 0 or abs(g) > 4 ** (v - u + 2):
                    return total, accepted, digits
                prefix += 4**u * 3 ** (length - 1 - v) * g
            if prefix:
                return total, accepted, digits
    return total, accepted, None


def shift(n, h, length):
    """Compute centered numerators and digits for n/3^h."""
    residues = [
        centered(3**i * n * pow(3**h, -1, 4**i), 4**i) for i in range(length + 1)
    ]
    digits = []
    for i, (r, t) in enumerate(pairwise(residues)):
        digit, rem = divmod(t - 3 * r, 4**i)
        if rem or abs(digit) > 3:
            raise ArithmeticError((n, h, i))
        digits.append(digit)
    return residues, digits


def windows(n, power, a, limit):
    """Test the cut sums for the pair n and a n/3^power."""
    b = 3**power
    height = max(a, b)
    radius = (height**4 - 1).bit_length()
    width = (height.bit_length() - 1) // 16
    r, c = shift(n, 0, limit + radius)
    t, f = shift(a * n, power, limit + radius)
    z = []
    for i, (x, y) in enumerate(zip(r, t, strict=True)):
        value, rem = divmod(b * y - a * x, 4**i)
        if rem:
            raise ArithmeticError((n, power, a, i))
        z.append(value)

    marks = [i for i in range(len(c)) if c[i] or f[i]]
    for j in marks:
        if j >= limit:
            break
        left = max(0, j - radius)
        right = j + radius
        s = next((i for i in range(j, left - 1, -1) if not z[i]), left)
        end = next((i for i in range(j + 1, right + 1) if not z[i]), right)
        length = end - s
        inside = [i for i in marks if s <= i < end]
        if not z[end] and inside[-1] != end - 1:
            raise ArithmeticError('unmarked terminal zero')
        if z[s] or z[end]:
            if length < radius:
                raise ArithmeticError('short window')
        elif 4 ** (length + 1) < height:
            raise ArithmeticError('short return between zeros')

        prefix = 3**length * z[s]
        for u, v in groups(inside, width):
            if prefix != 4 ** (u - s) * 3 ** (end - u) * z[u] or (u > s and not prefix):
                raise ArithmeticError((n, power, a, j, u))
            for digits, multiplier in ((f, b), (c, -a)):
                g = sum(
                    4 ** (i - u) * 3 ** (v - i) * digits[i] for i in range(u, v + 1)
                )
                if bool(g) != any(digits[u : v + 1]) or abs(g) > 4 ** (v - u + 2):
                    raise ArithmeticError('group sum')
                prefix += multiplier * 4 ** (u - s) * 3 ** (end - 1 - v) * g
        if prefix != 4**length * z[end]:
            raise ArithmeticError('terminal value')
        yield bool(z[s]), bool(z[end]), width


def check_changes(b, length):
    """Use both zero padding and truncation above the test interval."""
    m = 2 * length + 2
    count = 0
    for y in range(1, b**length):
        if y % b == 0:
            continue
        for x in (y, y * (1 + b**length + b ** (2 * length))):
            count += 1
            digits = [(x // b**i) % b for i in range(m)]
            changes = sum(d != e for d, e in pairwise(digits))
            z = (b - 1) * x
            r = [centered(z, b**i) for i in range(m)]
            large = [(b + 1) * abs(s) >= b**i for i, s in enumerate(r)]
            marks = [i for i, (s, t) in enumerate(pairwise(r)) if s != t]
            if (
                not marks
                or marks[0]
                or any(not (large[i] or large[i + 1]) for i in marks)
            ):
                return count, x
            for h in range(3, m):
                if large[h] and digits[h - 1] == digits[h - 2] == digits[h - 3]:
                    return count, x
            if len(marks) > 6 + 4 * changes:
                return count, x
    return count, None


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    length = 4 if args.quick else 6
    total, accepted, failure = check_lists(length)
    check.check(
        'signed lists', total == 6 * 7 ** (length - 1) and failure is None, str(failure)
    )
    check.check(
        'lists within the size bound',
        accepted == (624 if args.quick else 17062),
        str(accepted),
    )
    check.check('half-open tie for 2/3', shift(2, 1, 1) == ([0, -2], [-2]))
    # The large shift keeps nonzero values at the original window ends.
    bound = 3 if args.quick else 12
    cases = [
        case
        for n in (*range(-bound, bound + 1), 3**200 - 1)
        if n
        for h in (1, 11, 21)
        for a in (1, 5**h)
        for case in windows(n, h, a, 80)
    ]
    check.check(
        'trimmed windows', len(cases) == (1004 if args.quick else 3068), str(len(cases))
    )
    check.check(
        'all zero patterns at the two ends',
        {(s, t) for s, t, _ in cases} == set(product((False, True), repeat=2)),
    )
    check.check('all four gap cutoffs', {w for _, _, w in cases} == set(range(4)))
    for b in (2, 3, 4, 6):
        count, failure = check_changes(b, length)
        check.check(
            f'low changes in base {b}',
            count == 2 * (b - 1) * b ** (length - 1) and failure is None,
            str(failure),
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
