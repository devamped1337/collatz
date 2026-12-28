"""Check scale selection, half rows, area divisibility, and period forcing.

Run from the repository root with uv run --no-sync python and this file.
Both modes take a few seconds or less and use exact integers. Quick mode
uses one prefix length and smaller periods. No state bound is tested.
"""

from collections import defaultdict
from math import gcd

from tools import Checker, evidence_parser


def scale(k):
    for n in range(k + 7, 2 * k + 8):
        width = 2**n
        m = 1
        while m < 2 * width:
            m *= 3
        for b in range(1, 2 ** (k // 5) + 1):
            remainder = (b * width) % m
            if min(remainder, m - remainder) * 2 ** (3 * k // 5) <= b * m:
                break
        else:
            return n, m
    raise ArithmeticError('no separated scale')


def groups(k):
    n, m = scale(k)
    width = 2**n
    length = width // 2
    parts = defaultdict(list)
    for prefix in range(2**k, 2 ** (k + 1)):
        start = 0 if (width * prefix) % m + length <= m else length
        c, d = divmod(width * prefix + start, m)
        if d + length > m or c.bit_length() > k + 1:
            return None
        key = start, c.bit_length(), d % 3, 10 * d // length
        parts[key].append((prefix, c, d))
    triangles = 0
    for part in parts.values():
        if len(part) < 2:
            continue
        a, c, d = part[0]
        x, y, _ = part[1]
        offsets = {t for _, _, t in part}
        if len(offsets) != len(part) or 10 * (max(offsets) - min(offsets)) > length:
            return None
        g = gcd(*(t - d for t in offsets))
        if g % 3:
            return None
        areas = [(x - a) * (v - c) - (y - c) * (u - a) for u, v, _ in part[2:]]
        if any(area % g or abs(area) > 2 ** (k + 1) for area in areas):
            return None
        triangles += int(any(areas))
    return n, m, sum(map(len, parts.values())), len(parts), triangles


def period_forcing(limit):
    # Equalities at distances a and b connect all indices in each gcd class.
    for b in range(2, limit + 1):
        for a in range(1, b):
            pending = [0]
            reached = {0}
            while pending:
                i = pending.pop()
                for j in (i - a, i + a, i - b, i + b):
                    if 0 <= j < a + b and j not in reached:
                        reached.add(j)
                        pending.append(j)
            if reached != set(range(0, a + b, gcd(a, b))):
                return False
    return True


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    check.check('prefixes at k = 10', groups(10) == (20, 4782969, 1024, 409, 250))
    if not args.quick:
        check.check('prefixes at k = 15', groups(15) == (22, 14348907, 32768, 414, 227))
    check.check('gcd period forced by a pair', period_forcing(20 if args.quick else 80))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
