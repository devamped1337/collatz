"""Check signed initial ranges by inversion and by forward crossings.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15894_signed_short_ranges_of_linked_powers/evidence/main.py
Add --quick for a smaller grid. Both modes use tools and integer arithmetic
and take about a second or less. The identities do not test the asymptotics.
"""

from functools import cache

from tools import Checker, evidence_parser


@cache
def signed_count(j, y):
    """Invert U at y by the valuation of the predecessor."""
    if j == 0:
        return 2 * (y % 2) - 1
    total = 0
    power = 1
    while y % power == 0:
        odd, rem = divmod(2 * (y // power) - 1, 3)
        if rem == 0:
            total += signed_count(j - 1, power * odd)
        power *= 2
    return total


def linked(m, b):
    """Sum the signed deletions separately for each binary power."""
    row = [0] * (m + b + 1)
    for d in range(1, m + 1):
        modulus = 3**d
        for r in range(1, b + d + 1):
            u, rem = divmod(2**r, modulus)
            if u % 2 and 3 * rem < modulus:
                row[r] += signed_count(m - d, u << (b + d - r))
    return row


def clocks(n, m):
    """Unsigned and signed counts through 2^n/3^m after t shortcuts."""
    unsigned = [0] * (n + 1)
    signed = [0] * (n + 1)
    for x in range(1, 2**n // 3**m + 1):
        y, j = x, 0
        for t in range(n + 1):
            if (y << t) * 3**m > (3**j << n):
                break
            unsigned[t] += 1
            signed[t] += 2 * (x % 2) - 1
            if y % 2:
                y, j = (3 * y + 1) // 2, j + 1
            else:
                y //= 2
    return unsigned, signed


def compare(check, m, b):
    n = m + b
    size = 2**n // 3**m
    unsigned, signed = clocks(n, m)
    if n:
        half, _ = clocks(n - 1, m)
    partial = size % 2
    row = []
    for r, deletion in enumerate(linked(m, b)):
        partial -= deletion
        row.append(partial)
        check.check(
            f'signed dates at {m}, {b}, {r}',
            partial == size % 2 + signed[n] - signed[n - r],
        )
        if r < n:
            lost = unsigned[n - r] - unsigned[n]
            even = half[n - 1 - r] - half[n - 1]
            check.check(
                f'unsigned difference at {m}, {b}, {r}',
                partial == size % 2 - lost + 2 * even,
            )

    # Direct forward test at the full threshold.
    full = 0
    for x in range(1, size + 1):
        y = x
        for _ in range(m):
            y = (3 * y + (y & -y)) // 2
        if y <= 2**b:
            full += 2 * (x % 2) - 1
    check.check(f'full count at {m}, {b}', partial == full)
    return row


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    side = 8 if args.quick else 14
    count = 0
    for m in range(side):
        for b in range(side):
            count += len(compare(check, m, b))
    reversals = [(22, 18, 24, -3, 2), (23, 19, 24, -6, 3), (28, 23, 27, -9, 7)]
    for m, b, r, partial, full in reversals[:1] if args.quick else reversals:
        row = compare(check, m, b)
        count += len(row)
        check.check(f'reversal at {m}, {b}, {r}', (row[r], row[-1]) == (partial, full))
    check.check('number of partial sums', count == (553 if args.quick else 2880))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
