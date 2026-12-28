"""Test time differences of an exact forced rotation and telescoping sources.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15898_time_differences_of_binary_loss/evidence/main.py
Add --quick for smaller dates and input ranges. Both modes take a few
seconds or less. The driver uses tools and exact rational arithmetic.
These finite identities do not test summability or the limiting loss.
"""

from fractions import Fraction as Q
from math import comb

from tools import Checker, evidence_parser


def heights(x, depth):
    """Normalized heights from the initial site through the last crossing."""
    power = 1
    yield Q(x)
    for r in range(depth):
        if x % 2:
            power *= 3
            x = 3 * x + 1
        x //= 2
        yield Q(x << (r + 1), power)


def boundary_mass(lo, hi, scale):
    """Sum reciprocal grid boundaries in [lo, hi)."""
    while scale / 2 >= lo:
        scale /= 2
    while scale < lo:
        scale *= 2
    total = Q(0)
    while scale < hi:
        total += 1 / scale
        scale *= 2
    return total


def sources(check, depth, last, scale):
    """Use the same finite set of starts in L_0 and the forcing terms."""
    table = [[Q(0)] * (depth + 1 - r) for r in range(depth + 1)]
    for x in range(1, last + 1):
        z = list(heights(x, depth))
        for j in range(depth + 1):
            b = scale * 3**j
            table[0][j] += boundary_mass(z[0], z[1], b)
            chi = 3 * (x % 3 == 2) - 1
            total = Q(0)
            for r in range(1, depth + 1 - j):
                w = boundary_mass(z[r - 1], z[r], 3 * b)
                table[r][j] += chi * w / 2
                total += w
                check.check(
                    f'consecutive dates at {x}, {r}, {j}, {scale}',
                    total == boundary_mass(z[0], z[r], 3 * b),
                )
    return table


def kernel(i, h, j):
    """Coefficient of the j-th shift at lag i, after h differences."""
    if i < h:
        return sum(
            Q((-1) ** k * comb(h, k) * comb(i - k, j), 1 << (i - k))
            for k in range(i + 1)
        )
    if h == 1:
        return Q((2 * j - i) * comb(i, j), i << i)
    return Q(
        sum(
            (-1) ** (h - k) * comb(h, k) * comb(i - h, j - k)
            for k in range(min(h, j) + 1)
        ),
        1 << i,
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    depth, last = (6, 9) if args.quick else (16, 31)
    for scale in (Q(1), Q(4, 3), Q(7, 4)):
        table = sources(check, depth, last, scale)
        row = table[0]
        values = [row[0]]
        for source in table[1:]:
            row = [w + (row[j] + row[j + 1]) / 2 for j, w in enumerate(source)]
            values.append(row[0])
        for h in (1, 2, 3):
            values = [u - v for u, v in zip(values, [0, *values[:-1]], strict=True)]
            for n, direct in enumerate(values):
                total = sum(
                    kernel(i, h, j) * table[n - i][j]
                    for i in range(n + 1)
                    for j in range(i + 1)
                )
                check.check(f'difference {h} at {n}, {scale}', total == direct)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
