"""Check signed prefixes, inverse suffixes, and actual visit-five columns.

Run from the repository root with uv run --no-sync python and this file.
The exact integer checks take a few seconds. Quick mode uses fewer rows
and a smaller octave. Neither mode checks a limiting estimate or a miss.
"""

from tools import Checker, evidence_parser


def path(x, h):
    count = 0
    for _ in range(h):
        count += x % 2
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return x, count


def suffix(t, k):
    length = 0
    for _ in range(k):
        d = next(i for i in range(1, 7) if (t << i) % 9 in (4, 7))
        t = ((t << d) - 1) // 3
        length += d
    return t << (6 * k - length)


def lifts(k):
    m, h = 3**k, 6 * k
    prefixes = 0
    suffixes = set()
    for s in range(m):
        a = -s * pow(m, -1, 2**h) % 2**h
        q, rem = divmod(m * a + s, 2**h)
        if rem or not 0 <= q < m:
            return None
        for t in range(m):
            z = t - s
            y, j = path(z, h)
            if z and not 0 < abs(y) * 2**h <= abs(z) * 4**j:
                return None
            b = 3**j * q + y
            if not 0 <= b < m * 3**j:
                return None
            for u in (1, 17):
                n = (u << h) + a
                if path(m * n + t, h) != (m * 3**j * u + b, j):
                    return None
            prefixes += 1
        if s % 3:
            r = suffix(s, k)
            if not 0 < r < 2**h:
                return None
            for n in (0, 1, 17):
                if path((n << h) + r, h) != (m * n + s, k):
                    return None
            suffixes.add(r)
    return prefixes, len(suffixes)


def visit_five(x):
    for _ in range(512):
        if x in (1, 5):
            return int(x == 5)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    raise ArithmeticError(f'unsettled visit test at {x}')


def columns(k, b):
    m = 3**k
    witnesses = {}
    for n in range(2**b, 2 ** (b + 1)):
        word = sum(visit_five(m * n + t) << t for t in range(m))
        witnesses.setdefault(word, n)
    for s in range(m):
        for mask in (0, 2**m - 1):
            target = (1 << s) ^ mask
            if target not in witnesses:
                return None
            n = witnesses[target]
            for t in range(m):
                if t % 3:
                    x = (n << (6 * k)) + suffix(t, k)
                    if visit_five(x) != (target >> t) % 2:
                        return None
    return len(witnesses)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    for k in range(1, 3 if args.quick else 5):
        check.check(
            f'all signed lifts and unit suffixes at depth {k}',
            lifts(k) == (9**k, 2 * 3 ** (k - 1)),
        )
    check.check(
        'three rows, both orientations and binary witnesses', columns(1, 7) == 7
    )
    if not args.quick:
        check.check(
            'nine rows, both orientations and binary witnesses', columns(2, 14) == 360
        )
    check.check(
        'counted merger can lose a visit after crossing a defect',
        path(2, 4) == path(3, 4) == (2, 2) and visit_five(2) != visit_five(3),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
