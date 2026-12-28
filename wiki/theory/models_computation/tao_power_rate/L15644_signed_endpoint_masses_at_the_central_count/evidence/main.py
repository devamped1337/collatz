"""Check signed endpoint kernels with and without a first-visit condition.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15644_signed_endpoint_masses_at_the_central_count/evidence/main.py
Both modes use exact integer and rational arithmetic and take a few seconds
or less. The computation checks finite differences, not the limits.
"""

from collections import Counter
from fractions import Fraction as Q
from math import comb

from tools import Checker, evidence_parser


def kernel(n, j):
    if not 0 <= j <= n:
        return 0
    if not n:
        return -1
    return Q((n - 2 * j) * comb(n, j), n << n)


def check_rows(targets, depth, check):
    """Correct a first visit when doubling introduces a hit at zero."""
    full = Counter()
    signed = Counter()
    first = Counter()
    first_signed = Counter()
    blocked = Counter()
    for x in range(1, (max(targets) << depth) + 1):
        y, j, hit = x, 0, False
        for h in range(depth + 1):
            if y in targets:
                key = y, h, j
                full[key] += Q(1, x)
                signed[key] += Q((-1) ** x, x)
                if not hit:
                    first[key] += Q(1, x)
                    first_signed[key] += Q((-1) ** x, x)
                    if 2 * x in targets:
                        blocked[y, h + 1, j] += Q(1, x)
                    hit = True
            j += y % 2
            y = (3 * y + 1 if y % 2 else y) // 2
    rows = corrections = positive = negative = 0
    for y in sorted(targets):
        source = {}
        for h in range(depth + 1):
            for j in range(h + 1):
                key = y, h, j
                source[h, j] = first[key] - Q(
                    first[y, h - 1, j] + first[y, h - 1, j - 1], 2
                )
                if not h:
                    continue
                predicted = sum(
                    weight * kernel(h - s, j - i) for (s, i), weight in source.items()
                )
                check.check(
                    f'first signed row {targets}, {key}',
                    predicted - blocked[key] == first_signed[key],
                )
                check.check(
                    f'all signed visits {targets}, {key}',
                    full[y, h - 1, j] - full[key] == signed[key],
                )
                rows += 1
                corrections += blocked[key] != 0
                if h == 2 * j:
                    positive += signed[key] > 0
                    negative += signed[key] < 0
    return rows, corrections, positive, negative


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    depth, nmax = (6, 16) if args.quick else (10, 64)
    kernels = 0
    for n in range(1, nmax + 1):
        for j in range(n + 1):
            expected = Q(2 * comb(n - 1, j) - comb(n, j), 1 << n)
            check.check(f'difference {n}, {j}', kernel(n, j) == expected)
            kernels += 1
    grids = ({1}, {7}, {1, 2}, {3, 5, 7}, {4, 8, 9, 11}, {7, 13, 20, 26})
    totals = [check_rows(targets, depth, check) for targets in grids]
    actual = (kernels,) + tuple(sum(column) for column in zip(*totals, strict=True))
    print('Kernels, cells, corrections, positive and negative central cells', actual)
    expected = (152, 405, 3, 17, 14) if args.quick else (2144, 975, 3, 29, 22)
    check.check('complete grid and controls', actual == expected)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
