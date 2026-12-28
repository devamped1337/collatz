"""Test the exponents for L15882 by exact rational arithmetic.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15882_short_rank_intervals_from_an_auxiliary_mean/evidence/main.py
The full check includes the switch in the length N. With --quick use
the original vertices only. Both take under a second. These tests do
not establish the mean estimate, the transforms, or the fourth moment.
"""

from fractions import Fraction as Q
from itertools import combinations

from tools import Checker, evidence_parser


def vertices(quick):
    """Use coordinates sigma, rho, omega and cut edges at 2q = (1-2rho)/3."""
    corners = []
    for k in (Q(1, 250), Q(3, 100)):
        low = 1 / (Q(22, 35) - 4 * k / 9)
        high = Q(34, 21) / (1 - 2 * k)
        corners.extend(
            [
                (low, Q(0), k * low),
                (high, Q(0), k * high),
                (low, (high - low) * (1 - 2 * k), k * low),
            ]
        )
    if quick:
        return corners

    def difference(point):
        _, rho, omega = point
        return 2 * (Q(187, 1000) - 11 * omega / 20) - (1 - 2 * rho) / 3

    cuts = []
    for i, j in combinations(range(6), 2):
        if i // 3 != j // 3 and i % 3 != j % 3:
            continue
        left, right = corners[i], corners[j]
        a, b = difference(left), difference(right)
        if a * b < 0:
            cuts.append(
                tuple(
                    (b * x - a * y) / (b - a) for x, y in zip(left, right, strict=True)
                )
            )
    return corners + cuts


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    points = vertices(args.quick)
    check.check('vertex count', len(set(points)) == (6 if args.quick else 10))
    margins = []
    for s, p, w in points:
        label = f'{s}, {p}, {w}'
        h, ell, lam = 2 - s - p, 1 - p, -1 + 2 * p
        q = Q(187, 1000) - 11 * w / 20
        r, n = h - q, min(-lam / 3, 2 * q)
        x, t = ell - w, s - 3 + 3 * p
        check.check(
            f'lengths at {label}',
            0 < w < q <= n <= -lam / 3
            and 0 < r < h - w
            and r + n <= h + q
            and n < x
            and x + lam + q > 0,
        )
        check.check(f'phase at {label}', t + r < 0)
        target = s + p - 2 * w
        for v in (Q(0), r):
            terms = (x + (t + v) / 6 - v / 9, x + (t + v) / 5, 3 * x / 4, -(t + v) / 3)
            check.check(
                f'auxiliary mean at {label}, {v}', x + max(terms) - q + p <= target
            )
        gap = -lam - q - n
        real = max(x, gap, x + lam + 2 * gap - h, -lam - q, x + gap - h - q)
        volume = x + lam + r + h + 2 * q + n
        count = h - w + r + q + n
        prefactor = ell - h - q - r
        sieve = (volume + real + count) / 4 + (prefactor - n + p) / 2
        check.check(
            f'square at {label}',
            max(2 * x - q - r + p, x + n + p, 2 * sieve) <= target,
        )
        integer = max(
            2 * q, q + w, r + 3 * q - h, (r + h + w) / 2, r + w, r + 3 * w / 2
        )
        loss = integer - r - q
        twice_point = 1 + Q(13, 42) * (2 - p)
        margin = 3 * target - (4 * sieve + loss + twice_point)
        check.check(f'level at {label}', margin > 0)
        margins.append(margin)
    print('Vertices', len(points), 'minimum level margin', min(margins))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
