"""Test the exponent ranges and the two determinant counts in L15668.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15668_fourth_moment_for_the_exponential_rank_profile/evidence/main.py
Both modes use only integers and rational numbers and take a few seconds or less.
Both test the vertices for (19)-(24). For (4)-(8) take H=2 through 10, or
through 6 with --quick, R=floor(H/2), Q=2H. This tests finite deductions,
not the exponential sums, the asymptotic counts, or the fourth moment.
"""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd

from tools import Checker, evidence_parser


def primary(check):
    """Allow all branches of the real and integer spacing costs."""
    low, high = Q('1.602'), Q(5, 3)
    q, r, n = Q('.179'), Q('.219'), Q('.290')
    check.check('radius from the dual length', 1 + 1 / low == Q(1301, 801))
    vertices = [(low, Q(0)), (high, Q(0)), (low, (high - low) * 3 / 4)]
    slacks = []
    for s, p in vertices:
        h = 2 - s - p
        ell, lam = 1 - p, -1 + 2 * p
        check.check(f'primary shifts at {s}, {p}', 0 < r < h and r + n < h + q)
        check.check(
            f'primary derivatives at {s}, {p}',
            0 < q < n < Q(-lam, 3) and n < ell and ell + lam >= 0,
        )
        point = max(1 - (1 + p) / 6, Q(1, 2) + (1 + p) / 6)
        check.check(f'pointwise choice at {s}, {p}', point == Q(5, 6) - Q(p, 6))
        gap = -lam - q - n
        real = max(
            ell,
            gap,
            ell + lam + 2 * gap - h,
            -lam - q,
            ell + gap - h - q,
        )
        # The four off-diagonal costs of (5) before division by RQ.
        integer = max(2 * q, r + 3 * q - h, (r + h) / 2, r)
        z = r + q - integer
        check.check(f'losses at {s}, {p}', z == Q('1.642') - s - p)
        target = s + p + q - 1
        main = max(ell - (q + r) / 2, (ell + target - q) / 2, (ell + n) / 2)
        # Recompute the exponent of the sieve term from (12)-(14).
        volume = ell + lam + r + h + 2 * q + n
        prefactor = ell - h - q - r
        sieve = (volume + real + h + r + q + n) / 4 + (prefactor - n) / 2
        square = 2 * max(main, sieve) + p
        level = 4 * sieve + 2 * p - z + 2 * point
        check.check(f'square at {s}, {p}', square <= s + p)
        slacks.append(3 * (s + p) - level)
    check.check('smallest primary level margin', min(slacks) == Q(1, 3000))


def auxiliary(check):
    """Use exact endpoints for the third derivative test and the second mean."""
    low = Q('1.602')
    q, r, start = Q('.179'), Q('.219'), Q('.195')
    high_s, high_p = Q('1.635'), Q('.017')
    for s, p in product((low, high_s), (Q(0), high_p)):
        ell = 1 - p
        target = s + p + q - 1
        for v in (Q(0), start, r):
            lam = s - 3 + 3 * p + v
            point = max(ell + lam / 6, ell / 2 - lam / 6)
            if v <= start:
                check.check(f'small band at {s}, {p}, {v}', point + v - r <= target)
            if s == high_s or p == high_p:
                check.check(f'outer face at {s}, {p}, {v}', point <= target)
        for v in (start, r):
            lam = s - 3 + 3 * p + v
            a, b, c = Q('.520') - v, Q('.137'), Q('.360')
            label = f'{s}, {p}, {v}'
            check.check(
                f'auxiliary shifts at {label}',
                0 < b < v and 0 < a < c < -lam / 3 and b + c < v + a,
            )
            check.check(
                f'real spacing at {label}',
                c < ell and ell + lam + a > 0 and lam + v + 2 * a + c > 0,
            )
            check.check(
                f'integer spacing at {label}',
                a < 2 * v and a < v + b and v < b + a / 2,
            )
            for w in (Q(0), b):
                inner = s - 3 + 3 * p + w
                point = max(ell + inner / 6, ell / 2 - inner / 6)
                check.check(f'inner pointwise at {label}, {w}', point <= Q('.796'))
                mean = max(
                    ell - (a + b) / 2,
                    ell + (a + lam) / 4,
                    (ell + point - a) / 2,
                    (ell + c) / 2,
                )
                check.check(f'auxiliary mean at {label}, {w}', mean <= target)


def third(h, r, q, n):
    return h * q * q + 2 * h * q * n - r * n * n


def directions(H, check):
    """Start with matching second coordinates, then test both slope counts."""
    R, bound = H // 2, 2 * H
    first = defaultdict(set)
    second = defaultdict(dict)
    kept = exceptional = det1 = det2 = 0
    for h, hp in product(range(H + 1, 2 * H + 1), repeat=2):
        for q, qp in product(range(1, bound + 1), repeat=2):
            if q.bit_length() != qp.bit_length():
                continue
            for r in range(-R, R + 1):
                if r == 0 or (h * q - hp * qp) % r:
                    continue
                d = (h * q - hp * qp) // r
                n, np = 1 + max(d, 0), 1 + max(-d, 0)
                delta = third(h, r, q, n) - third(hp, r, qp, np)
                if abs(delta) > H * bound:
                    continue
                kept += 1
                label = f'{h}, {hp}, {q}, {qp}, {r}'
                check.check(
                    f'third difference at {label}',
                    delta == h * q * (q - qp + 2 * d) + r * d * (qp - d)
                    and delta == h * q**2 - hp * qp**2 + d * (h * q + hp * qp)
                    and delta == third(h, r, -q, np) - third(hp, r, -qp, n),
                )
                check.check(
                    f'quadratic identity at {label}',
                    r * delta == h * (h + r) * q**2 - hp * (hp + r) * qp**2,
                )
                y, g = gcd(h, hp, r), gcd(q, qp)
                x, xp, s = h // y, hp // y, r // y
                u, v = q // g, qp // g
                ratio = Q(d, g)
                j, t = ratio.numerator, ratio.denominator
                check.check(
                    f'primitive divisibility at {label}',
                    s % t == g % t == 0 and t * (x * u - xp * v) == s * j,
                )
                first[x, xp, s, t].add((u, v))
                k, b = t * (u - v) + 2 * j, s // t
                if not k:
                    exceptional += 1
                    check.check(
                        f'zero coefficient at {label}',
                        4 * delta == r * (qp**2 - q**2),
                    )
                    continue
                check.check(
                    f'linear identity at {label}',
                    t * delta == y * g**2 * (x * u * k + b * j * (t * v - j)),
                )
                group = second[u, v, t, k, s > 0]
                triple = group.setdefault(Q(x, b), (x, xp, s))
                check.check(f'primitive recovery at {label}', triple == (x, xp, s))
    for (_, _, s, t), pairs in first.items():
        for (u, v), (up, vp) in combinations(sorted(pairs), 2):
            det = u * vp - up * v
            modulus = abs(s) // t
            check.check(
                f'first determinant at {H}, {det1}', det != 0 and det % modulus == 0
            )
            det1 += 1
    for (_, v, t, _, _), triples in second.items():
        for (x, _, s), (xp, _, sp) in combinations(triples.values(), 2):
            det = x * (sp // t) - xp * (s // t)
            check.check(f'second determinant at {H}, {det2}', det != 0 and det % v == 0)
            det2 += 1
    return kept, exceptional, det1, det2


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    primary(check)
    auxiliary(check)
    maximum = 6 if args.quick else 10
    counts = [directions(h, check) for h in range(2, maximum + 1)]
    actual = tuple(map(sum, zip(*counts, strict=True)))
    print('Tuples, zero coefficients, first and second determinant tests', actual)
    expected = (1330, 850, 168, 738) if args.quick else (10378, 6228, 1735, 13076)
    check.check('complete small grid and both determinant cases', actual == expected)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
