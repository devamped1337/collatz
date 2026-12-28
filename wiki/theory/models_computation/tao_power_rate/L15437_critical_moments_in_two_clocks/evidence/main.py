"""Check critical decompositions of the fair projections and both rows.

Run from the repository root with uv run --no-sync python and this file.
Quick mode uses smaller depths. Each run takes a few seconds or less.
These exact tests do not estimate the asymptotic coefficient.
"""

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser

THETA = Fraction(3, 4)


def projections(depth, check):
    """Sum a complete period of geometric gaps before testing the bit split."""
    prev = [1]
    den = 1
    moment = Fraction(1)
    for n in range(1, depth + 1):
        modulus = 3**n
        period = 2 * 3 ** (n - 1)
        scale = 2**period - 1
        row = [0] * modulus
        for gap in range(1, period + 1):
            for y in range(modulus):
                v, rem = divmod((y << gap) - 1, 3)
                if not rem:
                    row[y] += 3 * prev[v % len(prev)] << (period - gap)
        den *= scale
        check.check(f'projection {n} mass', sum(row) == modulus * den)
        cross = 0
        for y, val in enumerate(row):
            left = row[(2 * y) % modulus]
            right = 3 * scale * prev[(2 * y - 1) // 3 % len(prev)] if y % 3 == 2 else 0
            if left + right != 2 * val:
                check.check('projection branches', False, str((n, y)))
                return
            cross += 2 * left * right
        total = Fraction(sum(val**2 for val in row), modulus * den**2)
        check.check(
            f'projection {n} cross term',
            THETA * (total - moment) == Fraction(cross, 4 * modulus * den**2),
        )
        moment = total
        prev = row


def words(k, clock):
    """Enumerate prefixes by length, keeping the exact affine numerator."""
    for h in range(k + 1):
        for word in product((0, 1), repeat=h):
            cost = h + clock * sum(word)
            if cost <= k:
                ones = [j for j, bit in enumerate(word, start=1) if bit]
                num = sum(3**i << (h - j) for i, j in enumerate(ones))
                yield h, cost, num, 3 ** len(ones)


def hits(h, num, power, size):
    """Return each compatible residue and its inverse image."""
    first = num * pow(2, -h, power) % power
    for y in range(first, size, power):
        yield y, ((y << h) - num) // power


def rows(depth, clock, check):
    """Use the signed source with values -1,1,3 on the three trits."""
    values = []
    terms = []
    masses = []
    impulse = []
    for k in range(depth + 1):
        size = 3 ** (k + 1)
        row = [0] * size
        # Scale the full row by 2^k and every power term by 4^k.
        for h, cost, num, power in words(k, clock):
            if cost != k:
                continue
            for y, v in hits(h, num, power, size):
                row[y] += (power << (k - h)) * (2 * (v % 3) - 1)
        term = []
        for y, val in enumerate(row):
            if k == 0:
                term.append(val**2)
                continue
            prev = values[k - 1]
            left = prev[(2 * y) % len(prev)]
            right = 0
            if y % 3 == 2 and k > clock:
                prev = values[k - 1 - clock]
                right = (3 << clock) * prev[(2 * y - 1) // 3 % len(prev)]
            if left + right != val:
                check.check('row branches', False, str((k, clock, y)))
                return
            term.append(2 * left * right)
        values.append(row)
        terms.append(term)
        masses.append(Fraction(sum(term), 4**k * size))
        impulse.append((1 - (-THETA) ** (k + 1)) / (1 + THETA) if clock else 1)
        total = Fraction(sum(val**2 for val in row), 4**k * size)
        estimate = sum(impulse[k - j] * masses[j] for j in range(k + 1))
        check.check(f'clock {clock} level {k} recurrence', total == estimate)

        # Retain the root in every prefix and terminal contribution.
        expanded = [0] * size
        for h, cost, num, power in words(k, clock):
            residual = terms[k - cost]
            factor = power**2 * 4 ** (cost - h)
            for y, v in hits(h, num, power, size):
                expanded[y] += factor * residual[v % len(residual)]
        check.check(
            f'clock {clock} level {k} prefix identity', expanded == [v**2 for v in row]
        )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    projections(3 if args.quick else 5, check)
    for clock in (0, 1):
        rows(4 if args.quick else 6, clock, check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
