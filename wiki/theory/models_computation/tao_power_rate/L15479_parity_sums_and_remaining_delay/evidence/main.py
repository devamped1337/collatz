"""Enclose harmonic parity sums at two depths by exact integer counts.

From the claim folder run uv run --no-sync python evidence/main.py.
The project environment supplies NumPy and the evidence harness. Both
modes take a few seconds or less. Quick mode checks a full period and a
block calculation at depth 9. Full mode also certifies opposite signs
for the finite and infinite sums at depth 33. No asymptotic is tested.
"""

import numpy as np

from tools import Checker, evidence_parser

SCALE = 1 << 56
DIRECT = 128
TAIL_FACTOR = 256


def direct(n, x):
    """Return the signs obtained by iterating from consecutive starts."""
    y = x
    for _ in range(n):
        y = (y + (y & 1) * (2 * y + 1)) // 2
    return 2 * (y & 1) - 1


def signs(b):
    """Read a full sign period from the two affine branches."""
    table = np.array([-1, 1], dtype=np.int8)
    for _ in range(b):
        size = len(table)
        next_table = np.empty(2 * size, dtype=np.int8)
        next_table[::2] = table
        next_table[1::2] = table[(3 * np.arange(size) + 2) % size]
        table = next_table
    return table


def block_counts(a, table, edges):
    """Sum signs over each block by shifting one periodic sum per odd count."""
    period = len(table)
    width = 1 << a
    y = np.arange(1, width + 1, dtype=np.int64)
    counts = np.zeros_like(y)
    for _ in range(a):
        odd = y & 1
        counts += odd
        y = (y + odd * (2 * y + 1)) // 2

    totals = np.zeros_like(edges)
    index = np.arange(period, dtype=np.int64)
    prefix = np.zeros(period + 1, dtype=np.int32)
    for j in range(a + 1):
        step = 3**j
        terms = table[(index * step) % period]
        np.cumsum(terms, dtype=np.int32, out=prefix[1:])
        shifts = (y[counts == j] * pow(step, -1, period)) % period
        # Each complete period has sum zero. A constant per shift
        # cancels on taking differences at successive edges.
        for shift in shifts:
            totals += prefix[(edges + shift) % period]
    return np.diff(totals)


def enclose(a, b, check):
    """Combine a short direct sum, block bounds and the alternating tail."""
    n = a + b
    width = 1 << a
    half = 1 << b
    table = signs(b)
    check.check(
        f'sign reversal at depth {b}', np.array_equal(table[:half], -table[half:])
    )

    x = np.arange(1, width * DIRECT + 1, dtype=np.int64)
    terms = direct(n, x) * (SCALE // x)
    if n == 33:
        cutoff = 11231
        lower = int(terms[:cutoff].sum()) - cutoff
        check.check('depth 33 through 11231 exceeds 1/50', 50 * lower > SCALE)
    total = int(terms.sum())
    low, high = total - len(x), total + len(x)

    end = TAIL_FACTOR * half
    splits = [DIRECT]
    while splits[-1] < end:
        left = splits[-1]
        splits.append(min(end, left + max(1, left // 1024)))
    edges = np.array(splits, dtype=np.int64)
    signed = block_counts(a, table, edges)
    sizes = width * np.diff(edges)
    check.check(
        f'feasible sign counts at depth {n}',
        bool(np.all(abs(signed) <= sizes) and np.all((signed + sizes) % 2 == 0)),
    )
    if n == 9:
        starts = np.arange(width * DIRECT + 1, width * end + 1, dtype=np.int64)
        raw = direct(n, starts)
        blocks = np.add.reduceat(raw, width * (edges[:-1] - DIRECT))
        check.check(
            'every depth 9 block agrees with iteration', np.array_equal(blocks, signed)
        )

    for left, right, size, diff in zip(
        splits[:-1], splits[1:], sizes, signed, strict=True
    ):
        positive = (int(size) + int(diff)) // 2
        negative = int(size) - positive
        small = SCALE // (width * right)
        large = SCALE // (width * left + 1) + 1
        low += positive * small - negative * large
        high += positive * large - negative * small
    low -= SCALE // TAIL_FACTOR
    high += SCALE // TAIL_FACTOR
    print(f'Depth {n} enclosure [{low},{high}] / {SCALE}')
    check.check(
        f'infinite sum at depth {n} below -1/100', low <= high and 100 * high < -SCALE
    )


def main():
    """Run the small direct comparison and, by default, the sign reversal."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    enclose(3, 6, check)
    if not args.quick:
        enclose(13, 20, check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
