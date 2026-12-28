"""Check norm separation and trace approximation at two quartic Salem bases.

Run from the repository root with uv run --no-sync python and this file.
Use integer arithmetic, the standard library and tools. Both runs take a
few seconds or less. Quick mode reduces the coefficient box and exponent
range. Neither run tests an asymptotic lattice count or a Fourier exponent.
"""

from itertools import permutations, product
from math import prod

from tools import Checker, evidence_parser


def multiply(word, a, b):
    """Multiply by beta with u = beta + 1/beta satisfying u^2 = a u + b."""
    w, x, y, z = word
    return -z, w + a * z, x + (b - 2) * z, y + a * z


def matrix_invariants(word, a, b):
    columns = [word]
    for _ in range(3):
        columns.append(multiply(columns[-1], a, b))
    trace = sum(columns[i][i] for i in range(4))
    norm = 0
    for perm in permutations(range(4)):
        inversions = sum(x > y for i, x in enumerate(perm) for y in perm[i + 1 :])
        norm += (-1) ** inversions * prod(columns[i][perm[i]] for i in range(4))
    return norm, trace


def traces(a, b, limit):
    """Represent beta^j + beta^(-j) by its two coefficients in 1,u."""
    values = [(2, 0), (0, 1)]
    for _ in range(2, limit + 1):
        x, y = values[-1]
        r, s = values[-2]
        values.append((b * y - r, x + a * y - s))
    return values


def small(x, y, a, b, scale):
    """Test scale times x + y u at the smaller root against one."""
    # Compare scale * (2 x + a y) - 2 with scale * y sqrt(a^2 + 4 b).
    left = scale * (2 * x + a * y) - 2
    square = (scale * y) ** 2 * (a * a + 4 * b)
    if y >= 0:
        return left <= 0 or left * left <= square
    return left < 0 and left * left >= square


def sample(a, b, size, limit):
    values = traces(a, b, limit + 3)
    total, close = 0, 0
    for word in product(range(-size, size + 1), repeat=4):
        if not any(word):
            continue
        total += 1
        # Form z(beta) z(1/beta) as a linear expression in u.
        x, y = sum(c * c for c in word), 0
        for i, c in enumerate(word):
            for j in range(i):
                r, s = values[i - j]
                x += c * word[j] * r
                y += c * word[j] * s
        norm, _ = matrix_invariants(word, a, b)
        if norm == 0 or norm != x * x + a * x * y - b * y * y:
            return False

        # The complex pair has modulus at most 1/4.
        if not small(x, y, a, b, 16):
            continue
        close += 1
        shifted = word
        for k in range(limit + 1):
            r = sum(c * values[k + j][0] for j, c in enumerate(word))
            s = sum(c * values[k + j][1] for j, c in enumerate(word))
            current, trace = matrix_invariants(shifted, a, b)
            if current != norm or trace != 2 * r + a * s:
                return False
            # The smaller-root trace is the error from the two real coordinates.
            if not small(r * r + b * s * s, 2 * r * s + a * s * s, a, b, 4):
                return False
            shifted = multiply(shifted, a, b)
    print(
        f'{total} nonzero words, {close} small complex pairs, powers 0 through {limit}'
    )
    expected = 2 if size == 3 and a == 1 else 10
    return total == (2 * size + 1) ** 4 - 1 and close == expected


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    size, limit = (3, 8) if args.quick else (4, 32)
    for a, b in [(1, 3), (2, 1)]:
        check.check(f'u^2 = {a}u + {b}', sample(a, b, size, limit))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
