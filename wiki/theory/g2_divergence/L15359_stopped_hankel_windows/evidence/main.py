"""Check stopped Hankel windows and the native order comparisons in L15359.

Run uv run --no-sync python wiki/theory/g2_divergence/L15359_stopped_hankel_windows/evidence/main.py
from the repository root. Allow a few minutes and 1 GiB for the full
check, seconds for --quick (through n+m=19). Python integers and signed
64-bit NumPy arrays suffice. No input files or computed logs are used.
The search does not address the amplification beyond its finite range.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction

import numpy as np

from tools import Checker, evidence_parser


def mask(x: int, b: int, length: int) -> int:
    """Store early dates in the low bits, including the terminal readout."""
    word = 0
    for i in range(length):
        digit = x % b
        if digit in (1, b - 1):
            word |= 1 << i
        if digit > 1:
            break
        x += x // b
    return word


def pivots(data: list[tuple[int, int]], n: int, width: int) -> dict[int, int]:
    """Insert rows in order, always taking the earliest available column."""
    basis = {}
    costs = {}
    for index, word in data:
        row = (word >> n) & ((1 << width) - 1)
        while row:
            j = (row & -row).bit_length() - 1
            if j not in basis:
                basis[j] = row
                costs[j] = index
                break
            row ^= basis[j]
    return costs


def hankel(word: int, d: int) -> int:
    """Return the rank of the leading square of size d+1 over F_2."""
    return len(pivots([(i, word >> i) for i in range(d + 1)], 0, d + 1))


def check_windows(checker: Checker, quick: bool) -> None:
    """Count by the last one and, separately, by the first illegal digit."""
    last = 4 if quick else 7
    for d in range(last + 1):
        for j in range(d, 2 * d + 1):
            count = sum(hankel(word, d) == d + 1 for word in range(1 << j, 2 << j))
            checker.check(f'last one {j} at d={d}', count == 1 << (j - (j > d)))
    for b in (4, 8):
        for d in range(6):
            length = 2 * d + 1
            hits = 0
            for i in range(length + 1):
                for word in range(1 << i):
                    if i == length:
                        hits += hankel(word, d) == d + 1
                    else:
                        # One illegal digit reads one. The other b-3 read zero.
                        hits += b ** (length - i - 1) * (
                            (hankel(word | (1 << i), d) == d + 1)
                            + (b - 3) * (hankel(word, d) == d + 1)
                        )
            checker.check(f'b={b}, d={d}', hits == 2 ** (d + 1) * b**d)
    data = [(s, mask(s + 2, 4, 10)) for s in range(319)]
    costs = pivots(data, 6, 4)
    checker.check(
        'orders at 5/4',
        len(costs) == 4 and costs[0] == 162 and max(costs.values()) == 267,
    )
    checker.check('shifted witness', hankel(mask(164, 4, 13) >> 6, 3) == 4)
    raw = 0
    x = 8
    for i in range(12):
        raw |= (x % 8 in (1, 7)) << i
        x += x // 8
    checker.check(
        'stopping matters',
        hankel(raw >> 1, 5) == 6 and hankel(mask(8, 8, 12) >> 1, 5) == 1,
    )


def direct(n: int) -> list[int]:
    """Lift both legal digits until each class has at most one start."""
    bound = 1 << (2 * n + 7)
    starts = []

    def visit(r: int, i: int, y: int) -> None:
        step = 8**i
        if i == n:
            starts.extend(x for x in range(r, bound, step) if x >= 2)
        elif step >= bound:
            for _ in range(i, n):
                if y % 8 > 1:
                    return
                y += y // 8
            if r >= 2:
                starts.append(r)
        else:
            for digit in (0, 1):
                q = (digit - y) % 8
                if r + q * step < bound:
                    z = y + q * 9**i
                    visit(r + q * step, i + 1, z + z // 8)

    visit(0, 0, 0)
    return sorted(starts)


def sums(weights: list[int]) -> np.ndarray:
    """Index each subset sum by its binary word."""
    values = np.empty(1 << len(weights), dtype=np.int64)
    values[0] = 0
    for i, weight in enumerate(weights):
        size = 1 << i
        np.add(values[:size], weight, out=values[size : 2 * size])
    return values


def joined(n: int) -> list[int]:
    """Filter on 48 high bits, then reconstruct every candidate exactly."""
    modulus = 8**n
    bound = 1 << (2 * n + 7)
    exact = [8**i * pow(9, -i - 1, modulus) % modulus for i in range(n)]
    period = 1 << 48
    unit = modulus // period
    weights = [x // unit for x in exact]
    width = bound // unit + n - 1
    h = n // 2
    high = sums(weights[h:]) % period
    order = high.argsort()
    high = high[order]

    # Batch the other half, including all intervals crossing residue zero.
    k = min(h, 18)
    low = sums(weights[:k])
    starts = []
    for block, base in enumerate(sums(weights[k:h])):
        left = (1 - n - base - low) % period
        right = left + width
        first = high.searchsorted(left)
        stop = high.searchsorted(right % period) + (right >= period) * len(high)
        for j in np.flatnonzero(stop > first):
            prefix = (block << k) + int(j)
            for pos in range(first[j], stop[j]):
                word = prefix + (int(order[pos % len(order)]) << h)
                x = sum(a for i, a in enumerate(exact) if word >> i & 1) % modulus
                if 2 <= x < bound:
                    starts.append(x)
    return sorted(starts)


def followers(checker: Checker, last: int) -> list[tuple[int, int]]:
    """Check the lists, the last-one rows and the sufficient cost window."""
    starts = set()
    hist = Counter()
    for n in range(last + 1):
        values = direct(n) if n < 16 else joined(n)
        if 16 <= n <= 20:
            checker.check(f'direct agreement at {n}', values == direct(n))
        bound = 1 << (2 * n + 7)
        checker.check(
            f'range at {n}',
            values == sorted(set(values)) and 2 <= values[0] <= values[-1] < bound,
        )
        digits = []
        for x in values:
            y = x
            for _ in range(n):
                if y % 8 > 1:
                    raise ArithmeticError(f'illegal start {x} at depth {n}')
                y += y // 8
            digits.append(y % 8)
        checker.check(f'terminal pivot {n}', 7 in digits)
        a = min(x - 2 for x, d in zip(values, digits, strict=True) if d in (1, 7))
        top = (2 * a + 1) * 8**5 // 9**5
        checker.check(f'window cap {n}', 2 * a + 1 < bound)
        hist.update(
            hankel(mask(x, 8, n + 11) >> n, 5) for x in values if a + 2 <= x <= top
        )
        if n == 48:
            checker.check('least start', values[0] == 50250871038753933578455262657)
            checker.check('last order', a == 802803144164391302560775355903)
        starts.update(values)
    if last == 48:
        checker.check('window ranks', hist == Counter({0: 11, 1: 45, 2: 5, 3: 1, 4: 1}))
    return [(x - 2, mask(x, 8, last + 6)) for x in sorted(starts)]


def check_orders(checker: Checker, quick: bool) -> None:
    """Verify exact orders and rank deficiencies at the remaining cutoffs."""
    size = 19 if quick else 49
    data = followers(checker, size - 1)
    orders = {}
    for n in range(size):
        costs = pivots(data, n, size - n)
        if not checker.check(f'full rank from {n}', len(costs) == size - n):
            return
        largest = 0
        for j in range(size - n):
            largest = max(largest, costs[j])
            orders[n, j + 1] = largest
    checker.check(
        'native reference orders', orders[1, 6] == 9663 and orders[10, 3] == 7017919
    )
    ratios = {}
    extra = []
    for (n, m), a in orders.items():
        if n + m + 5 <= size:
            ratios[n, m] = Fraction(orders[n, m + 5], a)
        else:
            if 2 * a + 1 >= 1 << (2 * size + 5):
                raise ArithmeticError(f'need a higher cap at {n},{m}')
            rank = len(pivots([(s, w) for s, w in data if s < 2 * a], n, m + 5))
            extra.append(m + 5 - rank)
    checker.check(
        'exact doubling comparisons',
        len(ratios) == (105 if quick else 990) and min(ratios.values()) >= 2,
    )
    checker.check(
        'additional comparisons',
        len(extra) == (85 if quick else 235) and min(extra) >= 1,
    )
    if not quick:
        least = min(ratios.values())
        checker.check('minimum ratio', least == Fraction(7017919, 233015))
        checker.check(
            'all minimizers',
            {key for key, r in ratios.items() if r == least}
            == {(n, 9 - n) for n in range(9)},
        )
        checker.check('minimum additional deficiency', min(extra) == 4)


def main() -> int:
    """Check the stopped law and ordered rows on their stated finite ranges."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    check_windows(checker, args.quick)
    check_orders(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
