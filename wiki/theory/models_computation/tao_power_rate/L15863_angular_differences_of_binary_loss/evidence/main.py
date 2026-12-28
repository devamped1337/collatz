"""Check adjacent binomial differences and angular differences of strict rows.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15863_angular_differences_of_binary_loss/evidence/main.py
Add --quick for smaller ranges. Both modes take about a second or less.
Use tools and exact integer and rational arithmetic. The finite tests reach
the regrouping and endpoint conventions, not escape or convergence.
"""

from collections import Counter
from fractions import Fraction as Q
from math import comb

from tools import Checker, evidence_parser


def crossing(x, n, scale):
    """Compute the first grid boundary at or above the normalized height."""
    power = 1
    for _ in range(n):
        if x % 2:
            x = 3 * x + 1
            power *= 3
        x //= 2
    lo = Q(x << n, power)
    hi = lo + Q(1 << n, 3 * power) * (x % 2)
    while scale < lo:
        scale *= 2
    while scale / 2 >= lo:
        scale /= 2
    return 1 / scale if scale < hi else 0


def rows(z, depth):
    """Enforce the strict tilted inequalities at every earlier site."""
    row = [(z, 0)]
    for h in range(depth + 1):
        yield h, row
        level = z**128 << (h + 1)
        parents = []
        for y, j in row:
            if (2 * y) ** 128 > level:
                parents.append((2 * y, j))
            if y % 3 == 2:
                parent = (2 * y - 1) // 3
                if parent**128 > level:
                    parents.append((parent, j + 1))
        row = parents


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    last, depth, peak = (7, 4, 7) if args.quick else (13, 8, 23)
    for t in range(peak + 1):
        for j in range(t + 2):
            delta = (comb(t, j - 1) if j else 0) - comb(t, j)
            check.check(
                f'binomial difference at {t}, {j}',
                (t + 1) * delta == (2 * j - t - 1) * comb(t + 1, j),
            )

    starts = 0
    for z in range(1, last + 1, 2):
        for h, row in rows(z, depth):
            starts += len(row)
            counts = Counter(j for _, j in row)
            weights = Counter({j: Q(3**j * m, 1 << h) for j, m in counts.items()})
            if (z, h) == (5, 3):
                check.check('two branches into five', sorted(row) == [(13, 1), (40, 0)])
            for age in (0, 1, 4):
                for scale in (Q(1), Q(4, 3), Q(9, 8), Q(3, 2), Q(z), z + Q(1, 3)):
                    direct = sum(
                        crossing(x, h + age, 3 * scale) - crossing(x, h + age, scale)
                        for x, _ in row
                    )
                    grouped = sum(
                        (weights[j - 1] - weights[j]) * crossing(z, age, scale * 3**j)
                        for j in range(h + 2)
                    )
                    check.check(f'row {z}, {h}, {age}, {scale}', grouped == direct)
    check.check('strict arrivals', starts == (27 if args.quick else 183))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
