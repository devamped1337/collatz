"""Check two finite examples of digit and valuation ranks.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15931_ranks_of_digits_and_shifted_floors/evidence/main.py
from the repository root with Python and the shared tools.
The full run takes under a second. Quick mode uses shorter examples.
Integer and rational calculations do not check the asymptotic estimates.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction

from tools import Checker, evidence_parser


def full_rank(rows: list[list[int]]) -> bool:
    """Test for a minor of full column size nonzero modulo 1009."""
    prime = 1009
    for j in range(len(rows[0])):
        pivot = next((i for i in range(j, len(rows)) if rows[i][j] % prime), None)
        if pivot is None:
            return False
        rows[pivot], rows[j] = rows[j], rows[pivot]
        inv = pow(rows[j][j], -1, prime)
        for i in range(j + 1, len(rows)):
            multiple = rows[i][j] * inv % prime
            for k in range(j, len(rows[i])):
                rows[i][k] = (rows[i][k] - multiple * rows[j][k]) % prime
    return True


def digits(checker: Checker, quick: bool) -> None:
    """Recover the input from the last floor and test every remainder."""
    beta = Fraction(3, 2)
    floors = [9850069454682037]
    for _ in range(124 if quick else 136):
        floors.append((3 * floors[-1] + 1) // 2)
    y = floors[-1] / beta ** (len(floors) - 1)
    checker.check(
        f'{len(floors)} floors at base 3/2',
        all(0 <= 2 * (y * beta**j - g) < 1 for j, g in enumerate(floors)),
    )
    word = [2 * b - 3 * a for a, b in zip(floors[:-1], floors[1:], strict=True)]
    h, k, m = 101, 23, 6
    height = 39455
    checker.check(
        'height for the enlarged width',
        height ** (m + 1) <= (k + m) ** (k - 1) < (height + 1) ** (m + 1),
    )
    checker.check(
        'both inequalities at 95 rows and 29 columns',
        2 ** (h - m) > height * y * (beta ** (k + m) - 1) / (beta - 1)
        and y * beta ** (h - m) >= (k + m) * height * 2 ** (k + m - 2),
    )
    rectangle = [word[i : i + k] for i in range(h)]
    checker.check('full rank of the rectangle', full_rank(rectangle))
    if not quick:
        square = [word[i : i + 55] for i in range(55)]
        checker.check('rank 55 on the first 109 digits', full_rank(square))


def factors(n: int) -> Counter[int]:
    """Factor a positive floor after shifting."""
    result: Counter[int] = Counter()
    d = 2
    while d * d <= n:
        while n % d == 0:
            n //= d
            result[d] += 1
        d += 1
    if n > 1:
        result[n] += 1
    return result


def valuations(checker: Checker, width: int) -> None:
    """Check shifted products and exact divisibilities at base 5/2."""
    floors = [1]
    for _ in range(8 + width):
        floors.append((5 * floors[-1] + 1) // 2)
    columns = [factors(g + 1) for g in floors[8:-1]]
    primes = sorted(set().union(*columns) - {2, 5})
    matrix = [[column[r] for column in columns] for r in primes]
    checker.check(f'rank {width} on all shifted floors', full_rank(matrix))
    for shift in (0, 1):
        base = 5**width * (floors[8] + shift)
        offset = 0
        selected = {}
        for t, g in enumerate(floors[8:-1]):
            if base + offset != 5 ** (width - t) * 2**t * (g + shift):
                raise ArithmeticError('incorrect accumulated offset')
            delta = 2 * floors[9 + t] - 5 * g - 3 * shift
            if delta % 2:
                selected[t] = offset
            offset += 5 ** (width - t - 1) * 2**t * delta
        checker.check(
            f'spacing for shift {shift} on {len(selected)} columns',
            len(selected) >= 2
            and all(
                (b - a) % (2 ** (t + 1)) == 2**t
                for t, a in selected.items()
                for s, b in selected.items()
                if s > t
            ),
        )


def main() -> int:
    """Run the two examples."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    digits(checker, args.quick)
    valuations(checker, 8 if args.quick else 14)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
