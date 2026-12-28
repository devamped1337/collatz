"""Exact checks of the rotation comparison.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L15820_common_disagreement_sets_for_rotations/evidence/main.py
Requires the shared tools and standard library only. No input files.
Checks seams, common cells, one-odd laps and rational bounds on constants.
Quick mode tests binary words through six letters, full through nine.
These finite checks do not verify the asymptotic arguments.
"""

from fractions import Fraction as F
from itertools import product

from tools import Checker, evidence_parser


def trimming(n, width, marks):
    kept = []
    loss = 0
    for a, b, e in marks:
        if not 0 <= e <= width or not 0 <= a < b <= n:
            return False
        loss += min(b - a, width)
        if b - a > width:
            c = b - width
            if not a <= a + e < c + e <= b:
                return False
            kept.append((a, c, a + e, c + e))
    if loss + sum(b - a for a, b, _, _ in kept) != sum(b - a for a, b, _ in marks):
        return False
    if loss > len(marks) * width:
        return False
    for i, (_, b, _, d) in enumerate(kept):
        a, _, c, _ = kept[(i + 1) % len(kept)]
        wrap = n if i + 1 == len(kept) else 0
        left, right = wrap + a - b, wrap + c - d
        if min(left, right) < 0 or abs(left - right) > width:
            return False
    return True


def seams(n):
    for b in range(1, n):
        for c in range(b, n):
            for d in range(c + 1, n + 1):
                for width in range(1 + min(3, n)):
                    for e, f in product(range(width + 1), repeat=2):
                        if not trimming(n, width, [(0, b, e), (c, d, f)]):
                            return False
    return True


def cells(bits, start):
    n = len(bits)
    width = min(2, n - 1)
    errors = {}
    for e in range(width + 1):
        shift = (start + e) % n
        if shift:
            errors[e] = {i for i in range(n) if bits[i] != bits[(i + shift) % n]}
    # Test two cell sizes, including a possible short last cell.
    for step in (2, 3):
        marks = []
        for a in range(0, n, step):
            b = min(a + step, n)
            for e, sites in errors.items():
                if all(i not in sites for i in range(a, b)):
                    marks.append((a, b, e))
                    break
            else:
                if any(
                    not any(abs(j - i) < step for j in sites)
                    for sites in errors.values()
                    for i in range(a, b)
                ):
                    return False
        if not trimming(n, width, marks):
            return False
        for a, b, e in marks:
            for i in range(a, b - width):
                j = (i + start + e) % n
                if j == i or bits[i] != bits[j]:
                    return False
    return True


def one_odd(n):
    q = 2**n - 3
    sites = [1] + [2**i for i in range(n - 1, 0, -1)]
    if len(set(sites)) != n or not 2 ** (n - 1) <= q < 2**n:
        return False
    for i, x in enumerate(sites):
        y = sites[(i + 1) % n]
        if 2 * y != (3 * x + q if x % 2 else x):
            return False
    changes = [i for i in range(n) if (sites[i] - sites[(i + 1) % n]) % 2]
    return changes == [0, n - 1]


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    lo, hi = F(1054, 665), F(1539, 971)
    checker.check(
        'integer bracket for log base two of three',
        2**1054 < 3**665 and 3**971 < 2**1539,
    )
    checker.check('shortcut constants', 1 / hi**2 > F('0.398') and 1 / hi > F('0.630'))
    checker.check(
        'ordinary constants',
        (1 + (2 - hi) ** 2 / hi) / (1 + hi) > F('0.412')
        and 1 - 2 * (hi - 1) / (lo * (1 + lo)) > F('0.714'),
    )
    checker.check('odd return constant', (2 - hi) / hi > F('0.261'))
    rho = (2 * lo - 3) / (4 - lo)
    checker.check(
        'partial step inequalities',
        0 < rho < 1
        and 1 - (2 * hi - 3) * (1 - rho) / (2 * lo) > F('0.950')
        and 1 - (2 * hi - 3) / (2 * lo) > F('0.946'),
    )
    checker.check(
        'partial step residues',
        [w for w in range(128) if (27 * w + 11) % 128 == 0] == [47] and 47 % 8 != 0,
    )
    checker.check('one odd letter laps', all(one_odd(n) for n in range(3, 129)))
    for n in range(2, 7 if args.quick else 10):
        checker.check(f'two marks and the seam at length {n}', seams(n))
        checker.check(
            f'common cells at length {n}',
            all(
                cells(bits, start)
                for bits in product((0, 1), repeat=n)
                for start in range(n)
            ),
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
