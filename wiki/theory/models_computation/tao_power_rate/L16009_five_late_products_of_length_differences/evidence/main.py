"""Check the forbidden words, interval certificate and late window rules.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16009_five_late_products_of_length_differences/evidence/main.py
Uses Python integers and the shared evidence tools. Allow a few seconds.
Both modes exhaust the finite certificates. Only the shortcut sample changes.
These checks do not estimate the probabilities or verify asymptotic inputs.
"""

from collections import Counter
from itertools import product

from tools import Checker, evidence_parser


def bits(y, n):
    word = ''
    for _ in range(n):
        z = 3 * y + (y & -y)
        word += str(2 + y.bit_length() - z.bit_length())
        y = z
    return word


def products(a, b):
    v = [int(x) - int(y) for x, y in zip(a, b, strict=True)]
    return sum(v), [x * y for x, y in zip(v[:-2], v[2:], strict=True)]


def check_sites(check):
    odds = range(1, 33, 2)
    check.check('growth at seven', 22**3 < 32 * 7**3)
    check.check('growth at 33', 100**3 < 32 * 33**3 and 100**5 < 256 * 33**5)
    for u in odds:
        y = u
        for _ in range(50):
            y = 3 * y + 1
            y //= y & -y
        check.check(f'odd iteration {u}', y == 1)
        if u <= 5:
            check.check(f'zero tail {u}', bits(u, 50) == '0' * 50)
    table = [[], [25, 27], [9, 19], [7, 15, 29, 31], [11, 23, 25, 27]]
    survivors = []
    for i, row in enumerate(table):
        candidates = [u for u in odds if bits(u, 6 - i) == '001001'[i:]]
        check.check(f'suffix {i}', candidates == row)
        for u in candidates:
            shift = 2 * i - int(i >= 3)
            if (u * 33**i << shift) < 100**i << u.bit_length():
                survivors.append((i, u))
    check.check('mantissa', survivors == [(2, 9)])


def check_graph(check):
    labels = ('01', '10', '00', '01', '10', '00')
    edges = ((1,), (0, 2), (3, 5), (4,), (0, 5), (5,))
    rows = (
        ('102113', '000011', '112135'),
        ('011113', '000001', '011115'),
        ('001213', '000201', '001415'),
        ('113134', '002022', '115156'),
        ('011214', '100202', '211416'),
        ('001224', '111222', '122446'),
    )

    def bounds(a, b):
        return tuple(int(row[b]) for row in rows[a])

    for a, b in product(range(3), repeat=2):
        d = labels[a].count('1') - labels[b].count('1')
        check.check(
            f'initial {a},{b}',
            all(x >= y for x, y in zip(bounds(a, b), (d, 0, d), strict=True)),
        )
    steps = [(a, c) for a in range(6) for c in edges[a]]
    check.check(
        'overlap',
        len(steps) == 9 and all(labels[a][1] == labels[c][0] for a, c in steps),
    )
    for (a, c), (b, d) in product(steps, repeat=2):
        v = int(labels[c][1]) - int(labels[d][1])
        p = v * (int(labels[a][0]) - int(labels[b][0]))
        increments = (v - 2 * p, (abs(p) - 3 * p) // 2, v + abs(p) - 3 * p)
        check.check(
            f'edges {a},{c} and {b},{d}',
            all(
                x + t <= y
                for x, t, y in zip(bounds(a, b), increments, bounds(c, d), strict=True)
            ),
        )
    values = [bounds(a, b) for a, b in product(range(6), repeat=2)]
    check.check('maxima', tuple(map(max, zip(*values, strict=True))) == (4, 2, 6))
    for x, y, n, expected in ((1033, 505, 26, (4, 0, 2)), (7, 9, 4, (-1, -1, 1))):
        d, terms = products(bits(x, n), bits(y, n))
        check.check(f'sharp {x},{y}', (d, sum(terms), sum(map(abs, terms))) == expected)


def check_windows(n, check):
    live = [
        word
        for i in range(2**n)
        if '11' not in (word := format(i, f'0{n}b'))
        and '000' not in word
        and all(word[j : j + 5].count('1') >= 2 for j in range(n - 4))
    ]
    zero = '0' * n
    counts = Counter()
    for a, b in product([*live, zero], repeat=2):
        _, terms = products(a, b)
        mixed = (a == zero) != (b == zero)
        if n == 7:
            s = sum(terms)
            counts[a == zero, b == zero, s] += 1
            check.check(
                f'signed {a},{b}',
                s >= mixed and sum(map(abs, terms)) <= 3 * s and terms.count(-1) <= 1,
            )
        else:
            marks = ''.join(str(abs(t)) for t in terms)
            check.check(
                f'unsigned {a},{b}',
                ('11' not in marks and '00000' not in marks) == mixed,
            )
    if n == 7:
        check.check(
            'live against live',
            [counts[False, False, s] for s in range(6)] == [39, 18, 12, 6, 4, 2],
        )
        check.check(
            'live against zero',
            [counts[False, True, s] for s in range(6)] == [0, 5, 3, 1, 0, 0],
        )
    return len(live)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    check_sites(check)
    check_graph(check)
    sizes = [check_windows(n, check) for n in (7, 8)]
    check.check('live word counts', sizes == [9, 11])
    limit = 64 if args.quick else 1024
    for x in range(1, limit + 1):
        y = lift = x
        for t in range(21):
            check.check(f'lift {x},{t}', lift == y << t)
            if y % 2:
                lift = 3 * lift + (lift & -lift)
                y = 3 * y + 1
            y //= 2
    print('Live words at seven and eight, shortcut starts through', sizes, limit)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
