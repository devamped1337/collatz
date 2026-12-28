"""Test the weighted orbit operator at u=1/9 and the projection onto two sites.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16114_critical_weight_and_basin_projection/evidence/main.py
Use Python integers, fractions, and the shared checker. Allow a few seconds.
Check starts through 1024 and normalized powers through 24 (128 and 8
with --quick), plus truncated interior eigenvectors. These finite tests
cannot test an escaping orbit or determine the spectrum.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Apply the shortcut map once."""
    return (3 * x + 1 if x % 2 else x) // 2


def first_hit(x: int) -> tuple[int, Fraction]:
    """Compute the first visit to one and the coefficient from parity counts."""
    odds = 0
    for j in range(501):
        if x == 1:
            return j, Fraction(3) ** (j - 2 * odds)
        odds += x % 2
        x = step(x)
    raise ValueError(f'no visit to one within 500 steps, last site {x}')


def check_start(n: int, length: int, check: Checker) -> int:
    """Compare normalized columns and their limits against first-hit data."""
    visit, f = first_hit(n)
    _, g = first_hit(step(n))
    check.check(f'growth {n}', 0 < f <= n**2)
    check.check(f'coefficient recursion {n}', f == g / 3 if n % 2 else f == 3 * g)
    target = 2 if visit % 2 else 1
    projected = f / 3 if target == 2 else f
    check.check(f'projection norm {n}', projected * target**2 <= n**2)

    site = n
    weight = correction = Fraction(1)
    for t in range(length + 1):
        if t:
            for _ in range(2):
                if site % 2:
                    correction *= Fraction(3 * site + 1, 3 * site)
                    weight /= 3
                else:
                    weight *= 3
                site = step(site)
        norm = weight * site**2
        check.check(
            f'transport {n}, {t}',
            norm == n**2 * Fraction(3, 4) ** (2 * t) * correction**2,
        )
        if site == target:
            error = abs(weight - projected) * site**2
        else:
            error = norm + projected * target**2
        check.check(
            f'projection error {n}, {t}',
            error <= 2 * n**2 * Fraction(25, 27) ** (2 * t),
        )
        if 2 * t >= visit:
            check.check(f'stabilization {n}, {t}', error == 0)
    return visit


def check_kernel(m: int, depth: int, check: Checker) -> None:
    """Build partial eigenvectors for 1/5 and compute their residual by transport."""
    kernel = {2 * m: 1, (2 * m - 1) // 3: -9}
    vector = Counter()
    for j in range(depth + 1):
        for n, weight in kernel.items():
            vector[n << j] += 5 ** (depth - j) * weight
    residual = Counter()
    for n, weight in vector.items():
        residual[step(n)] += (5 if n % 2 else 45) * weight
        residual[n] -= 9 * weight
    actual = {n: x for n, x in residual.items() if x}
    expected = {n << depth: -9 * x for n, x in kernel.items()}
    check.check(f'kernel residual {m}, {depth}', actual == expected)


def main() -> int:
    """Run path, projection, and kernel tests."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    maximum, length = (128, 8) if args.quick else (1024, 24)
    visits = [check_start(n, length, check) for n in range(1, maximum + 1)]
    check.check('both sides of entry', min(visits) == 0 and max(visits) > 2 * length)
    for m in range(2, 34, 3):
        for depth in range(length + 1):
            check_kernel(m, depth, check)
    print(f'{maximum} starts, powers through {length}, latest visit {max(visits)}')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
