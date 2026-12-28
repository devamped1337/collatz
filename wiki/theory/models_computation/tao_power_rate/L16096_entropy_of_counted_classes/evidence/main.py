"""Check finite window counts, affine bounds, and the extra trit.

From the repository root run uv run --no-sync python
wiki/theory/models_computation/tao_power_rate/L16096_entropy_of_counted_classes/evidence/main.py
with optional --quick. Both integer tests take a few seconds or less.
They test the finite reductions, not the asymptotic entropy laws.
"""

from __future__ import annotations

from collections import Counter
from math import comb

from tools import Checker, evidence_parser


def trits(d: int) -> bool:
    """Read the ones from the right and recover the input class modulo three."""
    period = 1 << d
    words = set()
    for start in range(1, 3 * period + 1):
        y = start
        mask = 0
        for i in range(d):
            if y % 2:
                mask |= 1 << i
                y = 3 * y + 1
            y //= 2
        if start <= period:
            words.add(mask)
        scale = 1
        num = 0
        for i in reversed(range(d)):
            if mask >> i & 1:
                num += scale << i
                scale *= 3
        if num + scale * start != period * y or not 0 <= num < period * scale:
            return False
        trit = num * pow(period, -1, 3 * scale) % (3 * scale)
        quotient, rem = divmod(period * (y - trit), scale)
        if rem or quotient % 3 != start % 3:
            return False
        classes = {period * ((y - trit) // scale - j) % 3 for j in range(3)}
        if classes != {0, 1, 2}:
            return False
    return len(words) == period


def window(anchor: int, width: int, steps: int) -> tuple[int, int] | None:
    """Group real starts and test bounds before, at, and after the crossing."""
    sites = list(range(anchor, anchor + width))
    counts = [0] * width
    least = sites.copy()
    crossed = set()
    records = 0
    for n in range(1, steps + 1):
        for i, y in enumerate(sites):
            if y % 2:
                y = 3 * y + 1
                counts[i] += 1
            z = y // 2
            sites[i] = z
            k = counts[i]
            scale = 3**k
            if z < least[i]:
                offset = (z << n) - scale * (anchor + i)
                if not 0 <= 3 * offset <= n << n:
                    return None
                least[i] = z
                records += 1
            if i in crossed:
                continue
            delta = (z << n) - scale * anchor
            if scale * width <= 1 << n:
                if scale * width * 2 <= 1 << n or not 0 <= 3 * delta <= (3 + n) << n:
                    return None
                crossed.add(i)
            elif not 0 <= 3 * delta <= (3 + n) * scale * width:
                return None

        sizes = Counter(zip(sites, counts))
        if any(size > comb(n, k) for (_, k), size in sizes.items()):
            return None
    return len(crossed), records


def main() -> int:
    """Test full periods, small translates, and large translates."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    digits, width, steps = (6, 8, 9) if args.quick else (10, 32, 20)
    check.check('extra trit at every word', all(trits(i) for i in range(1, digits + 1)))
    expected = ((36, 182), (35, 269)) if args.quick else ((845, 5582), (831, 9001))
    for base, target in zip((1, 2**71 + 5), expected, strict=True):
        results = [window(base + i, width, steps) for i in range(width)]
        totals = tuple(sum(r[j] for r in results if r is not None) for j in range(2))
        check.check(
            f'window estimates at base {base}', None not in results and totals == target
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
