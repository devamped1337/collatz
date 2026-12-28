"""Compare two finite calculations of the fourth-power constant term.

Run from the repository root with uv run --no-sync python and this file.
Both modes take a few seconds or less. All products and weights are exact
rationals. No finite-frequency error bound or high-order limit is tested.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def odd_part(x):
    return x // (x & -x)


def free_part(v, lattice):
    if not lattice:
        return v
    return Fraction(odd_part(v.numerator), odd_part(v.denominator))


def groups(limit, n):
    rows = defaultdict(list)
    for x in range(1, limit + 1, 2):
        y = x
        h = 0
        phase = Fraction(1)
        for i in range(1, n + 2):
            z = 3 * y + 1
            phase *= Fraction(3 * y, z)
            h += (z & -z).bit_length() - 1
            y = odd_part(z)
            if i >= n:
                e = i - n
                weight = Fraction((-1) ** e, x)
                rows[y].append((phase, Fraction(3**e * x, 1 << h), weight))
    return rows


def time_constant(rows, lattice):
    """Form the endpoint squares, then pair opposite frequencies."""
    coeff = defaultdict(Fraction)
    for row in rows:
        for (v, _, a), (w, _, b) in product(row, repeat=2):
            coeff[free_part(v / w, lattice)] += a * b
    return sum(c * coeff[1 / v] for v, c in coeff.items())


def prime_constant(rows, lattice):
    """Choose two endpoints, then balance the products of two inputs."""
    total = 0
    for left, right in product(rows, repeat=2):
        coeff = defaultdict(Fraction)
        for (_, v, a), (_, w, b) in product(left, right):
            coeff[free_part(v * w, lattice)] += a * b
        total += sum(c * c for c in coeff.values())
    return total


def short_period(y, n):
    z = y
    for _ in range(n):
        z = odd_part(3 * z + 1)
        if z == y:
            return True
    return False


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    depth, limit = (4, 15) if args.quick else (7, 31)
    for n in range(1, depth + 1):
        rows = groups(limit, n)
        for keep_one, lattice in product((False, True), repeat=2):
            for j in (1, 2, 0):
                selected = [
                    row
                    for y, row in rows.items()
                    if (y > 1 or keep_one) and (not j or j == 1 + short_period(y, n))
                ]
                first = time_constant(selected, lattice)
                second = prime_constant(selected, lattice)
                check.check(
                    f'depth {n}, list {j}, keep one {keep_one}, lattice {lattice}',
                    first == second,
                    f'{first} against {second}',
                )
    example = list(groups(3, 2).values())
    values = [time_constant(example, lattice) for lattice in (False, True)]
    check.check('alias at two', values == [Fraction(236, 27), Fraction(82, 27)])
    print('At depth two through three, interval and lattice', values)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
