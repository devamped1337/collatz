"""Certify the delayed lifts for L15357.

Run uv run --no-sync python wiki/theory/g2_divergence/L15357_delayed_lifts_and_packet_tails/evidence/main.py
from the repository root. Allow a few minutes for all 29 grids. Add --quick
for the 14 grids at depths two and three only (a few seconds). Use Arb
upper bounds, NumPy signed integer cell updates and Python integer powers.
The reduction to cells and the packet tail bound are proved on paper.
"""

from __future__ import annotations

from functools import cache

import numpy as np
from flint import arb, ctx

from tools import Checker, evidence_parser

SCALE = 2**30


@cache
def weights(period: int) -> np.ndarray:
    """Upper bounds for one period of the absolute cosine on closed cells."""
    endpoints = []
    for i in range(period):
        value = abs((arb(i) / period).cos_pi()) * SCALE
        upper = value.upper().floor().unique_fmpz()
        if upper is None:
            raise ArithmeticError('unresolved cosine enclosure')
        endpoints.append(min(SCALE, int(upper) + 1))
    endpoints.append(endpoints[0])
    return np.array(
        [max(endpoints[i], endpoints[i + 1]) for i in range(period)],
        dtype=np.int64,
    )


def check_grid(checker: Checker, k: int, size: int, s: int, steps: int) -> None:
    """Rebuild the successive upper vectors and certify the penultimate one."""
    name = f'k={k}, M={size}, s={s}'
    if not checker.check(
        f'{name} grid',
        2 <= k <= 5
        and 0 < s < 8**k
        and s % 8 == 1
        and 0 < size <= 2**22
        and size % 8**k == 0
        and size & (size - 1) == 0,
    ):
        return
    period = size // 8 ** (k - 2)
    weight = weights(period)
    if not checker.check(
        f'{name} cosine range', 0 < weight.min() <= weight.max() <= SCALE
    ):
        return
    shift = s * (size // 8**k)
    current = np.full(size, SCALE, dtype=np.int64)
    following = np.empty_like(current)
    maxima = [SCALE]
    for step in range(1, steps + 1):
        # A tile bounds the scratch space even on the largest grid.
        for start in range(0, size, 32768):
            stop = min(size, start + 32768)
            i = np.arange(start, stop, dtype=np.int64)
            left = weight[i % period]
            right = weight[(i + period // 8) % period]
            best = np.zeros_like(i)
            # Both bit choices see the same lifted cell before translation.
            base = 9 * i // 8
            for digit in range(8):
                for offset in (0, 1):
                    first = (base + digit * (size // 8) + offset) & (size - 1)
                    second = (first + shift) & (size - 1)
                    total = left * current[first] + right * current[second]
                    np.maximum(best, total, out=best)
            # At most 2*SCALE**2 + 2*SCALE - 1 < 2**62 before division.
            following[start:stop] = (best + 2 * SCALE - 1) // (2 * SCALE)
        if following.min() <= 0 or following.max() > SCALE:
            checker.check(f'{name} vector range at {step}', False)
            return
        maxima.append(int(following.max()))
        current, following = following, current

    # The previous iterate remains in following. The numerator is < 2**61.
    ratio = int(((SCALE * current + following - 1) // following).max())
    checker.check(
        f'{name} contraction at {ratio}/{SCALE}', 64 * ratio**135 < SCALE**135
    )
    checker.check(
        f'{name} prefactors',
        all(
            (5 * value) ** 135 * 8 ** (2 * (k + j) + 1) < (7 * SCALE) ** 135
            for j, value in enumerate(maxima)
        ),
    )


def main() -> int:
    """Run the complete certificate unless a smaller depth range is requested."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    ctx.prec = 128
    checker.check('other paired shifts', 64 * (arb.pi() / 8).cos() ** 135 < 1)
    checker.check('short lengths', 5**135 * 8**11 < 7**135)
    for k in range(2, 4 if args.quick else 6):
        for digit in range(1, 8):
            check_grid(checker, k, 8 ** (k + 1), 1 + 8 ** (k - 1) * digit, 24)
    if not args.quick:
        check_grid(checker, 5, 2**22, 1, 40)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
