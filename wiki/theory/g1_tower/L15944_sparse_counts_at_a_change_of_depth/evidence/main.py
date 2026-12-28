"""Check the depth transition and selected counts of L15944.

Run uv run --no-sync python wiki/theory/g1_tower/L15944_sparse_counts_at_a_change_of_depth/evidence/main.py
from the repository root with Python and the shared tools. Allow a few
seconds. Use --quick for fewer depths and shorter tests. Integer and
rational checks test identities, not the asymptotic estimates.
"""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import accumulate, product

from tools import Checker, evidence_parser


def exponent(d: int) -> int:
    """Compute floor(d log_2 3)-2 without logarithms."""
    return (3**d).bit_length() - 3


def heads(d: int, bits: tuple[int, ...]) -> list[int]:
    """Find a positive integer by its residue and read every departure."""
    words = []
    for i, bit in enumerate(bits):
        depth = d - 1 if i < 3 else d
        words.append([1] * depth + [0] * (exponent(depth) + bit - depth))
    n, slope, shift = 0, 1, 0
    for word in words:
        for digit in word:
            if digit:
                slope *= 3
                shift = 3 * shift + 2**n
            n += 1
    x = (-shift * pow(slope, -1, 2**n)) % 2**n
    result = [x]
    for word in words:
        for digit in word:
            if x <= 0 or x % 2 != digit:
                raise ValueError('departure mismatch')
            x = (3 * x + 1) // 2 if digit else x // 2
        result.append(x)
    return result


def extend(d: int, bits: tuple[int, ...]) -> tuple[dict[int, Q], dict[int, Q]]:
    """Return both extended sequences and check the exact third term."""
    path = heads(d, bits)
    a, scale = 2 ** exponent(d), 3**d
    v = a // (2**d)
    u = {i: Q(2**n) for i, n in enumerate(accumulate(bits[3:], initial=0))}
    y = {i: value * path[3 + i] for i, value in u.items()}
    h = [a // 2 ** (exponent(d - 1) + bit) for bit in reversed(bits[:3])]
    lead, constant = Q(1), Q(0)
    for t, ratio in enumerate(h, 1):
        u[-t] = ratio * lead / 2 - v * constant
        lead *= Q(ratio, 3)
        constant = lead - u[-t]
        y[-t] = lead * path[3 - t] + constant
        if any((54 * z).denominator != 1 for z in (lead, constant, u[-t], y[-t])):
            raise ValueError('denominator')
    if 18 * u[-3] != h[0] * (h[1] * h[2] + h[1] * v + 3 * v**2):
        raise ValueError('third term')
    for i in range(-3, len(bits) - 3):
        if a * y[i + 1] != scale * y[i] + (scale - 2**d) * u[i]:
            raise ValueError('affine extension')
    return y, u


def dot(values: dict[int, Q], start: int, coeff: list[Q]) -> Q:
    """Read three neighboring sites in a shifted row."""
    return sum((c * values[start + i] for i, c in enumerate(coeff)), Q())


def carries(d: int, length: int) -> int:
    """Force exact collisions using large coefficients on adjacent indices."""
    a, scale = 2 ** exponent(d), 3**d
    count = 0
    for bits in product(range(2), repeat=length + 3):
        y, u = extend(d, bits)
        for pivot in range(length - 1):
            # Cancel (3) with weights f_i=floor(i/2) at three adjacent indices.
            indices = range(pivot, pivot + 3)
            f = [i // 2 - pivot // 2 for i in indices]
            w = [
                y[pivot + 1] + y[pivot + 2],
                -y[pivot] * 2 ** f[1],
                -y[pivot] * 2 ** f[2],
            ]
            h = max(f[j] - sum(bits[3 : 3 + j]) for j in range(3))
            coeff = [w[j] * Q(2) ** (h - f[j]) for j in range(3)]

            z = [dot(y, pivot - j, coeff) for j in range(pivot + 4)]
            forcing = [dot(u, pivot - j, coeff) for j in range(pivot + 4)]
            if z[0] or any(
                (z[j] / (scale - 2**d)).denominator != 1 for j in range(pivot + 1)
            ):
                raise ValueError('initial equality or divisibility')
            row = sum(
                (Q(a, scale) ** k * forcing[pivot - k] for k in range(pivot)), Q()
            )
            if z[pivot] * scale != -(scale - 2**d) * row:
                raise ValueError('carry')
            if any(z[1:pivot]):
                count += 1
            for j in range(pivot + 1, pivot + 4):
                if any((432 * x).denominator != 1 for x in (z[j], forcing[j])):
                    raise ValueError('scaled denominators')
                if scale * z[j] != a * z[j - 1] - (scale - 2**d) * forcing[j]:
                    raise ValueError('reverse shift')
    return count


def boundaries(d: int) -> bool:
    """Check extreme counts at all selected differences in a balanced piece."""
    for delta in range(-(415 * d // 1000), 415 * d // 1000 + 1):
        j = delta % (2 * d)
        for count in (max(0, j - d), min(j, d)):
            for parity in (0, 1):
                error = count - (j + parity) // 2
                if 400 * abs(error) > 83 * d + 400:
                    return False
    return True


def main() -> int:
    """Use integer comparisons for both strict margins and the coefficient."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    length = 4 if args.quick else 5
    for d in range(9, 11 if args.quick else 12):
        checker.check(
            f'extension and nonzero intermediate carry at {d}', carries(d, length) > 0
        )
    limit = 40 if args.quick else 500
    checker.check(
        f'balanced differences through {limit}',
        all(boundaries(d) for d in range(7, limit + 1)),
    )
    checker.check('binary logarithm bounds', 2**158000 < 3**100000 < 2**158499)
    checker.check('density times digit width', Q(415, 2000) ** 2 == Q(4305625, 10**8))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
