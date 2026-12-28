"""Exact finite checks of inverse counts and centered products.

Run at the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15480_exact_level_expansions_at_every_root/evidence/main.py
Both modes use rational arithmetic and the repository tools. The full
run takes about a second. These checks do not certify any limiting rate.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import pairwise
from math import comb

from tools import Checker, evidence_parser


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def require(ok, detail):
    if not ok:
        raise ArithmeticError(str(detail))


def layers(root, depth):
    """Count legal paths and form increments from the preceding leaf classes."""
    paths = [(root, 0)]
    rows = []
    increments = {(0, 0): 1}
    for m in range(depth + 1):
        counts = Counter(j for _, j in paths)
        rows.append(counts)
        if m == depth:
            break
        twos = Counter(j for e, j in paths if e % 3 == 2)
        for j in counts:
            increments[m + 1, j + 1] = 3**j * (3 * twos[j] - counts[j])
        paths = [(2 * e, j) for e, j in paths] + [
            ((2 * e - 1) // 3, j + 1) for e, j in paths if e % 3 == 2
        ]
    return rows, increments


def check_rows(root, depth):
    rows, increments = layers(root, depth)
    for h, row in enumerate(rows):
        for j in range(h + 1):
            value = sum(
                choose(h - m, j - i) * change
                for (m, i), change in increments.items()
                if m <= h
            )
            require(value == 3**j * row[j], ('layer', root, h, j))

    for p in (Q(1, 6), Q(1, 4)):
        q = 1 - p
        for a in (0, 1):
            t = 3 * p / q ** (1 + a)
            for k in range(depth + 1):
                direct = q**k * sum(
                    t**j * rows[k - a * j][j] for j in range(k // (1 + a) + 1)
                )
                total = Q(0)
                for (m, i), change in increments.items():
                    s = k - m - a * i
                    if s >= 0:
                        mass = (1 - (-p) ** (s + 1)) / (1 + p) if a else 1
                        total += change * p**i * q ** (m - i) * mass
                require(total == direct, ('clock', root, k, p, a))


def centered_sum(h, j, d, p):
    """Coefficient of z^d in (1+qz)^j (1-pz)^(h-j)."""
    return sum(
        choose(j, i) * choose(h - j, d - i) * (1 - p) ** i * (-p) ** (d - i)
        for i in range(d + 1)
    )


def check_recurrence(depth):
    for h in range(2, depth + 1):
        for j in range(h + 1):
            x = Q(j, h)
            prev, cur = Q(1), Q(0)
            for d in range(1, h):
                nxt = -d * ((1 - 2 * x) * cur + x * (1 - x) * prev) / (h - d)
                require(
                    comb(h, d + 1) * nxt == centered_sum(h, j, d + 1, x),
                    ('centered recurrence', h, j, d + 1),
                )
                prev, cur = cur, nxt


def check_leading(order):
    """Recover the top coefficient at g standard deviations by differences."""
    for den, scale in ((5, 2), (10, 3)):
        p = Q(1, den)
        for g in (-2, 0, 1, 3):
            prev, cur = 1, g
            for d in range(1, order + 1):
                values = []
                for n in range(1, 2 * d + 2):
                    h = (den * n) ** 2
                    j = den * n**2 + scale * n * g
                    values.append(centered_sum(h, j, d, p))
                for _ in range(d):
                    values = [y - x for x, y in pairwise(values)]
                require(
                    values == [scale**d * cur] * (d + 1),
                    ('Hermite coefficient', p, g, d),
                )
                prev, cur = cur, g * cur - d * prev


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    roots, depth, order = (9, 6, 4) if args.quick else (27, 12, 8)
    for y in range(1, roots + 1):
        check_rows(y, depth)
    check.check(
        f'layer convolution and both clock sums through depth {depth}',
        layers(2, 1)[1] == {(0, 0): 1, (1, 1): 2},
    )
    check_recurrence(depth)
    check.check(
        'centered recurrence including both endpoints',
        centered_sum(4, 1, 2, Q(1, 4)) == Q(-3, 8),
    )
    check_leading(order)
    check.check(
        f'Hermite coefficients through order {order}',
        centered_sum(25, 5, 2, Q(1, 5)) == -2,
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
