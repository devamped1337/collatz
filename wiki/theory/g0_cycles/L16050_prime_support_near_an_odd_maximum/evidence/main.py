"""Test L16050 on odd paths ending at their maximum.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L16050_prime_support_near_an_odd_maximum/evidence/main.py
Use --quick for eight returns from odd starts below 512. Full mode uses
eight and sixteen returns from odd starts below 8192. A few seconds or
less with Python integers, fractions and tools. Check carries, prime power
spacing, window bounds and numerical constants, not abc or asymptotics.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from math import gcd, lcm, prod

from tools import Checker, evidence_parser


def powers(x: int) -> dict[int, int]:
    """Return each prime with its full power in the odd integer x."""
    ans = {}
    p = 3
    while p * p <= x:
        while x % p == 0:
            ans[p] = ans.get(p, 1) * p
            x //= p
        p += 2
    if x > 1:
        ans[x] = x
    return ans


def check_path(check: Checker, sites: list[int], steps: list[int]) -> tuple[int, int]:
    """Test distances, all window widths and both choices of divisors."""
    length = len(steps)
    size = length + 1
    label = f'{sites[0]}, {length}'
    coords = [1]
    for step in steps:
        coords.append(coords[-1] * max(3, step))
    common = {}
    large = 0
    for i, j in combinations(range(size), 2):
        carry = sum(3 ** (j - k - 1) * prod(steps[i:k]) for k in range(i, j))
        actual = prod(steps[i:j]) * sites[j] - 3 ** (j - i) * sites[i]
        common[i, j] = gcd(sites[i], sites[j])
        check.check(
            f'carry {label}, {i}, {j}',
            actual == carry
            and actual % common[i, j] == 0
            and 0 < actual * coords[i] <= size * coords[j],
        )
        large += common[i, j] > 2 * size

    factors = [powers(y) for y in sites]
    radicals = [prod(row) for row in factors]
    repeated = 0
    for prime in set().union(*factors):
        weights = [row.get(prime, 1) for row in factors]
        inserted = []
        for i in sorted(range(size), key=weights.__getitem__, reverse=True):
            if weights[i] <= 2 * size:
                break
            if inserted:
                nearest = min(coords[max(i, j)] // coords[min(i, j)] for j in inserted)
                check.check(
                    f'insertion {label}, {prime}, {i}',
                    nearest > 2 and weights[i] <= size * nearest,
                )
                repeated += 1
            inserted.append(i)
    check.check(
        f'factorization {label}',
        all(prod(row.values()) == y for row, y in zip(factors, sites)),
    )
    check.check(f'radical lcm {label}', lcm(*radicals) == prod(set().union(*factors)))

    for h in range(2, size + 1):
        loss = 1
        for start in range(size + 1 - h):
            interval = range(start, start + h)
            pairs = prod(common[pair] for pair in combinations(interval, 2))
            loss *= pairs
            for values in (sites, radicals):
                window = values[start : start + h]
                check.check(
                    f'window {label}, {h}, {start}',
                    lcm(*window) * pairs >= prod(window),
                )
        multiplicity = h * (h * h - 1) // 6
        check.check(
            f'mean loss {label}, {h}',
            loss
            <= coords[-1] ** multiplicity * size ** ((size + 1 - h) * h * (h - 1) // 2),
        )
    return large, repeated


def main() -> int:
    """Check finite paths and the two strict decimal comparisons."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    for x, bound in [
        (Fraction(2), 69315),
        (Fraction(3, 2), 40547),
        (Fraction(9, 2), 150408),
    ]:
        r = (x - 1) / (x + 1)
        upper = sum(2 * r**j / j for j in range(1, 40, 2)) + 2 * r**41 / (
            41 * (1 - r**2)
        )
        check.check(f'log {x}', upper < Fraction(bound, 100000))
    alpha = Fraction(5, 4)
    check.check('short constant', 2**146 > 9**46)
    check.check(
        'long constant',
        alpha * (1 - alpha * 40547 / 200000)
        > Fraction(324, 1000) * (1 + alpha * 150408 / 100000),
    )
    cases = (
        [(8, 512, 24, 10, 10)]
        if args.quick
        else [(8, 8192, 367, 208, 169), (16, 8192, 124, 81, 62)]
    )
    for length, stop, expected, pairs, later in cases:
        count = large = repeated = 0
        for x in range(1, stop, 2):
            sites = [x]
            steps = []
            for _ in range(length):
                y = 3 * sites[-1] + 1
                steps.append(y & -y)
                sites.append(y // steps[-1])
            if sites[-1] != max(sites) or sites[-1] == 1:
                continue
            a, b = check_path(check, sites, steps)
            count += 1
            large += a
            repeated += b
        check.check(
            f'coverage {length}',
            count == expected and large == pairs and repeated == later,
        )
        print(
            'length, paths, large gcd pairs, later insertions',
            length,
            count,
            large,
            repeated,
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
