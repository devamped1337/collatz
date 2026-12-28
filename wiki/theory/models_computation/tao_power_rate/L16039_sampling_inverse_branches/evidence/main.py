"""Compare conditional gap laws, inverse paths, and strict arrival tests.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16039_sampling_inverse_branches/evidence/main.py
Use --quick for the smaller tables and shorter paths. Both modes take
a few seconds or less. This uses tools and exact rational arithmetic.
The finite tests do not certify rates, infinite measures, or singularity.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction as Q
from itertools import accumulate, pairwise, product

from tools import Checker, evidence_parser


def densities(check: Checker, depth: int) -> list[list[Q]]:
    """Build the forward law with the first gap marked modulo a period."""
    rows = [[Q(1)]]
    for d in range(1, depth + 1):
        m = 3**d
        period = 2 * (m // 3)
        joint = defaultdict(Q)
        row = [Q(0)] * m
        for g in range(1, period + 1):
            scale = pow(2, -g, m)
            weight = Q(1 << (period - g), (1 << period) - 1)
            for z, value in enumerate(rows[-1]):
                y = (3 * z + 1) * scale % m
                joint[y, g] += value * weight * 3
                row[y] += value * weight * 3
        check.check(f'probability at {d}', sum(row) == m)
        for z, value in enumerate(rows[-1]):
            check.check(f'projection {d}, {z}', sum(row[z :: m // 3]) == 3 * value)
        for y, value in enumerate(row):
            check.check(f'support {d}, {y}', bool(value) == bool(y % 3))
            if d == 1 or not value:
                continue
            for g in range(1, period + 1):
                x, rem = divmod((y << g) - 1, 3)
                probability = Q(0)
                if not rem:
                    probability = Q(3, 1 << g) * rows[-1][x % (m // 3)] / value
                folded = probability * Q(1 << period, (1 << period) - 1)
                check.check(
                    f'conditional gap {d}, {y}, {g}', folded == joint[y, g] / value
                )
        rows.append(row)
    return rows


def likelihood(check: Checker, rows: list[list[Q]], largest: int) -> None:
    """Compare a path probability with the product of estimator increments."""
    schedule = (2, 2, 3, 3, 4, 5)[: len(rows)]
    initial = rows[2][1] - Q(3, 4) * rows[1][1]
    check.check('root without the loop', 0 < initial < rows[2][1])
    paths = [(1, Q(1), initial)]
    for d, new in pairwise(schedule):
        extensions = []
        for y, prob, estimate in paths:
            normalizer = initial if y == 1 else rows[d][y % (3**d)]
            for g in range(1, largest + 1):
                x, rem = divmod((y << g) - 1, 3)
                if rem or x == 1 or x % 3 == 0:
                    continue
                short = rows[d - 1][x % (3 ** (d - 1))]
                long = rows[new][x % (3**new)]
                mass = prob * Q(3, 1 << g) * short / normalizer
                updated = estimate * Q(3 * x + 1, 3 * x) * long / short
                check.check(f'likelihood at {x}', updated * mass * x == long)
                extensions.append((x, mass, updated))
        check.check(f'positive unit paths at precision {new}', bool(extensions))
        paths = extensions
    print(f'{len(paths)} unit paths, {len(schedule) - 1} edges, gaps through {largest}')


def strict(check: Checker, length: int, largest: int) -> None:
    """Compare the strict height tests in inverse and forward order."""
    for z in (1, 5, 7, 9):
        count = 0
        for gaps in product(range(1, largest + 1), repeat=length):
            x = z
            inverse = True
            correction = Q(1)
            total = 0
            for g in gaps:
                x, rem = divmod((x << g) - 1, 3)
                if rem:
                    break
                total += g
                correction *= Q(3 * x + 1, 3 * x)
                inverse &= x**16 > z**16 << total
            else:
                y = x
                forward = True
                for steps in range(total, 0, -1):
                    forward &= y**16 > z**16 << steps
                    y = (3 * y + 1 if y % 2 else y) // 2
                check.check(f'strict arrival {z}, {x}', y == z and inverse == forward)
                check.check(
                    f'correction {z}, {x}',
                    Q(z, x) == Q(3**length, 1 << total) * correction,
                )
                count += inverse
        check.check(f'unit target {z}', bool(count) == bool(z % 3))


def extra_trits(check: Checker, length: int) -> None:
    """Test the information split for independent gaps restricted to 1 through 4."""
    info = {}
    for n in range(1, length + 1):
        # At fixed total all words have equal probability. Group them
        # by the lower trits before looking at the next one.
        top = length + 2
        modulus = 3**top
        counts = defaultdict(int)
        for word in product(range(1, 5), repeat=n):
            offset = sum(
                3**i * pow(2, -u, modulus) for i, u in enumerate(accumulate(word))
            )
            counts[sum(word), offset % modulus] += 1
        for h in range(1, top + 1):
            low = 3 ** (h - 1)
            grouped = defaultdict(lambda: [0, 0, 0])
            for (u, v), count in counts.items():
                grouped[u, v % low][(v // low) % 3] += count
            value = Q(0)
            for (u, _), row in grouped.items():
                mass = sum(row)
                weight = Q(1 << (4 * n - u), 15**n)
                value += weight * (Q(3 * sum(x * x for x in row), mass) - mass)
            info[h, n] = value
            if min(h, n) > 1:
                check.check(f'first gap {h}, {n}', value <= info[h - 1, n - 1])
            for cut in range(1, min(h, n)):
                bound = info[h, cut] * info[h - cut, n - cut]
                check.check(f'trit split {h}, {n}, {cut}', 2 * value <= bound)


def main() -> int:
    """Check the finite gap and strict arrival calculations."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    depth, largest = (3, 7) if args.quick else (5, 10)
    rows = densities(check, depth)
    likelihood(check, rows, largest)
    strict(check, depth - 1, largest)
    extra_trits(check, depth)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
