"""Check stopped columns and the rule on singular Hankel windows.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16228_doubling_the_stopped_column_order/evidence/main.py

Python integer arithmetic. Allow about half a minute, or seconds with
--quick, which stops the column test at 20 instead of 40. For the longer
diagonals run the linked L16223 enumerator. These checks do not prove
the implications at unbounded dates.
"""

from __future__ import annotations

from bisect import bisect_left

from tools import Checker, evidence_parser


def nonsingular(word: int, r: int) -> bool:
    """Eliminate in the binary square starting at the low bit."""
    basis: dict[int, int] = {}
    for i in range(r):
        row = (word >> i) % (1 << r)
        while row:
            bit = row.bit_length()
            if bit not in basis:
                basis[bit] = row
                break
            row ^= basis[bit]
        if not row:
            return False
    return True


def predictable(word: int, length: int, d: int) -> bool:
    """Try all linear recurrences of the given order."""
    for coefficients in range(1 << d):
        for i in range(length - d):
            value = bin((word >> i) & coefficients).count('1') % 2
            if value != (word >> (i + d)) & 1:
                break
        else:
            return True
    return False


def trim(d: int) -> bool:
    """A string of singular squares has a predictable interior."""
    length = 4 * d + 3
    for word in range(1 << length):
        if any(nonsingular(word >> i, d + 1) for i in range(length - 2 * d)):
            continue
        if not predictable(word >> d, length - 2 * d, d):
            return False
    return True


def sums(weights: list[int], modulus: int) -> list[int]:
    """Generate all sums modulo the digit modulus."""
    values = [0]
    for w in weights:
        values += [(v + w) % modulus for v in values]
    return values


def followers(j: int) -> set[int]:
    """Join two halves to list every early start surviving j steps."""
    modulus = 8**j
    bound = 2 ** (2 * j + 7)
    weights = [8**i * pow(9, -i - 1, modulus) % modulus for i in range(j)]
    left = sums(weights[: j // 2], modulus)
    right = sorted(sums(weights[j // 2 :], modulus))
    starts = set()
    for a in left:
        for offset in (0, modulus):
            low = bisect_left(right, offset - a)
            high = bisect_left(right, offset - a + min(bound, modulus))
            for b in right[low:high]:
                for x in range(a + b - offset, bound, modulus):
                    if x >= 2:
                        starts.add(x)
    return starts


def stopped(x: int, end: int) -> tuple[int, int]:
    """Return the row and the position of its terminal seven, if present."""
    word = 0
    for j in range(end):
        if x % 8 in (1, 7):
            word |= 1 << j
        if x % 8 > 1:
            return word, j if x % 8 == 7 else -1
        x += x // 8
    return word, -1


def orders(checker: Checker, end: int) -> dict[tuple[int, int], int]:
    """At each diagonal extend the basis from the last column backwards."""
    rows = {}
    for j in range(end):
        starts = followers(j)
        terminal = set()
        for x in starts:
            rows[x], t = stopped(x, end)
            terminal.add(t)
        checker.check(f'Terminal seven at {j}', j in terminal)
    result = {}
    for length in range(1, end + 1):
        basis: dict[int, int] = {}
        at: dict[int, int] = {}
        for x in sorted(rows):
            w = rows[x] % (1 << length)
            while w:
                i = w.bit_length() - 1
                if i not in basis:
                    basis[i] = w
                    at[i] = x - 2
                    break
                w ^= basis[i]
        for n in range(length):
            result[n, length - n] = max(at[i] for i in range(n, length))
    return result


def main() -> int:
    """Check exact comparisons and the missing order under the reported cap."""
    args = evidence_parser(__doc__ or 'Check column orders.').parse_args()
    checker = Checker()
    for d in range(4):
        checker.check(f'Singular windows at order {d + 1}', trim(d))
    end = 20 if args.quick else 40
    a = orders(checker, end)
    varying = [
        length
        for length in range(1, min(end, 30) + 1)
        if a[0, length] != a[length - 1, 1]
    ]
    checker.check(
        'Nonconstant diagonals',
        varying == ([4, 13, 14, 17, 18] if args.quick else [4, 13, 14, 17, 18, 21, 23]),
    )
    checker.check('Projection', all(a[n, m] <= a[n - 1, m + 1] for n, m in a if n))
    checker.check(
        'Shift',
        all(
            v + 2 <= a[n + 1, m] + 2 + (a[n + 1, m] + 2) // 8
            for (n, m), v in a.items()
            if n + m < end
        ),
    )
    if not args.quick:
        checker.check(
            'Omitted comparison',
            (a[17, 5], a[17, 10]) == (23165394936262, 73557359209971711),
        )
        subset = {(n, m) for n, m in a if m <= 10} - {(17, 10)}
        for d, (bad, total) in enumerate(
            ((130, 314), (56, 275), (14, 237), (0, 200), (0, 164), (0, 129)), 1
        ):
            tests = [
                a[n, m + d] < 2 * a[n, m] for n, m in subset if (n, m + d) in subset
            ]
            checker.check(f'Gap {d}', (sum(tests), len(tests)) == (bad, total))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
