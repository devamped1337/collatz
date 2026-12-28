"""Test the lag averages on finite phase models and the adjacent sign rule.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16124_adjacent_signs_and_lag_spectrum/evidence/main.py
Allow a few seconds. Python integers and fractions, shared evidence tools.
Quick mode reduces the lag range and the number of neighboring starts.
The models do not check any limit, descent input, or exceptional orbit.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import pairwise

from tools import Checker, evidence_parser


def check_phases(
    check: Checker, period: int, width: int, weights: tuple[int, ...], lags: int
) -> None:
    """Compare direct covariance and overlap calculations on a finite circle."""
    word = (1, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0)
    length = len(word)
    total = sum(weights)
    den = length * total
    marks = (0, period // 20, 13 * period // 100)
    free = tuple(zip(marks, weights[2:], strict=True))
    c = Fraction(width, period)
    p = Fraction(weights[1], total)
    e = Fraction(sum(weights[2:]), total)
    mean = p * Fraction(sum(word), length)
    loss = mean**2 + 2 * e * c * mean
    spread = Fraction(
        sum(a * b * abs(u - v) for u, a in free for v, b in free),
        period * total**2,
    )

    def overlap(t: int) -> int:
        return max(0, width - min(t % period, -t % period))

    def bit(t: int) -> int:
        return int(t % period < width)

    values = []
    for h in range(lags):
        shift = -h * width
        pairs = sum(x * word[(i + h) % length] for i, x in enumerate(word))
        # Weight each of the cyclic phases separately, with one common angle.
        mixed = 0
        for t in range(period):
            left = right = sum(word) * weights[1]
            both = pairs * weights[1]
            for u, a in free:
                x, y = bit(t + u), bit(t + u + shift)
                left += length * a * x
                right += length * a * y
                both += length * a * x * y
            mixed += both * den - left * right
        actual = Fraction(mixed, den**2 * period)
        cross = sum(a * b * overlap(shift + u - v) for u, a in free for v, b in free)
        predicted = (
            p * Fraction(pairs, length)
            - loss
            + e * Fraction(overlap(shift), period)
            - Fraction(cross, period * total**2)
        )
        check.check(f'lag {h} at {c}, {weights}', actual == predicted)
        values.append(actual)
    a, b, d, f = values[:4]
    check.check(f'cycle combination {weights}', d + f - a - 2 * b == loss)
    check.check(f'escape combination {weights}', 2 * (a + b - d - f) == spread)
    check.check(f'first lag {weights}', -b == loss + spread / 2)


def main() -> int:
    """Run the phase and integer checks."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    check.check('log interval', 2**1584 < 3**1000 < 2**1585)
    lags = 4 if args.quick else 25
    for period, width in ((700, 291), (1001, 416)):
        for weights in ((2, 3, 1, 2, 4), (3, 1, 0, 0, 0), (1, 0, 3, 2, 1)):
            check_phases(check, period, width, weights, lags)
    limit = 64 if args.quick else 1024
    previous = None
    seen = set()
    for y in range(1, limit + 2):
        row = []
        for _ in range(30):
            z = 3 * y + (y & -y)
            row.append(2 + y.bit_length() - z.bit_length())
            y = z
        if previous is not None:
            v = [a - b for a, b in zip(previous, row, strict=True)]
            pairs = list(pairwise(v))
            seen.update(a * b for a, b in pairs)
            check.check('opposite signs', all(-a * b == (a * b < 0) for a, b in pairs))
        previous = row
    check.check('both possible products', seen == {-1, 0})
    print('Models, lags per model, neighbor pairs:', 6, lags, limit)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
