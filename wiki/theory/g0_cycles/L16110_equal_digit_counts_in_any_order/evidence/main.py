"""Test count isolation, multiplication walks, and genuine odd paths.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L16110_equal_digit_counts_in_any_order/evidence/main.py
Allow a few seconds. Python integers and tools.Checker suffice. Both modes
test all six orders. Quick mode uses fewer thresholds and graphs. This
does not check the infinite families or the asymptotic width bounds.
"""

from __future__ import annotations

from collections import Counter
from itertools import permutations, product

from tools import Checker, evidence_parser

State = tuple[int, int, int]
Counts = Counter[tuple[int, int]]


def counts(n: int, width: int, period: int) -> Counts:
    """Read padded windows directly, including those crossing bit zero."""
    bits = n << (width - 1)
    out = Counter()
    start = 1 - width
    while bits:
        word = bits % (1 << width)
        if word:
            out[start % period, word] += 1
        bits >>= 1
        start += 1
    return out


def difference(n: int, width: int, period: int) -> Counts:
    """Keep negative entries when taking the first difference."""
    value = counts(n, width, period)
    value.subtract(counts(n - 1, width, period))
    return value


def thresholds(check: Checker, limit: int) -> None:
    """Compare the four cut fields with the isolated differences."""
    rows = (1, 3, 5, 9, 15, 25, 45)
    for width, period in product(range(1, limit + 1), (1, 2, 3)):
        scale = 1 << 12
        for p, r, u in product(rows[1:], rows, (0, 3, 7)):
            v = u + (1 << width)
            left = u * scale + scale // p
            right = v * scale + scale // p
            actual = counts(r * (left + 1), width, period)
            actual.subtract(counts(r * left, width, period))
            actual.subtract(counts(r * (right + 1), width, period))
            actual.update(counts(r * right, width, period))
            expected = Counter()
            if r % p == 0:
                expected = difference(r * u + r // p, width, period)
                expected.subtract(difference(r * v + r // p, width, period))
            check.check(f'cut {width, period, p, r, u}', actual == expected)


def complement(check: Checker, field: int, q: int, width: int, period: int) -> int:
    """Subtract a closed input walk from an integer multiple of the full graph."""
    size = 1 << (width - 1)

    def advance(state: State, bit: int) -> State:
        phase, carry, queue = state
        value = queue + bit * size
        return (phase + 1) % period, (carry + q * (value % 2)) // 2, value // 2

    origin = ((1 - width) % period, 0, 0)
    removed = Counter()
    state = origin
    n = field
    while n or state != origin:
        removed[state, n % 2] += 1
        state = advance(state, n % 2)
        n >>= 1
    copies = max(removed.values()) + 1
    edges = {
        s: [digit for digit in (0, 1) for _ in range(copies - removed[s, digit])]
        for s in product(range(period), range(q), range(size))
    }
    stack = [(origin, 0)]
    reversed_bits = []
    while stack:
        state = stack[-1][0]
        if edges[state]:
            digit = edges[state].pop()
            stack.append((advance(state, digit), digit))
        else:
            reversed_bits.append(stack.pop()[1])
    check.check('all edges used', not any(edges.values()))
    z = 0
    for digit in reversed_bits[:-1]:
        z = 2 * z + digit
    uniform = Counter(
        {(i, word): copies * q for i in range(period) for word in range(1, 2 * size)}
    )
    for r in range(1, q + 1):
        if q % r == 0:
            total = counts(r * z, width, period) + counts(r * field, width, period)
            check.check(f'row {r}', total == uniform)
    check.check('weighted singles', (z + field) % (2**period - 1) == 0)
    return z


def odd_step(x: int) -> tuple[int, int]:
    """Return the successor and the exact number of halvings."""
    n = 3 * x + 1
    divisor = n & -n
    return n // divisor, divisor.bit_length() - 1


def check_path(check: Checker) -> None:
    """Use a complementary field to preserve two-bit counts."""
    z = complement(check, 4, 9, 2, 1)
    top = z.bit_length() + 32
    x = 889 + (z << 16) + (4 << top)
    y, e = odd_step(x)
    end, f = odd_step(y)
    check.check('orbit', end == 1001 + (9 * z << 13) + (36 << (top - 3)))
    check.check('schedule', (e, f, odd_step(end)[1]) == (2, 1, 2))
    check.check('order and spread', y < x < end < 2 * y)
    check.check(
        'low bits and leading bits', x % 8 == end % 8 and x >> top == end >> top
    )
    check.check('high alignment', x.bit_length() == end.bit_length() == top + 3)
    check.check('padded counts', counts(x, 2, 1) == counts(end, 2, 1))


def check_orders(check: Checker) -> None:
    """Check a width-one example in each of the six size orders."""
    examples = (
        (107, 3, 5),
        (353, 4, 5),
        (417, 3, 7),
        (417, 3, 8),
        (859, 2, 7),
        (8539, 2, 3),
    )
    seen = set()
    for start, middle, stop in examples:
        x = start
        records = set()
        path = []
        samples = []
        for i in range(stop + 1):
            path.append(x)
            y, e = odd_step(x)
            check.check('exponent', e in (1, 2))
            if i in (0, middle, stop):
                records.add((x.bit_length(), x.bit_count(), e))
                samples.append(x)
            x = y
        check.check('three equal records', len(records) == 1)
        check.check(
            'distinct narrow path',
            len(set(path)) == len(path) and max(path) < 3 * min(path),
        )
        seen.add(tuple(sorted(range(3), key=samples.__getitem__)))
    check.check('all six orders', seen == set(permutations(range(3))))


def main() -> int:
    """Run the exact finite checks."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    thresholds(check, 2 if args.quick else 4)
    check_path(check)
    if not args.quick:
        complement(check, 19, 45, 3, 2)
        complement(check, 27, 15, 1, 3)
    check_orders(check)
    print('Thresholds, complementary fields, and six orders')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
