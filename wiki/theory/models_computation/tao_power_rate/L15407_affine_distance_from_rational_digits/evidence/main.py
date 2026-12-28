"""Check signed digit expansions and the endpoint inequalities for interval costs.

Run from the repository root with uv run --no-sync python and this file.
The quick run uses shorter signed ranges. Both modes use exact arithmetic.
"""

from fractions import Fraction
from itertools import pairwise

from tools import Checker, evidence_parser


def centered(q, i):
    modulus = 4**i
    value = 3**i * q.numerator * pow(q.denominator, -1, modulus)
    half = modulus // 2
    return Fraction((value + half) % modulus - half, modulus)


def digits(q):
    # Stop at the first index from which the centered residues are exact.
    i = 0
    scaled = q
    while (3**i) % q.denominator or not -1 <= 2 * scaled < 1:
        scaled *= Fraction(3, 4)
        i += 1
    row = [centered(q, j) for j in range(i + 1)]
    word = [4 * right - 3 * left for left, right in pairwise(row)]
    return row, word


def verify(q):
    row, word = digits(q)
    # Compare the modular construction to direct evaluation of the powers.
    scaled = q
    for i, value in enumerate(row):
        if (
            3**i % q.denominator == 0
            and scaled - (scaled + Fraction(1, 2)) // 1 != value
        ):
            return False
        scaled *= Fraction(3, 4)
    total = sum(digit * Fraction(4, 3) ** i for i, digit in enumerate(word)) / 3
    return (
        total == q
        and all(c.denominator == 1 and abs(c) <= 3 for c in word)
        and word[-1] != 0
        and all(-1 <= 2 * u < 1 for u in row)
    )


def cost_bound(j, total):
    # Squared costs at the two endpoints of the convexity argument.
    k = Fraction(21, 4)
    step = Fraction(17, 4)
    diameter = Fraction(3 * (total - j + 1) ** 2 + 1, 4) + step * (j - 2)
    a = max(1, (4 * diameter / k - 1) / 3)
    if j == 3:
        b = max(1, (total - 2) ** 2 / k)
    else:
        b = max(1, (4 * (diameter - step) / k - 1) / 3)
    remainder = total**2 - 4 * a - b
    return remainder >= 0 and remainder**2 >= 16 * a * b


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    limit, depth = (16, 4) if args.quick else (96, 10)
    tested = 0
    for b in range(depth + 1):
        rows = [
            Fraction(n, 3**b)
            for n in range(-limit, limit + 1)
            if n and (b == 0 or n % 3)
        ]
        check.check(f'signed expansions at denominator {3**b}', all(map(verify, rows)))
        tested += len(rows)
    check.check('all reduced nonzero shifts', tested == (120 if args.quick else 1472))
    check.check(
        'both signs at a half residue',
        centered(2, 1) == centered(-2, 1) == Fraction(-1, 2),
    )
    check.check('terminal negative half', digits(Fraction(-2, 3))[1] == [-2])
    for sign in (-1, 1):
        check.check(
            f'isolated late marks, sign {sign}',
            all(
                digits(Fraction(sign * 4**i, 3 ** (i + 1)))[1] == [0] * i + [sign]
                for i in range(3 * depth + 1)
            ),
        )
    check.check('three marks at unit shift', digits(Fraction(1))[1] == [-1, -1, 3])
    for j in range(3, 8):
        check.check(
            f'both cost endpoints with {j} intervals',
            cost_bound(j, j) and cost_bound(j, 7),
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
