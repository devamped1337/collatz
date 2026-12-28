"""Test the square coding, margins, and three digit readings on finite paths.

Run from the repository root with
uv run --no-sync python wiki/theory/g2_divergence/L16069_patterns_at_depth/evidence/main.py
Both modes use the standard library, integers, and tools. Allow a few
seconds. Use --quick for sides through three, 16 small starts and a
128-row long path instead of four, 64 and 512. No limit, logarithm
estimate, or unbounded trajectory is checked.
"""

from __future__ import annotations

from itertools import product

from tools import Checker, evidence_parser

Square = tuple[tuple[int, ...], ...]


def squares(side: int, check: Checker) -> dict[int, Square]:
    """Fill from two adjacent edges and index the squares by their diagonals."""
    table = {}
    for bits in product(range(2), repeat=side):
        for trits in product(range(3), repeat=side):
            rows = []
            diagonal = 0
            north = bits
            for r, carry in enumerate(trits):
                row = []
                for bit in north:
                    v = 3 * bit + carry
                    row.append(v)
                    carry = v // 2
                diagonal = 6 * diagonal + row[side - r - 1]
                rows.append(tuple(row))
                north = tuple(v % 2 for v in row)
            table[diagonal] = tuple(rows)
    check.check(f'diagonal bijection {side=}', set(table) == set(range(6**side)))
    return table


def path(x: int, n: int) -> tuple[list[int], list[int], list[int]]:
    """Record the first n+1 odd dates from direct shortcut iteration."""
    sites = []
    dates = []
    while len(dates) <= n:
        if x % 2:
            dates.append(len(sites))
        sites.append(x)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return sites, dates, [sites[t] << t for t in dates]


def digits(x: int, check: Checker) -> set[bool]:
    """Read binary rows, ternary columns and base-six diagonals to their ends."""
    sites, dates, rows = path(x, 16)
    endpoints = set()
    for k, q in enumerate(dates[:-1]):
        check.check(f'row update {x=} {k=}', rows[k + 1] == 3 * rows[k] + (1 << q))
        for i in range(q, rows[k].bit_length() + 2):
            v = (rows[k + 1] >> i) % 6
            check.check(f'bit {x=} {k=} {i=}', v // 3 == (sites[q] >> (i - q)) % 2)
    for i in range(dates[0] + 1, dates[-1] + 1):
        trits = x >> i
        for k, q in enumerate(dates):
            if q >= i:
                break
            trits = trits * 3 + (rows[k + 1] >> i) % 3
        check.check(f'trits {x=} {i=}', trits == sites[i])
    for n in range(dates[0], dates[-1]):
        value = x >> (n + 1)
        a = max(k for k, q in enumerate(dates) if q + k <= n)
        for k in range(a + 1):
            value = value * 6 + (rows[k + 1] >> (n - k)) % 6
        j = n - a
        doubled = j == dates[a]
        endpoints.add(doubled)
        expected = 2 * sites[j + 1] if doubled else sites[j]
        check.check(f'diagonal {x=} {n=}', value == expected)
    return endpoints


def margins(
    x: int, n: int, side: int, table: dict[int, Square], check: Checker
) -> None:
    """Compare the leading quotient with every actual square at margin one."""
    sites, dates, rows = path(x, n)
    check.check(f'distinct sites {x=}', len({sites[q] for q in dates[:n]}) == n)
    top = [u.bit_length() - 1 for u in rows]
    depth = 3 * (side + 1)
    kept = 0
    seen = set()
    for t in range(side + 1, n - 1):
        j = top[t] - depth
        inside = all(
            dates[k] < j - 1 and j + side <= top[k] for k in range(t - side - 1, t + 1)
        )
        if not inside:
            check.check(f'width failure {t=}', sites[dates[t + 1]] < 2 ** (depth + 4))
            continue
        kept += 1
        block = tuple(
            tuple((rows[k + 1] >> i) % 6 for i in range(j, j + side))
            for k in range(t - side, t)
        )
        z = sites[dates[t]]
        leading = z >> (z.bit_length() - 1 - depth)
        code = leading % (6**side)
        check.check(f'square {t=} {side=}', block == table[code])
        seen.add(code)
    print('Rows, side, retained squares, distinct patterns', n, side, kept, len(seen))
    if x == 27:
        check.check('discard boundary squares', kept < n - side - 2)
    else:
        check.check('all margins fit', kept == n - side - 2)
        if side <= 2:
            check.check('all small patterns', seen == set(table))


def main() -> int:
    """Exercise both diagonal endpoints and both sides of the margin test."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    side, bound, n = (3, 16, 128) if args.quick else (4, 64, 512)
    for length in range(1, side + 1):
        table = squares(length, check)
        margins(2 ** (n + 2) - 1, n, length, table, check)
        margins(27, 30, length, table, check)
    endpoints = set()
    for x in range(1, bound + 1):
        endpoints.update(digits(x, check))
    check.check('both diagonal endpoints', endpoints == {False, True})
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
