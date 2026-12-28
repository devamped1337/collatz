"""Test the product formula by finite circle averages and actual lift iteration.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16155_products_at_moving_shifts_and_lags/evidence/main.py
Use Python integers and tools.Checker. Allow a few seconds. Quick mode
reduces the circles and octave starts. The tests do not verify any limit,
the existence of exceptional paths, or the probability inputs.
"""

from __future__ import annotations

from itertools import product

from tools import Checker, evidence_parser


def overlap(size: int, width: int, lag: int) -> int:
    """Count the grid points predicted by the triangular overlap."""
    return max(0, width - min(lag % size, -lag % size))


def check_grid(check: Checker, size: int, width: int) -> None:
    """Compare a direct two-draw average with the covariance decomposition."""
    words = ('0', '10100', '101001010010')
    shifts = (0, 1, size // 8)
    phases = [(word, i) for word in words for i in range(len(word))]
    n = len(phases) + len(shifts)
    cyclic = [int(w[i]) for w, i in phases]
    mass = sum(cyclic)
    e = len(shifts)
    step = size - width
    mixed = set()
    for h in range(size + 2):
        future = [int(w[(i + h) % len(w)]) for w, i in phases]
        direct = 0
        for t in range(size):
            first = [*cyclic, *((t + u) % size < width for u in shifts)]
            second = [*future, *((t + u + h * step) % size < width for u in shifts)]
            outcomes = list(zip(first, second, strict=True))
            direct += sum(
                (a - x) * (b - y) for (a, b), (x, y) in product(outcomes, repeat=2)
            )
        same = sum(a * b for a, b in zip(cyclic, future, strict=True))
        double = sum(
            overlap(size, width, h * step + v - u) for u, v in product(shifts, repeat=2)
        )
        expected = n * (size * same + e * overlap(size, width, h * step))
        expected -= size * mass**2 + 2 * e * width * mass + double
        check.check(f'moving overlap {size, h}', direct == 2 * expected)
        mixed.add(expected)
        if h == 2:
            extra = len(phases) - 1
            special = n * size * (3 * mass - extra) - size * mass**2
            special += e * (n - e) * (3 * width - size) - 2 * width * e * mass
            check.check('lag two reduction', direct == 2 * special and special > 0)
    check.check('positive and negative controls', min(mixed) < 0 < max(mixed))


def check_lifts(check: Checker, limit: int) -> None:
    """Check both clocks and the effect of an early counted meeting."""
    total = 0
    for x in range(1, limit + 1):
        for k in (1, 5, 16, 39):
            a, b = x, x + k
            first, second = a, b
            i = j = 0
            met = False
            valid = True
            for t in range(33):
                valid &= first == a << t and second == b << t
                if a == b and i == j:
                    met = True
                if met:
                    valid &= first == second
                if a % 2:
                    first = 3 * first + (first & -first)
                    i += 1
                    a = 3 * a + 1
                if b % 2:
                    second = 3 * second + (second & -second)
                    j += 1
                    b = 3 * b + 1
                a //= 2
                b //= 2
            check.check(f'clocks {x, k}', valid)
            total += int(met)
    check.check('both meeting cases', 0 < total < 4 * limit)


def main() -> int:
    """Check the exact power inequalities, small sites, and products."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    check.check('exponents', 3**12 > 2**19 and 3**5 < 2**8)
    check.check('cycle bounds', 52**60 < 17**60 * 2**97 and 52**3 < 32 * 17**3)
    check.check('positive margin', 3 * 23 * 60 > 60**2 + 23**2)
    for x in range(1, 17, 2):
        y = x
        for _ in range(20):
            y = 3 * y + 1
            y //= y & -y
        check.check(f'small site {x}', y == 1)
    check_grid(check, 41, 17)
    if not args.quick:
        check_grid(check, 53, 22)
        check_grid(check, 70, 29)
    check_lifts(check, 32 if args.quick else 512)
    print('Grid products, cycle bounds, and lifted integer pairs')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
