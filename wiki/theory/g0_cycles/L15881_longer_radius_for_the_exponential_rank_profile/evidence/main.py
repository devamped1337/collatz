"""Check the exponent inequalities in the proof of L15881.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15881_longer_radius_for_the_exponential_rank_profile/evidence/main.py
The default checks both radii. Use --quick to check the longer full radius.
Python rational arithmetic, under a second. These finite checks do not
establish a derivative estimate, an asymptotic count, or the fourth moment.
"""

from collections import defaultdict
from fractions import Fraction as Q

from tools import Checker, evidence_parser


def vertices(short):
    """Slice the polytope at each limiting ratio of omega to sigma."""
    lower = Q(35, 22) if short else Q(482, 303)
    for k in (Q(0), Q(1, 250)) if short else (Q(0),):
        low = lower / (1 - k / 2)
        high = Q(34, 21) / (1 - 2 * k)
        yield low, Q(0), k * low
        yield high, Q(0), k * high
        yield low, (high - low) * (1 - 2 * k), k * low


def test_vertex(check, s, sigma, rho, omega, margins):
    name = f'{s}, {sigma}, {rho}, {omega}'
    eta, ell, tau = 2 - sigma - rho, 1 - rho, -1 + 2 * rho
    q, n = 2 * s - 3, Q(3, 10)
    r = 2 - s - q
    c = Q(13, 84)
    b = 11 * s - 17
    target = sigma + rho - 2 * omega
    D = sigma + rho + q - 1 - omega
    check.check(
        f'outer shifts at {name}',
        omega < q < n <= -tau / 3
        and 0 < r < eta - omega
        and n < ell - omega
        and r + n <= eta + q
        and ell - omega + tau + q > 0,
    )
    # Recover the real spacing cost, including the two terms with U.
    gap = -tau - q - n
    real = max(
        ell - omega,
        gap,
        ell - omega + tau + 2 * gap - eta,
        -tau - q,
        ell - omega + gap - eta - q,
    )
    check.check(f'outer real count at {name}', real == ell - omega)
    integer = max(
        2 * q,
        q + omega,
        r + 3 * q - eta,
        (r + eta + omega) / 2,
        r + omega,
        r + 3 * omega / 2,
    )
    z = r + q - integer
    volume = ell - omega + tau + r + eta + 2 * q + n
    count = eta - omega + r + q + n
    prefactor = ell - eta - q - r
    sieve = (volume + real + count) / 4 + (prefactor - n + rho) / 2
    main = rho / 2 + max(
        ell - omega - (q + r) / 2, (ell - omega + D - q) / 2, (ell - omega + n) / 2
    )
    point = Q(1, 2) + c * (2 - rho)
    check.check(f'outer square at {name}', 2 * max(sieve, main) <= target)
    margin = 3 * target - (4 * sieve - z + 2 * point)
    check.check(f'outer level at {name}', margin > 0)
    margins['level'].append(margin)
    check.check(
        f'small gaps at {name}',
        max(b, sigma + 2 * b - 2 * ell, 3 * ell - sigma - b) <= ell,
    )

    def derivative(v):
        return sigma - 3 + 3 * rho + v

    def pointwise(v):
        t = derivative(v)
        return max(ell + t / 6, ell / 2 - t / 6)

    start = Q(2, 11)
    for v in (Q(0), start, r):
        t = derivative(v)
        check.check(f'derivative at {name}, {v}', -3 * ell < t < 0)
        if v <= start:
            margin = D - (pointwise(v) + v - r)
            check.check(f'small band at {name}, {v}', margin > 0)
            margins['small band'].append(margin)
        if v < start:
            continue
        a = b - v
        j = 2 - 2 * (s + q - 1) - a
        m = b - j
        label = f'{name}, {v}'
        check.check(
            f'inner lengths at {label}',
            0 < j < v
            and 0 < a <= m <= -t / 3
            and m < ell - omega
            and j + m == v + a
            and ell - omega + t + a > 0,
        )
        check.check(
            f'integer spacing at {label}',
            a <= 2 * v and a <= v + j and v <= j + a / 2,
        )
        # The inner real count uses the unshortened length.
        volume = ell - omega + t + j + v + 2 * a + m
        count = v + j + a + m
        prefactor = ell - omega - v - a - j
        for w in (Q(0), j):
            costs = (
                ell - omega - (a + j) / 2,
                (volume + ell + count) / 4 + (prefactor - m) / 2,
                (ell - omega + pointwise(w) - a) / 2,
                (ell - omega + m) / 2,
            )
            check.check(f'inner comparison at {label}, {w}', max(costs) <= D)
            for i, value in enumerate(costs):
                margins[f'inner {i + 1}'].append(D - value)

        for x in (b, -t - a - m):
            g, u = sigma - 1 + rho + x, x - b
            check.check(
                f'stationary count at {label}, {x}',
                x < ell and sigma - 2 * ell + x > 0 and 3 * ell - sigma - x - b > 0,
            )
            check.check(
                f'Taylor window at {label}, {x}',
                j >= u and 3 * ell - 2 * b - sigma - x <= -u,
            )
            check.check(
                f'direct and dual lengths at {label}, {x}',
                42 * x > 17 * (g + u) and 42 * (g - x) > 17 * g,
            )
            margin = b - (x / 2 + c * (g + u))
            check.check(f'harmonics at {label}, {x}', margin >= 0)
            margins['harmonics'].append(margin)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    for short in (False,) if args.quick else (False, True):
        s = Q(35, 22) if short else Q(482, 303)
        radius = Q(57, 35) if short else Q(785, 482)
        check.check(f'radius for {s}', 1 + 1 / s == radius)
        if short:
            check.check('slope of the shortened radius', 1 / (2 * s) == Q(11, 35))
        margins = defaultdict(list)
        for sigma, rho, omega in vertices(short):
            test_vertex(check, s, sigma, rho, omega, margins)
        print('Minimum slacks at', s)
        for key, values in margins.items():
            print(key, min(values))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
