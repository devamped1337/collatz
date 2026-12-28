"""Check the common observation time, shifted counts and records in L16149.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16149_blocks_of_contraction_times/evidence/main.py
Both modes use exact integers and take a few seconds or less.
"""

from __future__ import annotations

from functools import cache

from tools import Checker, evidence_parser


def advance(x: int, count: int, steps: int) -> tuple[int, int]:
    """Move a signed site and its adjusted count through the requested steps."""
    for _ in range(steps):
        if x % 2:
            count += 1
            x = 3 * x + 1
        x //= 2
    return x, count


@cache
def record(x: int) -> tuple[tuple[int, int, int], tuple[int, int, int]]:
    """Find the tilted minimum and first hit of one on this finite sample."""
    path = []
    y = x
    count = 0
    while y != 1:
        path.append((len(path), y, count))
        if len(path) == 2048:
            raise ValueError(f'no visit to one within the sample bound from {x}')
        y, count = advance(y, count, 1)
    hit = (len(path), 1, count)
    path.append(hit)
    minimum = min(path, key=lambda state: state[1] ** 16 << state[0])
    return minimum, hit


def check_block(m: int, check: Checker) -> tuple[int, int, int]:
    """Exhaust the low bits, two exponent choices and three signed shifts."""
    size = 1 << (m + 2)
    paths = retained = merged = 0
    for residue in range(size):
        v = 2048 * size + residue
        lifted = v + 5 * size
        seen = set()
        valid = True
        for r in range(m + 1):
            c = 0
            while 3 ** (c + 1) <= 1 << r:
                c += 1
            for a in (c, c + 1):
                for j in (-1, 0, 1):
                    paths += 1
                    start = (3**a * v >> r) + j
                    t = m + 2 - r
                    y, b = advance(start, a, t)
                    y0, b0 = advance((3**a * residue >> r) + j, a, t)
                    y1, b1 = advance((3**a * lifted >> r) + j, a, t)
                    valid &= b0 == b == b1 and y == y0 + 2048 * 3**b
                    valid &= y1 == y + 5 * 3**b
                    if (y, b) in seen:
                        merged += 1
                    seen.add((y, b))
                    origin = record(start)
                    if origin[0][0] >= t:
                        retained += 1
                        for before, after in zip(origin, record(y), strict=True):
                            valid &= (r + before[0], before[1], a + before[2]) == (
                                m + 2 + after[0],
                                after[1],
                                b + after[2],
                            )
        check.check(f'common date and records at {m} {residue}', valid)
    return paths, retained, merged


def main() -> int:
    """Compare every birth with its low-bit lift and shifted records."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    totals = [check_block(m, check) for m in ((3, 5) if args.quick else (3, 5, 7))]
    expected = [(768, 768, 502), (4608, 4608, 3354), (24576, 24576, 19147)]
    check.check(
        'birth, record and repeat totals',
        totals == (expected[:2] if args.quick else expected),
    )
    print('Births, records and repeated states', totals)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
