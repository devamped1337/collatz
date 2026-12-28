"""Check the bias change and the square differences on finite trit rows.

Run from the repository root with uv run --no-sync python and this file.
Both modes use integers and fractions and take seconds or less. Add --quick
to stop at three trits. No infinite-height or escape test is made.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser


def forward(previous: list[Fraction]) -> list[Fraction]:
    """Transport trit densities by one biased gap divided by its slope."""
    modulus = 3 * len(previous)
    period = 2 * len(previous)
    result = [Fraction(0)] * modulus
    for g in range(1, period + 1):
        inverse = pow(2, -g, modulus)
        biased = Fraction(3, 4**g)
        slope = Fraction(3, 2**g)
        total = biased / slope / (1 - Fraction(1, 2**period))
        for z, value in enumerate(previous):
            target = (3 * z + 1) * inverse % modulus
            result[target] += 3 * total * value
    return result


def inverse(
    target: int, previous: list[Fraction]
) -> tuple[Fraction, Fraction, Fraction]:
    """Accumulate the diagonal and ordered distinct-gap terms by periods."""
    period = 2 * len(previous)
    decay = Fraction(1, 2**period)
    mass = diagonal = pairs = Fraction(0)
    for g in range(1, period + 1):
        numerator = (target << g) - 1
        if numerator % 3:
            continue
        child = numerator // 3 % len(previous)
        weight = Fraction(3, 1 << g) * previous[child]
        pairs += 2 * mass * weight
        mass += weight
        diagonal += weight**2

    # Pairs from distinct copies of a period always have different gaps.
    pairs += 2 * mass**2 * decay / (1 - decay)
    return mass / (1 - decay), diagonal / (1 - decay**2), pairs / (1 - decay**2)


def main() -> int:
    """Compare every forward and inverse row and integrate the split."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    depth = 3 if args.quick else 4
    previous = [Fraction(1)]
    second = Fraction(1)
    for n in range(1, depth + 1):
        modulus = 3**n
        row = forward(previous)
        parts = [inverse(target, previous) for target in range(modulus)]
        check.check(f'row {n} mean', sum(row) == modulus)
        check.check(
            f'row {n} condition on the lower trits',
            all(
                sum(row[z :: len(previous)]) == 3 * value
                for z, value in enumerate(previous)
            ),
        )
        check.check(
            f'row {n} change of bias',
            row == [mass for mass, _, _ in parts],
        )
        check.check(
            f'row {n} split at every target',
            all(
                row[z] ** 2 == diagonal + pairs
                for z, (_, diagonal, pairs) in enumerate(parts)
            ),
        )
        next_second = sum(value**2 for value in row) / modulus
        mixed = sum(pairs for _, _, pairs in parts) / modulus
        check.check(f'row {n} collision increment', next_second - second == mixed > 0)
        previous, second = row, next_second
        print(f'{modulus} targets, second moment {second}')

    units = [z for z in range(9) if z % 3]
    check.check(
        'two admitted gaps leaving units among the first six',
        all(sum((z << g) % 9 in (4, 7) for g in range(1, 7)) == 2 for z in units),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
