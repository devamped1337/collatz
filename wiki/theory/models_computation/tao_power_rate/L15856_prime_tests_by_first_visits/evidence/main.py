"""Exact checks of first entrance, translated windows and progression weights.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15856_prime_tests_by_first_visits/evidence/main.py
from the root. Use --quick for odd starts and fewer moduli. At s=8 compare
the direct score with continuation from the first small site, and check
binary prefixes on unit classes. Python integers and fractions with tools,
a few seconds. No prime estimate, asymptotic limit or escape is tested.
"""

from collections import Counter
from fractions import Fraction
from math import gcd

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1 if x % 2 else x) // 2


def advance(x, length):
    j = 0
    for _ in range(length):
        j += x % 2
        x = step(x)
    return x, j


def table(s, distinct):
    selected = set()
    earlier = set()
    sizes = Counter()
    for x in range(1, s * s + 1):
        path = [x]
        excess = 0
        candidate = None
        for _ in range(s * s):
            excess += 2 * (path[-1] % 2) - 1
            path.append(step(path[-1]))
            if excess == s and candidate is None:
                candidate = path[-1], len(path) == len(set(path))
        if candidate is not None:
            y, simple = candidate
            width = y.bit_length()
            if (simple or not distinct) and y not in earlier and sizes[width] < width:
                selected.add(y)
                sizes[width] += 1
        earlier.update(path)
    return selected


def visit(x, sites, limit):
    j = 0
    for h in range(limit + 1):
        if x in sites:
            return h, j, x
        j += x % 2
        x = step(x)
    return None


def check_scores(check, quick):
    s = 8
    v = ((4 ** (s * s) // 3 ** (s * s)).bit_length() - 1) // 2
    targets = table(s, True)
    check.check('table', v == 13 and targets == table(s, False) == {233})
    small = range(1, (1 << s) + 1)
    deadline = 5 * (v + 1 + s)
    frequencies = Counter()
    starts = 0
    for x in range(1, (2 << v) + 1, 2 if quick else 1):
        starts += 1
        direct = visit(x, targets, deadline)
        entrance = visit(x, small, deadline)
        continued = None
        if entrance is not None:
            t, i, w = entrance
            tail = visit(w, targets, deadline - t)
            if tail is not None:
                h, j, y = tail
                continued = t + h, i + j, y
        check.check(f'entrance {x}', direct == continued)
        if direct is None:
            continue
        h, j, y = direct
        lower = (1 << v) * 3**j
        excess = 2 * j - h
        inside = lower <= y << h < 2 * lower
        check.check(f'one date {x}', inside == (h == ((lower - 1) // y).bit_length()))
        if inside and abs(excess) <= s:
            frequencies[(excess > 0) - (excess < 0)] += 1
    return starts, tuple(frequencies[i] for i in (-1, 0, 1))


def check_classes(check, quick):
    classes = 0
    for d in range(1, 5 if quick else 8):
        for ell in range(2 if quick else 3):
            q = (1 << d) * 3**ell
            for a in range(1, q):
                if gcd(a, q) != 1:
                    continue
                classes += 1
                x = a + 100 * q
                r, i = advance(a, d)
                w, count = advance(x, d)
                stride = 3 ** (i + ell)
                offset = r - Fraction(3**i * a, 1 << d)
                key = d, ell, a
                check.check(
                    f'progression {key}',
                    count == i
                    and w == r + 100 * stride
                    and advance(x + q, d) == (w + stride, i)
                    and Fraction(q, x) == stride / (w - offset),
                )
                for h in range(11):
                    y, j = advance(w, h)
                    endpoint, total = advance(x, d + h)
                    old = Fraction(endpoint << (d + h), 3**total)
                    new = Fraction(y << h, 3**j) * Fraction(1 << d, 3**i)
                    check.check(
                        f'translated window {key} {h}',
                        old == new and 2 * total - d - h == (2 * j - h) + (2 * i - d),
                    )
    return classes


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    starts, signs = check_scores(check, args.quick)
    classes = check_classes(check, args.quick)
    limit = 8 if args.quick else 32
    for s in range(1, limit + 1):
        d = 2 * s + 2
        a = -pow(3, -1, 1 << d) % (1 << d)
        check.check(
            f'opposite shifts {s}',
            advance(1, d)[1] == s + 1 and advance(a, d)[1] == 1,
        )
    actual = starts, signs, classes
    print('Starts, negative/tied/positive records, unit classes', actual)
    expected = (
        (8192, (112, 56, 887), 45) if args.quick else (16384, (325, 149, 1786), 1143)
    )
    check.check('coverage and signed records', actual == expected)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
