"""Check the two finite potential bounds and the descent range of L15300.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15300_signed_odd_residue_weights/evidence/main.py
Both modes take a few seconds. NumPy generates candidates. Python integers
check all 3^11 lifts, the coefficient intervals, a geometric tail bound, and
descent through one million. No instance of a permanent miss is assumed
or tested. The transfer to arbitrary sets and the limits are proved on paper.
"""

from __future__ import annotations

import numpy as np

from tools import Checker, evidence_parser

MOD = 3**10
SCALE = 10**8
DEN = 10**20
TERMS = 18


def coefficient(a: int, b: int, scale: int) -> int:
    """Floor scale times (a/b)^(8/7), with a verified upper endpoint."""
    target = scale**7 * a**8
    factor = b**8
    lo, hi = 0, 2 * scale
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if factor * mid**7 <= target:
            lo = mid
        else:
            hi = mid
    if not factor * lo**7 <= target < factor * (lo + 1) ** 7:
        raise ArithmeticError((a, b, scale))
    return lo


def candidate(sign: int, target: int, steps: int) -> list[int]:
    """Generate a vector using the recursion on first parents, in int64."""
    i = np.arange(MOD, dtype=np.int64)
    first_even = (4 * i + 1) % MOD
    first_odd = (2 * i + 1) % MOD
    ratio = coefficient(1, 4, SCALE)
    even = coefficient(3, 4, SCALE)
    odd = coefficient(3, 2, SCALE)

    def product(c: int, values: np.ndarray) -> np.ndarray:
        # Bound the product by 80 SCALE^2 before rounding.
        if not -40 * SCALE <= values.min() <= values.max() <= 40 * SCALE:
            raise ArithmeticError('candidate outside the multiplication range')
        return ((c + (values < 0)) * values) // SCALE

    v = np.full_like(i, 3 * SCALE)
    rows = np.empty(3 * MOD, dtype=np.int64)
    rows[::3] = -sign * SCALE
    for _ in range(steps):
        u = np.full_like(i, -32 * SCALE)
        for _ in range(14):
            u = v + product(ratio, u[first_even])
        rows[1::3] = product(even, u[first_even])
        rows[2::3] = sign * SCALE + product(odd, u[first_odd])
        v = np.minimum(rows.reshape(3, MOD).min(axis=0) - target - 1300, 16 * SCALE)
    return v.tolist()


def verify(check: Checker, sign: int, v: list[int], bound: int) -> None:
    """Check directly from the inverse formula, without the candidate recursion."""
    if not check.check(
        f'sign {sign} vector size and norm',
        len(v) == MOD and max(map(abs, v)) <= 16 * SCALE,
    ):
        return

    # Enumerate every allowed gap separately at the higher precision.
    weights = {g: coefficient(3, 1 << g, DEN) for g in range(1, 2 * TERMS + 1)}
    # 16 times first coefficient < 32. Successive factors are below 1/4.
    tail = (128 * SCALE * DEN + 3 * 4**TERMS - 1) // (3 * 4**TERMS)

    def residual(y: int) -> int:
        total = (sign * (y % 3 - 1) * SCALE - v[y % MOD]) * DEN
        if y % 3 == 0:
            return total
        for g in range(1 if y % 3 == 2 else 2, 2 * TERMS + 1, 2):
            x, remainder = divmod((y << g) - 1, 3)
            if remainder or x <= 0 or x % 2 == 0:
                raise ArithmeticError((y, g))
            value = v[x % MOD]
            total += value * (weights[g] + (value < 0))
        return total - tail

    # The positive odd representatives below twice the modulus cover all lifts.
    low, site = min((residual(y), y) for y in range(1, 6 * MOD, 2))
    check.check(
        f'sign {sign} all {3 * MOD} lifts at bound {bound}/{SCALE}',
        low >= bound * DEN,
        f'lower endpoint {low}/{SCALE * DEN} at {site}',
    )


def descends(x: int) -> bool:
    """Test at most a thousand odd returns for a strictly smaller site."""
    y = x
    for _ in range(1000):
        z = 3 * y + 1
        y = z // (z & -z)
        if y < x:
            return True
    return False


def main() -> int:
    """Run the same complete arithmetic checks in both modes."""
    evidence_parser(__doc__ or 'Check the finite bounds of L15300.').parse_args()
    check = Checker()
    verify(check, 1, candidate(1, 1_600_000, 120), 1_601_063)
    verify(check, -1, candidate(-1, -4_300_000, 126), -4_299_300)
    failure = next((x for x in range(3, 1_000_001, 2) if not descends(x)), None)
    check.check('odd descent for 3 through one million', failure is None, str(failure))
    check.check(
        'geometric factors for the first tilted minimum',
        121**8 < 2 * 111**8 and 7**7 < 3 * 6**7 and 82**56 < 2 * 81**56,
    )
    scale = 2**126
    check.check(
        'correction and cost per residue class',
        101 * scale + 10 < 102 * scale
        and 100000**8 * 1000**7 < 99997**8 * 1001**7
        and (255 * scale + 600) * 1001 < 430 * 600 * scale,
    )
    for horizon, count, millionths in ((1008, 555, 1000), (1344, 741, 15)):
        check.check(
            f'tail and odd count at cutoff {horizon}',
            430 * 7 * 82 * 1000 < millionths * 2 ** (horizon // 56)
            and 3 ** (8 * (count + 1)) > 2 ** (7 * (horizon - 1)),
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
