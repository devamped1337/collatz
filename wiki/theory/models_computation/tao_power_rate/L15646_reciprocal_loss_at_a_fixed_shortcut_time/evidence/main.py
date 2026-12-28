"""Check finite reciprocal losses, the trit split, and the two row formulas.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15646_reciprocal_loss_at_a_fixed_shortcut_time/evidence/main.py
Full mode uses times 0 to 10 and odd endpoints 1 to 63, and bounds the
loss at time 39. Quick mode uses times 0 to 7 and odd endpoints 1 to 21,
omitting time 39. Expect a few seconds or less. Only integers and exact
rationals are used. No escape, infinite sum identity, or limit is tested.
"""

from collections import Counter
from fractions import Fraction as Q
from math import comb

from tools import Checker, evidence_parser


def direct(n, last, check):
    """Multiply the odd correction factors on every possible forward path."""
    rows = Counter()
    masked = Counter()
    losses = Counter()
    for x in range(1, (last << n) + 1):
        y, j = x, 0
        numerator, denominator = 1, x
        for _ in range(n):
            if y % 2:
                numerator *= 3 * y
                denominator *= 3 * y + 1
                j += 1
                y = 3 * y + 1
            y //= 2
        if y <= last and y % 2:
            rows[y, j] += 3**j
            masked[y, j + 1] += (3 * (x % 3 == 2) - 1) * 3**j
            before = Q(numerator, denominator)
            after = Q(numerator * 3 * y, denominator * (3 * y + 1))
            losses[y, j] += before - after
    for (y, j), value in rows.items():
        check.check(
            f'loss at {n}, {y}, {j}',
            losses[y, j] == Q(value, (1 << n) * y * (3 * y + 1)),
        )
    return rows, masked


def gaps(n, last):
    """Enumerate all reversed gap totals through n by their partial sums."""
    rows = Counter()
    for mask in range(1 << n):
        j, carry = 0, 0
        for h in range(1, n + 1):
            if (mask >> (h - 1)) % 2:
                carry += 3**j * 2 ** (n - h)
                j += 1
        modulus = 3**j
        for y in range(1, last + 1, 2):
            if ((y << n) - carry) % modulus == 0:
                rows[y, j] += modulus
    return rows


def finite_rows(depth, last, check):
    """Use integers throughout the row tests by multiplying by 2**n."""
    previous = Counter({(y, 0): 1 for y in range(1, last + 1, 2)})
    last_row = Counter()
    sources = []
    entries = histories = 0
    for n in range(depth + 1):
        row, masked = direct(n, last, check)
        check.check(f'reversed gaps at {n}', row == gaps(n, last))
        sources.append(previous)
        for y in range(1, last + 1, 2):
            for j in range(n + 1):
                value = row[y, j]
                reconstructed = sum(
                    comb(n - i, a) * source[y, j - a]
                    for i, source in enumerate(sources)
                    for a in range(min(n - i, j) + 1)
                )
                check.check(f'binomial sum at {n}, {y}, {j}', reconstructed == value)
                if n:
                    delta = value - last_row[y, j] - last_row[y, j - 1]
                    check.check(f'first trit at {n}, {y}, {j}', delta == previous[y, j])
                entries += 1
                histories += value // 3**j
        previous = masked
        last_row = row
    return entries, histories


def partial_loss():
    """Compute the odd-site sum at time 39 through 1280 by two inverse blocks."""
    powers = [3**j for j in range(17)]
    classes = [Counter() for _ in powers]
    for x in range(1, 2**16 + 1):
        y, j = x, 0
        for _ in range(16):
            if y % 2:
                y = 3 * y + 1
                j += 1
            y //= 2
        classes[j][y % powers[j]] += powers[j]

    def weight(n, y):
        if n == 16:
            return sum(
                layer.get(y % modulus, 0)
                for layer, modulus in zip(classes, powers, strict=True)
            )
        value = weight(n - 1, 2 * y)
        if y % 3 == 2:
            value += 3 * weight(n - 1, (2 * y - 1) // 3)
        return value

    return sum(Q(weight(39, y), (1 << 39) * y * (3 * y + 1)) for y in range(1, 1281, 2))


def main():
    """Check the row grid and, in full mode, the upper bound at time 39."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    depth, last = (7, 21) if args.quick else (10, 63)
    counts = finite_rows(depth, last, check)
    print('Row entries and paths counted with multiplicity', counts)
    check.check('complete grid', counts == ((396, 282) if args.quick else (2112, 2043)))
    if not args.quick:
        total = partial_loss()
        print('Time 39 partial loss in whole millionths', total * 10**6 // 1)
        check.check('finite lower bound', total > Q(114262, 10**6))
        check.check('finite upper bound', total < Q(114263, 10**6))
        check.check('upper bound with tail', total + Q(38, 3 * 1280) < Q(1, 8))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
