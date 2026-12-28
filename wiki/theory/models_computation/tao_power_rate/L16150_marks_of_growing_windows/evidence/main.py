"""Test first contraction, block lifts and distinct records in L16150.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16150_marks_of_growing_windows/evidence/main.py
Use exact integer arithmetic. Allow a few seconds in either mode.
"""

from __future__ import annotations

from functools import cache

from tools import Checker, evidence_parser


@cache
def visit_one(x: int) -> tuple[int, int, int, int, int]:
    """Return the minimum triple and the date and count at one."""
    path = []
    count = 0
    while x != 1:
        if len(path) == 2048:
            raise ValueError('finite sample exceeded the time limit')
        path.append((len(path), x, count))
        if x % 2:
            count += 1
            x = 3 * x + 1
        x //= 2
    hit = len(path)
    path.append((hit, 1, count))
    return (*min(path, key=lambda item: item[1] ** 16 << item[0]), hit, count)


def contraction(x: int, length: int) -> tuple[int, int, int]:
    """Stop at the first multiplier at most two to the negative length."""
    d = k = 0
    while 1 << d < 3**k << length:
        if d == 2048:
            raise ValueError('no contraction in the finite test')
        if x % 2:
            x = 3 * x + 1
            k += 1
        x //= 2
        d += 1
    return d, x, k


def block_origin(x: int, d: int, length: int) -> tuple[int, int]:
    """Use the count prescribed at the origin, computed by integer powers."""
    k = 0
    while 3 ** (k + 1) <= 1 << (d - length):
        k += 1
    return (x * 3**k) >> d, k


def window(x: int, length: int, check: Checker) -> tuple[int, int, int, int]:
    """Compare actual classes with continuations of the covered entries."""
    records = set()
    pairs = set()
    classes = set()
    continuations = set()
    early = 0
    valid = True
    for start in range(x, x + (1 << length)):
        d, y, k = contraction(start, length)
        centre, prescribed = block_origin(x, d, length)
        valid &= prescribed == k and 0 <= y - centre <= 2 + d // 3
        for origin in range(max(length, d - 4), d + 1):
            v, common = block_origin(x, origin, length)
            shift = centre - ((v * 3 ** (k - common)) >> (d - origin))
            valid &= 0 <= shift <= 3
        h, site, a, t, b = visit_one(start)
        pairs.add((h, site))
        records.add((h, site, a, t, b))
        # After a hit on one, the state at a common date depends only on 2b-t.
        classes.add(2 * b - t)
        g, target, c, u, e = visit_one(y)
        continuations.add(2 * (e + k) - (d + u))
        if h >= d:
            valid &= (h, site, a, t, b) == (d + g, target, k + c, d + u, k + e)
        else:
            early += 1
    check.check(f'contraction, lifts and records from {x} at {length}', valid)
    check.check(f'classes from {x} at {length}', classes == continuations)
    return len(classes), len(pairs), len(records), early


def main() -> int:
    """Run small complete windows at several positions and scales."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    rows = [
        window((1 << (length + 11)) + offset, length, check)
        for length in ((4, 6) if args.quick else (4, 6, 9))
        for offset in (0, 31, 173)
    ]
    totals = tuple(map(sum, zip(*rows, strict=True)))
    check.check(
        'record totals',
        totals == ((45, 45, 45, 0) if args.quick else (89, 89, 89, 0)),
    )
    print('Classes, pairs, records and early minima', totals)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
