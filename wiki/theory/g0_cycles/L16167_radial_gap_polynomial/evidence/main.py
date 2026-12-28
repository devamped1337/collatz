"""Check the finite polynomial and power estimates of L16167.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L16167_radial_gap_polynomial/evidence/main.py

Allow a few seconds. Use Python integers, fractions, the local gap
arithmetic, and scripts/collatz_controls.py. Check all marked words through
length 12, the seven control groups, edited chains, and the integral mesh.
Use --quick for length 8, shorter links, and a partial mesh and lcm check.
The coefficient norm weakens the radial test. No asymptotics are tested.
"""

from __future__ import annotations

import sys
from fractions import Fraction as F
from math import comb, gcd, lcm, prod
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent.joinpath('util')))
from gap_words import analyze, check, data, marked_words, step


def edge_check(z, gaps, q, errors):
    p = len(gaps)
    check(len(z) == p + 1 and len(errors) == p, 'edge count')
    check(all(x > 0 and x % 2 and gcd(x, q) == 1 for x in z), 'grid')
    A = 0
    total = 0
    for j, (g, e) in enumerate(zip(gaps, errors)):
        check((z[j + 1] << g) - 3 * z[j] - 1 == e, 'primitive error')
        total = 3 * total + ((e + 1) << A)
        A += g
    check((z[-1] << A) - 3**p * z[0] == total, 'affine sum')
    return q == 1 and not any(errors)


def lap(label, z, gaps, q, errors, expected):
    native = edge_check(z + [z[0]], gaps, q, errors)
    check(native == (label == 'native'), 'native label')
    row = analyze(gaps)
    check(row[2] == expected, 'word denominator')
    for i in range(len(gaps)):
        zz = z[i:] + z[:i]
        gg = gaps[i:] + gaps[:i]
        ee = errors[i:] + errors[:i]
        check(native == edge_check(zz + [zz[0]], gg, q, ee), 'rotated edge')
        rr = analyze(gg)
        check(rr[:1] + rr[2:] == row[:1] + row[2:], 'rotation invariants')
        if all(a == q - 1 for a in ee):
            check(rr[1] * q == rr[0] * zz[0], 'rational return')
    if label == '3x-1@17':
        check(row == (-139, 2363, 1, 139, 1, 139, 11), 'negative orientation')
    if label == '3x+5@187':
        check(
            row == (5077565, 189900931, 5, 5077565, 1, 1015513, 46),
            'residual cancellation',
        )
    if label.startswith('445to'):
        check(
            row[4:] == (1, 1, 56 if label == '445to41' else 46), 'edited cancellation'
        )
    return len(gaps)


def controls(o):
    cs = o.L526_CONTROLS
    ds = o.L529_CONTROLS
    seq = cs['3x-1_cycles'] + [cs['3x+5_cycle'], cs['3x+7_cycle_mod6_match']]
    seq += ds['5x+1_cycles_and_escape_candidate']['cycles']
    count = lap('native', [1], [2], 1, [0], 1)
    cases = [(s['a'], s['c'], s['start'], s['expected_gaps']) for s in seq]
    cases += [
        (3, 5, 1, [3]),
        (3, 5, 23, [1, 2, 2]),
        (3, 5, 187, [1] * 5 + [2, 1, 1, 2, 1, 2, 3, 2, 1, 1, 1, 5]),
        (3, 7, 7, [2]),
    ]
    for a, c, start, gaps in cases:
        x = start
        states = []
        for g in gaps:
            states.append(x)
            x, h = o.syracuse_step(x, a, c)
            check(g == h, 'affine gaps')
        check(x == start and len(set(states)) == len(gaps), 'primitive affine')
        exp = (23 if start == 1 else 101) if a == 5 else abs(c) // gcd(start, c)
        count += lap(
            f'{a}x{c:+d}@{start}',
            states,
            gaps,
            1,
            [(a - 3) * x + c - 1 for x in states],
            exp,
        )
    for s in cs['Q_gt_1_cycles']:
        start = x = s['start']
        q = x.denominator
        states = []
        for g in s['expected_gaps']:
            check(x.denominator == q, 'fixed grid')
            states.append(x.numerator)
            x, h = o.rational_syracuse_step(x)
            check(h == g, 'rational gap')
        check(x == start, 'rational return')
        count += lap(
            f'rational@{start}', states, s['expected_gaps'], q, [q - 1] * len(states), q
        )
    rel = ds['445_positive_gap_scc']
    for dest, first, edit in zip(
        rel['relaxed_successors'], [668, 664, 656], [-2, -8, -24]
    ):
        x = rel['anchor']
        z, gg, ee = [], [], []
        for j in range(17):
            z.append(x)
            y = first if j == 0 else 250 if j == 1 and dest == 167 else step(x)
            ee.append(2 * y - 3 * x - 1)
            g = 1
            while y % 2 == 0:
                y //= 2
                g += 1
            gg.append(g)
            x = y
        check(x == 445 and z[1] == dest and sum(gg) == 27, '445 lap')
        check([a for a in ee if a] == [edit], '445 edit')
        count += lap(f'445to{dest}', z, gg, 1, ee, 5077565)
    M = ds['one_point_tampered_T_M']['example_M']
    check(o.tampered_step(M) == M, 'trap')
    count += lap('trap', [M], [1], 1, [-M - 1], 1)
    x = M
    for _ in range(162):
        check(x != 1, 'premature hit')
        x = step(x)
    check(x == 1, 'native M')
    z = [ds['5x+1_cycles_and_escape_candidate']['empirical_escape_start']]
    gg = []
    for _ in range(512):
        y, g = o.syracuse_step(z[-1], 5, 1)
        z.append(y)
        gg.append(g)
    check(
        len(set(z)) == 513 and not edge_check(z, gg, 1, [2 * x for x in z[:-1]]),
        'open five',
    )
    data(gg)
    return count


def ready(o, quick):
    def chain(x, Q, m):
        z = [x]
        errors = []
        for _ in range(64):
            check(x >= 5 and x % 3 and (x + 1) % m == 0, 'ready')
            change = Q * ((x + 1) // m % 2)
            y = o.shortcut_step(x) + change
            check(3 * y >= 4 * x and y % 3 and (y + 1) % m == 0, 'edited growth')
            errors.append(2 * change)
            z.append(y)
            x = y
        check(not edge_check(z, [1] * 64, 1, errors), 'tail edit')

    starts = [5, 7, 11, 13, 17, 23]
    for x in starts:
        chain(x, -1, 2)
    links = 0
    for s in range(4 if quick else 9):
        m = 2 << s
        for q in (3, 9, 15, 75):
            Q = q << s
            for x in starts:
                base = step(x)
                hits = []
                for k in range(m):
                    y = base + k * Q
                    for _ in range(s):
                        y = step(y)
                    if (y + 1) % m == 0:
                        hits.append(y)
                check(len(hits) == 1, 'unique link')
                y = hits[0]
                while y < 5:
                    y += 3 * m
                chain(y, Q, m)
                links += 1
    D, N = data([1] * 64)[6:8]
    check(N == -D, 'all odd')
    return len(starts), links


def power_bound(quick):
    h = 1806
    ds = (2, 3, 7, 43, h)
    check(sum(F(1, d) for d in ds) == 1 and all(h % d == 0 for d in ds), 'partition')
    C = 3 * prod(d ** (h // d) for d in ds)
    check(C * 101**h < 300**h and 10000**4 * 100**10000 < 101**10000, 'induction')
    v = 1
    for i in range(1, 501 if quick else 10001):
        v = lcm(v, i)
        check(v < 3**i, 'lcm')
    roots = [(1, 2, 30), (1, 3, 47), (1, 4, 32), (5, 12, 12), (11, 24, 2)]
    M = 144 * 10**37
    b = 10000
    cells = range(2 * b, 4 * b, 20 if quick else 1)
    for j in cells:
        val = prod(
            max(abs(a * j - c * b), abs(a * j + a - c * b)) ** k for a, c, k in roots
        )
        check(M * val < b**62 * j**61, 'cell')
    B = F(M, 3**62)
    w = F(5, 14) ** 61 * prod(F(14 * a + 5 * c, 5) ** k for a, c, k in roots)
    check(
        B > 1 and (3**62 * w) ** 4 < B**45 and 17**4 * (12 * B**2) ** 45 < 2**3200,
        'integral constants',
    )
    return len(cells)


def sweep(chk, limit):
    count = ceiling = native = 0
    for S, gaps in marked_words(limit):
        D, _, Q, _, _, _, _ = analyze(gaps)
        count += 1
        if S == (3 ** len(gaps)).bit_length():
            ceiling += 1
        if D > 0 and Q == 1:
            native += 1
            check(set(gaps) == {2}, 'small integral words')
    expected = sum(
        comb(S - 1, p - 1)
        for S in range(1, limit + 1)
        for p in range(1, S + 1)
        if (3**p).bit_length() == S
    )
    chk.check(
        f'Marked words through {limit}, including {ceiling} on the ceiling',
        count == (1 << limit) - 1
        and ceiling == expected
        and native == limit // 2
        and (limit != 12 or ceiling == 653),
    )


def main() -> int:
    """Check the labelled paths before analyzing unrestricted words."""
    args = evidence_parser(__doc__ or 'Check radial bounds.').parse_args()
    chk = Checker()
    root = next(
        p
        for p in Path(__file__).resolve().parents
        if p.joinpath('tools', '__init__.py').is_file()
    )
    sys.path.insert(0, str(root.joinpath('scripts')))
    import collatz_controls

    collatz_controls.verify_oracle()
    chk.check(
        'Closed controls at all 103 cuts and the open multiplier-five path',
        controls(collatz_controls) == 103,
    )
    chk.check(
        'Signed and positive edited paths of length 64',
        ready(collatz_controls, args.quick) == (6, 96 if args.quick else 216),
    )
    chk.check(
        'Lower bound on log two',
        2 * sum(F(1, j * 3**j) for j in range(1, 20, 2)) > F(693147, 10**6),
    )
    sweep(chk, 8 if args.quick else 12)
    chk.check(
        'Least common multiples and integral mesh',
        power_bound(args.quick) == (1000 if args.quick else 20000),
    )
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
