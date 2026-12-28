"""Check the exact nine-map certificates and their restrictions."""

import csv
from fractions import Fraction as Q
from pathlib import Path

from tools import Checker


def verify(ok, context):
    if not ok:
        raise ValueError(context)


def column(i, v):
    return 3 ** (i // 2) * v + 2 - i % 2


def arrives(x):
    """Follow the rational shortcut orbit only as far as its first integer."""
    y = x.denominator
    while y % 3 == 0:
        y //= 3
    verify(y == 1, 'outside the allowed domain')
    while x.denominator > 1:
        x = (3 * x + 1) / 2 if x.numerator % 2 else x / 2
    return x == 0


def counted(i, v, steps):
    x, h = column(i, v), i // 2
    for _ in range(steps):
        bit = x.numerator % 2
        x = (3**bit * x + bit) / 2
        h += bit
    return x, h


def check_patterns(root):
    with (root / 'nine-split-examples.tsv').open(encoding='utf-8') as f:
        rows = csv.DictReader(f, delimiter='\t')
        observed = set()
        for row in rows:
            m = int(row['row_mask'])
            v = Q(int(row['numerator']), int(row['denominator']))
            actual = sum(1 << i for i in range(9) if arrives(column(i, v)))
            verify(m == actual and m not in observed, ('pattern', m, v))
            observed.add(m)
    verify(observed == set(range(512)) - {73, 201, 310, 438}, 'pattern coverage')
    return observed


def check_splits(root):
    positive = set()
    for line in (
        (root / 'two-class-prefixes.txt').read_text(encoding='utf-8').splitlines()
    ):
        m, n, r = map(int, line.split())
        verify(m not in positive and 0 <= r < 2**n, ('prefix', m))
        row = [counted(i, Q(r), n) for i in range(9)]
        check = sum(1 << i for i, x in enumerate(row) if x == row[0])
        verify(len(set(row)) == 2 and check == m, ('counted classes', m))
        positive.add(m)
    verify(positive == set(range(1, 511, 2)) - {73, 201}, 'full split coverage')
    count = 0
    residual = set()
    for chosen in range(1, 512):
        first = chosen & -chosen
        for left in range(1, chosen):
            if left & ~chosen or not left & first:
                continue
            count += 1
            if not any(p & chosen in {left, left ^ chosen} for p in positive):
                residual.add((chosen, left))
    verify(
        count == 9330 and residual == {(383, 73), (511, 73), (511, 201)}, 'restrictions'
    )
    return positive, residual


def check_exceptions():
    active = set(range(9)) - {7}
    side = {0, 3, 6}
    pairs = (
        (0, 1, (2, 3)),
        (0, 3, (0, 1)),
        (1, 1, (5, 6)),
        (1, 3, (3, 4)),
    )
    for phase, residue, pair in pairs:
        verify(set(pair) <= active and len(set(pair) & side) == 1, 'pair colors')
        verify(
            len({counted(i + phase, Q(residue), 3) for i in pair}) == 1, 'early merger'
        )
    cycles = [
        (0,),
        (1, 2),
        (-1,),
        (-5, -7, -10),
        (-17, -25, -37, -55, -82, -41, -61, -91, -136, -68, -34),
    ]
    pool = {z for cyc in cycles for z in cyc}
    for cyc in cycles:
        for x, y in zip(cyc, cyc[1:] + cyc[:1], strict=True):
            verify((3 * x + 1 if x % 2 else x) == 2 * y, 'cycle edge')
    tests = [
        (0, 5, (3, 1, 0), Q(-3)),
        (0, 7, (5, 3, 2), Q(-1)),
        (1, 5, (6, 4, 3), Q(-1, 3)),
        (1, 7, (8, 6, 5), Q(-1, 9)),
    ]
    for phase, r, triple, root in tests:
        a, b, c = triple
        verify(
            set(triple) <= active and (a in side) == (c in side) != (b in side),
            'colors',
        )
        verify((root.numerator - r * root.denominator) % 8 == 0, 'residue')
        for arg in (Q(r), root):
            x, h = counted(a + phase, arg, 3)
            verify(counted(b + phase, arg, 3) == (3 * x + 2, h + 1), 'middle')
            verify(counted(c + phase, arg, 3) == (9 * x + 8, h + 2), 'upper')
            if arg == root:
                verify(x == -1, 'exceptional starting argument')
        data = {i: counted(i + phase, root, 13) for i in active}
        verify(all(z in pool for z, _ in data.values()), 'cycle membership')
        verify(len(set(data.values())) >= 7, 'class count')
        verify(sum(z == 0 for z, _ in data.values()) <= 1, 'zero count')
        verify(
            not ({data[i] for i in side} & {data[i] for i in active - side}), 'crossing'
        )

    return len(pairs), len(tests)


def nine_maps(checker: Checker):
    """Compare each pattern with both orientations of each split."""
    assets = Path(__file__).resolve().parents[1] / 'assets'
    patterns = check_patterns(assets)
    positive, residual = check_splits(assets)
    checker.check('Exactly 253 full two-class certificates', len(positive) == 253)
    checker.check('Three exceptional unordered restrictions', len(residual) == 3)
    checker.check(
        'Both orientations of all full positive splits',
        patterns == {0, 511} | positive | {511 ^ p for p in positive},
    )
    count = 0
    absent = set()
    for selected in range(512):
        seen = {m & selected for m in patterns}
        count += len(seen)
        if len(seen) < 2 ** selected.bit_count():
            absent.update(
                (selected, q)
                for q in range(selected + 1)
                if q & selected == q and q not in seen
            )
    checker.check(
        '19,677 oriented patterns over all sublists, including the empty one',
        count == 3**9 - 6 and absent == residual | {(s, s ^ m) for s, m in residual},
    )
    number = check_exceptions()
    checker.check(
        'Four forced crossings and four exceptional triples', number == (4, 4)
    )
    checker.check(
        'Direct singleton inputs for the first 64 rows',
        all(
            arrives(column(i, Q(-(2 - j % 2), 3 ** (j // 2)))) == (i == j)
            for j in range(64)
            for i in range(64)
        ),
    )
