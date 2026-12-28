"""Test the phase at the prefix and the Pfaffian grid identities.

From the repository root run uv run --no-sync python
wiki/theory/models_computation/tao_power_rate/L16147_critical_window_marks/evidence/main.py
with optional --quick. The tests use integers and take a few seconds
or less. They do not simulate or verify the limiting flow.
"""

from __future__ import annotations

from functools import cache

from tools import Checker, evidence_parser


def prefix(m: int, length: int) -> tuple[int, int] | None:
    """Vary the unread quotient, including lifts of a window across a period."""
    width = 1 << length
    period = 1 << m
    crossings = wraps = 0
    for r in range(period):
        for shift in range(width):
            wraps += r + shift >= period
            expected = None
            for v in (1, 5, 2**63 + 17):
                x = period * v + r
                y = x + shift
                count = 0
                crossed = False
                for t in range(1, m + 1):
                    if y % 2:
                        y = 3 * y + 1
                        count += 1
                    y //= 2
                    scale = 3**count
                    if not crossed and scale * width <= 1 << t:
                        delta = (y << t) - scale * x
                        if not 0 <= 3 * delta <= (3 + t) << t:
                            return None
                        crossings += 1
                        crossed = True
                phase = 3**count * r // period
                d = y - 3**count * v - phase
                if expected is None:
                    expected = count, d
                if (count, d) != expected:
                    return None
                for bottom in range(count + 1):
                    base, fraction = divmod(3**bottom * r, period)
                    factor = 3 ** (count - bottom)
                    site = factor * (3**bottom * v + base) + factor * fraction // period
                    if site + d != y:
                        return None
    return crossings, wraps


def pfaffians(matrix: list[list[int]], n: int) -> list[int]:
    """Expand along the first row for each subset of the n pairs."""

    @cache
    def pf(indices: tuple[int, ...]) -> int:
        if not indices:
            return 1
        return sum(
            (-1) ** (i - 1)
            * matrix[indices[0]][indices[i]]
            * pf(indices[1:i] + indices[i + 1 :])
            for i in range(1, len(indices))
        )

    return [
        pf(tuple(i for i in range(2 * n) if mask >> (i // 2) & 1))
        for mask in range(1 << n)
    ]


def differences(n: int, values: list[int]) -> bool:
    """Compare inclusion and exclusion with the mixed difference formula."""
    scale = values[0]
    ends = [i // 2 + i % 2 for i in range(2 * n)]
    raw = [[0] * (2 * n) for _ in ends]
    mixed = [[0] * (2 * n) for _ in ends]
    for i, x in enumerate(ends):
        for j in range(i + 1, 2 * n):
            raw[i][j] = values[ends[j] - x]
    for i in range(n):
        mixed[2 * i][2 * i + 1] = scale - values[1]
        for j in range(i + 1, n):
            d = j - i
            lo, mid, hi = values[d - 1 : d + 2]
            mixed[2 * i][2 * j] = mid
            mixed[2 * i][2 * j + 1] = mid - hi
            mixed[2 * i + 1][2 * j] = mid - lo
            mixed[2 * i + 1][2 * j + 1] = 2 * mid - lo - hi

    same = pfaffians(raw, n)
    split = pfaffians(mixed, n)
    for mask, actual in enumerate(split):
        expected = 0
        sub = mask
        while True:
            expected += (
                (-1) ** sub.bit_count() * scale ** (mask ^ sub).bit_count() * same[sub]
            )
            if not sub:
                break
            sub = (sub - 1) & mask
        if actual != expected:
            return False
    return True


def main() -> int:
    """Check prefix lifts and all subsets of two grids of kernel values."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    m, length, n = (5, 3, 4) if args.quick else (8, 4, 8)
    expected = (168, 28) if args.quick else (2208, 120)
    check.check('phase and first crossing', prefix(m, length) == expected)
    check.check('cubic data', differences(n, [(n + 2 - i) ** 3 for i in range(n + 1)]))
    check.check(
        'dyadic data', differences(n, [1 << (n * n - i * i) for i in range(n + 1)])
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
