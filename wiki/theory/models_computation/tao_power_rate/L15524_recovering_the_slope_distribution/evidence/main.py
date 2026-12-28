"""Recover grouped signed weights from balanced grids in formal coefficients.

From the repository root run uv run --no-sync python and this file.
The two runs take a few seconds or less, through dates seven and four.
They check exact inversion, not the Gaussian approximation or weak limits.
"""

from math import comb

from tools import Checker, evidence_parser


def count(x, t):
    result = 0
    for _ in range(t):
        if x % 2:
            result += 1
            x = (3 * x + 1) // 2
        else:
            x //= 2
    return result


def observation(n, size):
    """Coefficients of 2^i B b_i D in the basis of 2B values and ln 3."""
    row = [0] * (2 * size + 1)
    for x in range(1 << n):
        if count(x, n) == n // 2:
            row[x % (2 * size)] += 1
            row[2 * (x % size)] -= 1
            row[-1] -= 1
    return row


def expected(j, size):
    """Compute B lambda v_d by reading the odd inverse of each residue."""
    table = {d: [0] * (2 * size + 1) for d in range((j + 1) % 2, j + 2, 2)}
    for u in range(1, 2 * size, 2):
        r = (3 * u + 1) // 2 % size
        d = abs(2 * count(r, j) - j + 1)
        table[d][u] += 1
        table[d][2 * r] -= 1
        table[d][-1] -= 2
    return table


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    end = 4 if args.quick else 7
    for j in range(1, end + 1):
        size = 1 << j
        recovered = {}
        for i in range((j + 1) % 2, j + 2, 2):
            n = i + j + 1
            row = observation(n, size)
            check.check(
                f'date {j} depth {i} complete sample', -row[-1] == comb(n, n // 2)
            )
            for d, values in recovered.items():
                weight = comb(i, (i - d) // 2)
                row = [x - weight * y for x, y in zip(row, values, strict=True)]
            recovered[i] = row
        check.check(f'date {j} all recovered masses', recovered == expected(j, size))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
