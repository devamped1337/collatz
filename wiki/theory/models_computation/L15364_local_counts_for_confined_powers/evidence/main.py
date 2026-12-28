"""Test the renewal and frequency bounds for L15364.

Run uv run --no-sync python wiki/theory/models_computation/L15364_local_counts_for_confined_powers/evidence/main.py
from the repository root. Both modes take a few seconds or less. They use
tools, integers, and fractions to check the constants, marked renewals to
length 132, and centered blocks for h=2,3 at N=64h. The infinite activity
and counting estimates and transfer to progressions are on paper.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import pairwise

from tools import Checker, evidence_parser


def check_renewals(checker: Checker) -> None:
    """Test cancellation by a recurrence without the stopping argument."""
    r = Fraction(2, 3)
    a = Fraction(3, 10)
    g = 4 * r**3 / 25
    decay = 1 - a * g / 2
    state = Fraction(1)
    returns = []
    for length in range(1, 133):
        digit, state = divmod(state / r, 1)
        if digit:
            returns.append(length)
    checker.check('initial returns', [n for n in returns if n <= 8] == [1, 3])

    # Bound all products using the first eight partial sums and the tail.
    product = Fraction(1)
    for j in range(1, 9):
        product *= sum(r**n for n in returns if n <= j)
    checker.check('renewal probability', product * (1 - r**9 / (1 - r)) > a)

    v = Fraction(11, 16)
    skip = 2 * v**30 * (33 + v / (1 - v)) / (1 - v)
    checker.check('skipped marks', (v / r) ** 32 > 2 and skip < a * g / 4)
    checker.check('unfinished weight', r**32 < decay and decay > Fraction(1, 2))

    # At a mark, remove the loss on 000 and 100 in one operation.
    # In units of r^length the reduction is 4/25 of the suffix count.
    # Evaluate every suffix from scratch by its first complete return.
    for gap in (32, 33):
        for tail in (3, 33):
            marks = {tail + j * gap for j in range(4)}
            mass = [Fraction(1)]
            for n in range(1, 133):
                total = 1 + sum(mass[n - k] for k in returns if k <= n)
                if n in marks:
                    total -= Fraction(4, 25) * mass[n - 3]
                mass.append(total)
            checker.check(
                f'paired majorant at spacing {gap} and final length {tail}',
                all(
                    0 < x * r**n <= 3 * decay ** sum(m <= n for m in marks)
                    for n, x in enumerate(mass)
                ),
            )

    checker.check('strict Fourier loss', a * g / 128 == Fraction(1, 9000))


def check_activity(checker: Checker) -> None:
    """Enclose log margins and check both degree and record budgets."""
    for base, low in ((2, 69314718), (3, 109861228)):
        # Sum 2 atanh((base - 1)/(base + 1)) with a geometric remainder.
        x = Fraction(base - 1, base + 1)
        partial = 2 * sum(x**k / k for k in range(1, 33, 2))
        upper = partial + 2 * x**33 / (33 * (1 - x**2))
        checker.check(
            f'log bounds at {base}',
            low < 10**8 * partial < 10**8 * upper < low + base - 1,
        )

    checker.check('real margin', 325 * 109861228 - 502 * 69314719 > 9 * 10**8)
    checker.check('dyadic margin', 798 * 69314718 - 500 * 109861230 > 3 * 10**8)
    for degree in (1, 2):
        for order in range(degree):
            surplus = 500 * degree - 800 * order
            checker.check(
                f'truncated product at degree {degree}, order {order}',
                surplus >= 200 and 6400 * surplus >= 800 * 1600,
            )

    for q, scale, eta, beta, gamma in (
        (2, 501, Fraction(1, 500), Fraction(1, 10**5), Fraction(1, 9000)),
        (8, 100001, Fraction(1, 10**4), Fraction(2, 10**7), Fraction(1, 100)),
    ):
        log_upper = scale.bit_length() * Fraction(69314719, 10**8)
        checker.check(f'active gaps at q={q}', eta > 30 * log_upper * beta)
        checker.check(f'subset saving at q={q}', gamma * beta * 100000**2 > 6)


def check_blocks(
    checker: Checker, p: int, q: int, h: int, good: int, shifted: int
) -> None:
    """Recover each frequency code directly from the digit phases."""
    n = 64 * h
    b = h + 2
    label = f'p={p} h={h}'
    checker.check(f'{label} segment margin', p**61 > q**64)
    checker.check(f'{label} determinant margin', q**h * (p + q) < p**b)

    # Use the digit phases from the lift congruence with one common
    # denominator. Center ties at -1/2, including frequency zero.
    period = q**n
    phases = [pow(p, -i - 1, period) * q**i % period for i in range(n)]
    for step, offset, expected in ((1, 0, good), (p**n, 1, shifted)):
        rows = []
        for t in range(q**h + 1):
            frequency = offset + step * t
            scaled = [
                (frequency * phase + period // 2) % period - period // 2
                for phase in reversed(phases)
            ]
            carries = []
            for x, y in pairwise(scaled):
                carry, rem = divmod(q * y - p * x, period)
                if rem or abs(carry) > p:
                    raise ValueError((label, frequency, x, y))
                carries.append(carry)
            rows.append(carries)
        if offset == 0:
            checker.check(f'{label} zero code', not any(rows[0]))

        # Every start in [2h,64h-b] is tested, including overlapping blocks.
        sizes = [
            len({tuple(row[u - 1 : u - 1 + b]) for row in rows})
            for u in range(2 * h, n - b + 1)
        ]
        checker.check(
            f'{label} injective blocks at offset {offset}',
            len(sizes) == 61 * h - 1 and sizes.count(q**h + 1) == expected,
        )


def main() -> int:
    """Run all finite checks in both modes."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    check_renewals(checker)
    check_activity(checker)
    check_blocks(checker, 3, 2, 2, 120, 120)
    check_blocks(checker, 3, 2, 3, 177, 182)
    check_blocks(checker, 9, 8, 2, 121, 112)
    check_blocks(checker, 9, 8, 3, 182, 173)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
