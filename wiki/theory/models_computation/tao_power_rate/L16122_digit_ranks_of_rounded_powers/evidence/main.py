"""Check digit ranks, recurrence orders, and sharp denominator examples.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16122_digit_ranks_of_rounded_powers/evidence/main.py
Test all binary and ternary strings through lengths 9 and 5 (5 and 3
with --quick), then exact powers with at most 14 significant digits
(6 with --quick). Both modes take seconds or less using the standard
library, integer row operations, and the repository evidence helpers.
These algebraic tests give no threshold for the asymptotic estimate.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def rank(rows: list[tuple[int, ...]]) -> int:
    """Compute rational rank by clearing the first nonzero pivot repeatedly."""
    work = rows.copy()
    pivots = 0
    while work:
        pivot = work.pop()
        column = next((i for i, x in enumerate(pivot) if x), None)
        if column is None:
            continue
        pivots += 1
        for j, row in enumerate(work):
            if row[column]:
                work[j] = tuple(
                    pivot[column] * x - row[column] * y
                    for x, y in zip(row, pivot, strict=True)
                )
    return pivots


def order(word: tuple[int, ...], *, affine: bool) -> int:
    """Solve every prediction system in increasing order."""
    for h in range(len(word)):
        inputs = [
            word[i : i + h] + ((1,) if affine else ()) for i in range(len(word) - h)
        ]
        augmented = [(*row, word[i + h]) for i, row in enumerate(inputs)]
        if rank(inputs) == rank(augmented):
            return h
    return len(word)


def check_word(word: tuple[int, ...]) -> bool:
    """Compare all matrix shapes with the two minimum orders."""
    n = len(word)
    ranks = [rank([word[i : i + t] for i in range(n + 1 - t)]) for t in range(1, n + 1)]
    middle = ranks[(n - 1) // 2]
    if ranks != [min(t, n + 1 - t, middle) for t in range(1, n + 1)]:
        return False
    homogeneous = order(word, affine=False)
    affine = order(word, affine=True)
    return (
        middle <= homogeneous <= n + 1 - middle and affine <= homogeneous <= affine + 1
    )


def sharp(base: int, multiplier: int, limit: int) -> bool:
    """Build padded powers and compare the actual denominator to each rank."""
    power = multiplier
    while power < base**limit:
        k = 1
        while base**k <= power:
            k += 1
        for pad in (k, k + 3):
            w = base**pad * power
            m = pad + k
            if Fraction(w, base**m).denominator != base**k:
                return False
            word = tuple(w // base**i % base for i in range(m))
            for r in range(k, m + 2 - k):
                t = m + 1 - r
                if rank([word[i : i + t] for i in range(r)]) != k:
                    return False
        power *= multiplier
    return True


def main() -> int:
    """Exercise the shape and order lemmas and the sharp examples."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    for b, end in ((2, 5 if args.quick else 9), (3, 3 if args.quick else 5)):
        for n in range(1, end + 1):
            check.check(
                f'all {b**n} words of length {n} in base {b}',
                all(check_word(word) for word in product(range(b), repeat=n)),
            )
    for b, a in ((2, 3), (3, 2), (10, 3)):
        check.check(
            f'padded powers of {a} in base {b}',
            sharp(b, a, 6 if args.quick else 14),
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
