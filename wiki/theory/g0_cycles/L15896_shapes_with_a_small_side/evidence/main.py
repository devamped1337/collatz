"""Test the off-diagonal exponents and the transition between gap scales.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15896_shapes_with_a_small_side/evidence/main.py
Both modes use exact rational arithmetic at the seven polygon vertices.
Full mode also enumerates stationary frequencies through 40, --quick
through 12. Under a second. No asymptotic exponential sum is evaluated.
"""

from fractions import Fraction as Q

from tools import Checker, evidence_parser


def polygons(check):
    """Split by the exponent of H and inspect both sides of the common edge."""
    left, right, slope = Q(8, 5), Q(34, 21), Q(13, 42)
    cut = Q(9, 25)
    mark = (right - slope * (2 - cut)) / (1 - slope)
    shared = [(s, 2 - cut - s) for s in (left, mark)]
    high = [*shared, (left, Q(0)), (right, Q(0))]
    low = [*shared, (left, (right - left) / slope)]
    check.check('top and intersection', low[-1][1] == Q(4, 65) and left < mark < right)
    r, n = Q(11, 50), Q(7, 25)
    for q, points in ((Q(9, 50), high), (Q(21, 125), low)):
        squares, levels = [], []
        for sigma, rho in points:
            label = f'{q}, {sigma}, {rho}'
            eta, ell, tau = 2 - sigma - rho, 1 - rho, -1 + 2 * rho
            check.check(
                f'outer lengths at {label}',
                0 < r < eta and 0 < q < n < -tau / 3 and n < ell and r + n < eta + q,
            )
            check.check(
                f'mean losses at {label}',
                ell + tau >= 0
                and tau + eta + 2 * q + n > 0
                and max(q - r, 2 * q - eta, (eta - r) / 2 - q, -q) <= 0,
            )
            # Include the second transform cost before looking at the level.
            sieve = ell + (tau + q) / 4 + rho / 2
            point = Q(1, 2) + Q(13, 84) * (2 - rho)
            for v in (Q(0), r):
                u = sigma - 3 + 3 * rho + v
                check.check(f'third derivative at {label}, {v}', u < 0)
                mean = max(ell + u / 6 - v / 9, ell + u / 5, 3 * ell / 4, -u / 3)
                square = max(2 * ell - q - r, ell + mean - q, ell + n) + rho
                check.check(f'square at {label}, {v}', square <= sigma)
                squares.append(sigma - square)
            slack = 3 * sigma - 4 * sieve - 2 * point
            check.check(f'level at {label}', slack > 0)
            levels.append(slack)
        print(
            'q, vertices, square and level margins',
            q,
            len(points),
            min(squares),
            min(levels),
        )
    for rho in (Q(3, 10), Q(2, 5)):
        power = max(1 - (1 + rho) / 6, Q(1, 2) + (1 + rho) / 6)
        check.check(f'pointwise derivative at {rho}', 2 * power <= left)


def fine(check):
    """Check the pointwise exponents at the limiting shell sizes."""
    cut, start = Q(56, 125), Q(47, 100)
    for a in (Q(1, 3), Q(1, 2)):
        b = 1 - (1 + a) / 4
        check.check(f'third derivative at {a}', max(4 * b + a, 5 * b - a) <= 3)
    for a in (cut, Q(29, 50)):
        b = 1 - 13 * (1 + a) / 55
        check.check(f'normalized scale at {a}', 42 * a > 17 * (a + b))
        check.check(f'fine exponent at {a}', b + Q(13, 42) * (a + b) == 1)
    check.check(
        'overlap of consecutive scales',
        cut < start and cut + (1 + cut) / 4 < start + 13 * (1 + start) / 55,
    )


def stationary(check, maximum):
    """Check the derivative, curvature and exponentiated stationary value."""
    for m in range(2, maximum + 1):
        for h in range(1, m):
            y = Q(m, m - h)
            label = f'{h}, {m}'
            check.check(f'frequency at {label}', h * y / (y - 1) == m)
            check.check(
                f'curvature at {label}', h * y / (y - 1) ** 2 == Q(m * (m - h), h)
            )
            check.check(
                f'stationary value at {label}',
                (y - 1) ** h / y**m == Q(h**h * (m - h) ** (m - h), m**m),
            )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    polygons(check)
    fine(check)
    stationary(check, 12 if args.quick else 40)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
