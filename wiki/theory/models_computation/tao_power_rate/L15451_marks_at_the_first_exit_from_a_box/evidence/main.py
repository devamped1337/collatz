"""Check exact measures at the boundary of a finite shortcut box.

Run from the repository root with uv run --no-sync python and this file.
Allow a few seconds. Add --quick for fewer boxes and dates.
The comparisons concern finite identities only.
"""

from collections import Counter
from fractions import Fraction
from functools import cache

from tools import Checker, evidence_parser


def step(x):
    if x % 2:
        return (3 * x + 1) // 2
    return x // 2


def correction(x):
    if x % 2:
        return Fraction(3 * x, 3 * x + 1)
    return Fraction(1)


@cache
def label(box, x):
    """Return the exit or cycle minimum with its product."""
    path = {}
    d = Fraction(1)
    while x <= box:
        if x in path:
            return min(list(path)[path[x] :]), Fraction(0)
        path[x] = len(path)
        d *= correction(x)
        x = step(x)
    return x, d


def forward(box, n):
    row = Counter()
    for x in range(1, (box << n) + 1):
        y = x
        odds = 0
        for _ in range(n):
            odds += y % 2
            y = step(y)
        if y <= box:
            z, d = label(box, y)
            row[z, d * Fraction(x * 3**odds, y << n)] += Fraction(1, x)
    return row


def inverse(v, n, strict=False):
    paths = [(v, Fraction(1))]
    for i in range(1, n + 1):
        longer = []
        for y, d in paths:
            candidates = [2 * y]
            if y % 3 == 2:
                candidates.append((2 * y - 1) // 3)
            for x in candidates:
                if not strict or x**128 > (v**128 << i):
                    longer.append((x, correction(x) * d))
        paths = longer
    return paths


def cut(box, n):
    """Keep the suffix fixed while taking the prefix difference."""
    row = Counter()
    for b in range(n + 1):
        for v in range(1, (box << b) + 1):
            y = v
            d = Fraction(1)
            for i in range(1, b + 1):
                d *= correction(y)
                y = step(y)
                if (y**128 << i) < v**128:
                    break
            else:
                if y <= box:
                    z, product = label(box, y)
                    for h, sign in [(n - b, 1), (n - b - 1, -1)]:
                        if h >= 0:
                            for x, prefix in inverse(v, h, strict=True):
                                row[z, prefix * d * product] += Fraction(sign, x)
    return row


@cache
def density(h, v):
    if h == 0:
        return Fraction(1)
    result = density(h - 1, 2 * v) / 2
    if v % 3 == 2:
        result += 3 * density(h - 1, (2 * v - 1) // 3) / 2
    return result


def boundary(box, n):
    row = Counter()
    valid = True
    for v in range(box // 2 + 1, 2 * box + 1):
        if v > box and v % 2 == 0:
            z, product = label(box, v // 2)
            sign = 1
        elif v <= box < step(v):
            z, product = step(v), correction(v)
            sign = -1
        else:
            continue
        corrected = Fraction(0)
        for x, d in inverse(v, n - 1):
            row[z, d * product] += Fraction(sign, x)
            corrected += d / x
        valid &= corrected * v == density(n - 1, v)
    return row, valid


def early(box, depth):
    """List exact first-exit dates, labels and rescaled losses."""
    direct = Counter()
    for start in range(box // 2 + 1, box + 1):
        x = start
        d = Fraction(1)
        for j in range(1, depth + 1):
            d *= correction(x)
            x = step(x)
            if x > box:
                direct[j, x, box * (1 - d)] += Fraction(1, 2 * start)
                break
    words = Counter()
    for j in range(1, depth + 1):
        modulus = 1 << j
        for word in range(modulus):
            # Site at i equals (a * start + b) / 2^i.
            a, b = 1, 0
            upper = box
            for i in range(j):
                upper = min(upper, ((box << i) - b) // a)
                if (word >> i) % 2:
                    a, b = 3 * a, 3 * b + (1 << i)
            lower = max(box // 2, ((box << j) - b) // a)
            residue = -b * pow(a, -1, modulus) % modulus
            last = upper - (upper - residue) % modulus
            for x in range(last, lower, -modulus):
                z = (a * x + b) // modulus
                words[j, z, Fraction(box * b, a * x + b)] += Fraction(1, 2 * x)
    return direct == words, len(direct)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    boxes = [9, 32] if args.quick else [9, 17, 32, 81, 243]
    depth = 3 if args.quick else 5
    for box in boxes:
        valid_cut = valid_boundary = valid_density = True
        last = forward(box, 0)
        for n in range(1, depth + 1):
            row = forward(box, n)
            difference = row.copy()
            difference.subtract(last)
            last = row
            boundary_row, valid = boundary(box, n)
            valid_cut &= difference == cut(box, n)
            valid_boundary &= difference == boundary_row
            valid_density &= valid
        check.check(f'tilted cuts at {box}', valid_cut)
        check.check(f'signed boundary at {box}', valid_boundary)
        check.check(f'corrected weights at {box}', valid_density)
        valid, count = early(box, 2 * depth)
        check.check(f'first-exit words at {box}', valid)
        print('Box, early exit atoms', box, count)
    check.check('cycle product is zero', label(9, 5) == (1, 0))
    check.check('first exit before return', label(9, 7) == (11, Fraction(21, 22)))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
