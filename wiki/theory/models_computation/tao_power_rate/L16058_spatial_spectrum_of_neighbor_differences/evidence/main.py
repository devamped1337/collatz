"""Check threshold energies, branch identities, and prefix projections.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16058_spatial_spectrum_of_neighbor_differences/evidence/main.py
Uses tools and exact integer arithmetic. Allow a few seconds.
The finite identities do not test any limiting assertion or measure bound.
"""

from __future__ import annotations

from math import comb

from tools import Checker, evidence_parser


def record(x: int, n: int) -> tuple[int, int]:
    """Compute the adjusted record from a translate of initial count zero."""
    count = 0
    for _ in range(n):
        if x % 2:
            count += 1
            x = 3 * x + 1
        x //= 2
    return count, x


def strings(counts: list[int], coefficients: list[int], n: int) -> list[int]:
    """Evaluate a threshold sum at levels one through n."""
    return [
        sum(c for j, c in zip(counts, coefficients, strict=True) if j >= r)
        for r in range(1, n + 1)
    ]


def energy(n: int, shifts: list[int], coefficients: list[int], step: int = 1) -> int:
    """Sum squared norms over a complete prefix tree or one congruence class."""
    total = 0
    for v in range(0, 2**n, step):
        counts = [record(v + j, n)[0] for j in shifts]
        total += sum(x * x for x in strings(counts, coefficients, n))
    return total


def branches(n: int, check: Checker) -> None:
    """Test both branch comparisons before the horizon tends to infinity."""
    indices = [0, 2, 3]
    weights = [1, -2, 1]
    lhs = energy(n, [2 * j for j in indices], weights)
    rhs = energy(n - 1, indices, weights) + energy(
        n - 1, [3 * j for j in indices], weights
    )
    check.check(f'common first parity {n}', lhs == rhs and rhs > 0)
    for b in (1, -1):
        coeff = [c * factor for c in weights for factor in (-b, 1)]
        left = [3 * j + i for j in indices for i in (1, 2)]
        right = [4 * j + i for j in indices for i in (1, 2)]
        part = energy(n, right, coeff, 4)
        check.check(f'two branches {n},{b}', part == energy(n - 2, left, coeff))
        check.check(f'other residues {n},{b}', energy(n, right, coeff) > part > 0)


def projections(u: int, n: int, check: Checker) -> None:
    """Condition on low digits and compare translated threshold vectors."""
    size = u + n
    indices = [0, 1, 2]
    coeff = [1, -3, 2]
    weights = [2, 1, 3]
    total = projection = dead = 0
    for v in range(2**u):
        prefix = [record(v + i, u) for i in indices]
        counts = [j for j, _ in prefix]
        agreed = len(set(prefix)) == 1
        dead += agreed
        means = [
            sum(
                comb(n, b)
                * sum(c for j, c in zip(counts, coeff, strict=True) if j + b >= r)
                for b in range(n + 1)
            )
            for r in range(1, size + 1)
        ]
        projection += sum(value * value for value in means)
        vectors = [[0] * size for _ in weights]
        for m in range(2**n):
            average = [0] * size
            for h, weight in enumerate(weights):
                x = v + ((m + h) << u)
                grown = [record(x + j, size)[0] for j in indices]
                string = strings(grown, coeff, size)
                for i, value in enumerate(string):
                    vectors[h][i] += value
                    average[i] += weight * value
                distance = -sum(
                    coeff[i] * coeff[j] * abs(grown[i] - grown[j])
                    for i in range(len(indices))
                    for j in range(i)
                )
                square = sum(value * value for value in string)
                check.check('threshold polarization', distance == square)
                if agreed:
                    check.check('dead family', square == 0)
            total += sum(value * value for value in average)
        check.check('conditional means', all(vector == means for vector in vectors))
    check.check(
        f'projection {u},{n}', 2**n * total >= sum(weights) ** 2 * projection > 0
    )
    check.check(f'agreed classes {u}', dead == {3: 0, 4: 0, 5: 1, 6: 3}[u])
    print('Low bits, remaining bits, squared mean numerator', u, n, projection)


def main() -> int:
    """Vary prefix sizes and translation lengths."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    limit = 6 if args.quick else 10
    for n in range(4, limit + 1):
        branches(n, check)
    sizes = [(3, 2), (5, 2)] if args.quick else [(3, 2), (4, 2), (5, 4), (6, 5)]
    for u, n in sizes:
        projections(u, n, check)
    print('Complete trees through depth', limit)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
