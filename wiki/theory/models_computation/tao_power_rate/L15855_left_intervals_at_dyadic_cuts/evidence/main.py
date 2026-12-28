"""Compare five left intervals with exact signed rows, including ties.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15855_left_intervals_at_dyadic_cuts/evidence/main.py
Both modes use integer arithmetic and take a few seconds or less.
The finite tests do not determine the onset of either eventual sign.
"""

from collections import Counter

from tools import Checker, evidence_parser


def orbit(x, n, sign):
    """Iterate the positive or reflected shortcut and count odd steps."""
    count = 0
    for _ in range(n):
        if x % 2:
            x = (3 * x + sign) // 2
            count += 1
        else:
            x //= 2
    return x, count


def row(p):
    """Cancel at the final date before moving positive masses."""
    signed = Counter()
    for x in range(1, 2**p + 1):
        signed[orbit(x, p, 1)] += 1 if x % 2 else -1
    return signed


def interval(check, signed, p, h, b):
    """Use jump positions in units of 3^p times the offset delta."""
    n = p - h
    size = 2**h
    grid = 3**p
    ordinary, shifted = Counter(), Counter()
    for (site, j), s in signed.items():
        step = size * 3 ** (p - j)
        key = b * grid - site * step
        # Negative distances are already excluded at delta zero.
        ordinary[max(-1, key)] -= s
        shifted[max(-1, key - step * (s > 0))] -= s
    groups = Counter()
    for z in range(b * 2**n):
        groups[orbit(z, n, -1)] += 1 if z % 2 else -1
    before, separate = Counter(), Counter()
    for (y, k), s in groups.items():
        site, j = orbit(b * 3**k - y, h, 1)
        step = size * 3 ** (p - k - j)
        key = b * grid - site * step
        before[max(-1, key)] -= s
        moved = key - step * (s > 0)
        separate[max(-1, moved)] -= s
        if y >= 2:
            check.check(
                f'deficit {p}, {h}, {b}, {y}, {k}',
                24 * (key - step * (k > 0)) >= y * 3 ** (p - k),
            )
        elif y == 1 and k:
            check.check(
                f'arrival {p}, {h}, {b}, {k}',
                3 ** (p - k) <= 3 * key <= 3 ** (p - k + 1)
                and (s == 1 if k == n else s <= 0),
            )
        elif y == 0:
            check.check(f'root {p}, {h}, {b}', s == -1 and key < 0)
        else:
            check.check(f'zero count {p}, {h}, {b}', s < 0 and 3 * key >= grid)
    keys = ordinary.keys() | shifted.keys() | before.keys() | separate.keys()
    raw = net = early = low = 0
    for key in sorted(keys):
        if 3 * key >= grid:
            break
        raw += ordinary[key]
        net += shifted[key]
        early += before[key]
        low += separate[key]
        check.check(
            f'grouping {p}, {h}, {b}, {key}', raw == early and low <= net <= raw
        )
        if (12 * key) ** 3 < 3 ** (n + 3 * h):
            check.check(f'inner sign {p}, {h}, {b}, {key}', low >= 0)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    check.check('block growth', 437223**36 > 3**418)
    limit = 8 if args.quick else 14
    cases = 0
    for p in range(2, limit + 1):
        signed = row(p)
        for h, b in ((1, 1), (2, 1), (2, 3), (3, 1), (3, 3)):
            if p > h:
                interval(check, signed, p, h, b)
                cases += 1
    print('Last date and intervals', limit, cases)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
