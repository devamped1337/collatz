"""Check the finite rotation inequalities with integer arithmetic.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L15822_inverse_distances_over_all_rotations/evidence/main.py
Uses shared tools, no input files. Quick mode covers balls through
seven letters and all nonempty subsets through five. Full mode goes
through ten and seven respectively. The checks concern finite words
and do not certify the asymptotic bounds for integer cycles.
"""

from itertools import combinations, product
from math import gcd

from tools import Checker, evidence_parser


def costs(bits):
    n = len(bits)
    return [sum(x != bits[(i + s) % n] for i, x in enumerate(bits)) for s in range(n)]


def large(count, radius):
    # Equivalent to count > (1 + sqrt(5)/2) radius.
    return count > radius and 4 * (count - radius) ** 2 > 5 * radius**2


def rounding(bits, distances, shifts, radius):
    n, count = len(bits), len(shifts)
    hits = [sum(bits[(i + s) % n] for s in shifts) for i in range(n)]
    if any(2 * x * (count - x) > count * radius for x in hits):
        return False
    for i, x in enumerate(hits):
        if any(2 * abs(x - hits[(i + s) % n]) > radius for s in shifts):
            return False
    if not large(count, radius):
        return True
    p = gcd(n, *shifts)
    rounded = [int(2 * x > count) for x in hits]
    if p * count > n or any(x != rounded[i % p] for i, x in enumerate(rounded)):
        return False
    errors = {i for i in range(n) if bits[i] != rounded[i]}
    e = len(errors)
    # e <= (count - sqrt(count**2 - 2*count*radius))/2.
    if 2 * e > count or 2 * e * (count - e) > radius * count or e >= radius:
        return False
    for s in shifts:
        overlap = sum((i + s) % n in errors for i in errors)
        if distances[s] != 2 * (e - overlap):
            return False
    k = sum(bits)
    if p == 1 and 2 * k * (n - k) * count > n * n * radius:
        return False
    centered = [0]
    for bit in bits:
        centered.append(centered[-1] + n * bit - k)
    return 4 * (max(centered) - min(centered)) <= n * (p + 4 * e)


def family_checks(n, exhaustive):
    for bits in product((0, 1), repeat=n):
        distances = costs(bits)
        if exhaustive:
            # Each fixed set need only be checked at its smallest
            # admissible positive radius. Larger radii weaken the bounds.
            for j in range(1, n + 1):
                for shifts in combinations(range(n), j):
                    radius = max(1, max(distances[s] for s in shifts))
                    if not rounding(bits, distances, shifts, radius):
                        return False
        else:
            for radius in range(1, n + 1):
                shifts = [i for i, d in enumerate(distances) if d <= radius]
                if not rounding(bits, distances, shifts, radius):
                    return False
    return True


def edit_alignment(bits, s):
    # One minimum-cost alignment of the two linear rotations.
    n = len(bits)
    shifted = bits[s:] + bits[:s]
    row = list(range(n + 1))
    table = [row]
    for i, x in enumerate(bits):
        new = [i + 1]
        for j, y in enumerate(shifted):
            new.append(min(new[-1] + 1, row[j + 1] + 1, row[j] + int(x != y)))
        table.append(new)
        row = new
    cost = row[n]
    if cost > 2 * s:
        return False
    if cost == 2 * s:
        return True
    i = j = n
    positions = []
    while i or j:
        if i and table[i][j] == table[i - 1][j] + 1:
            i -= 1
        elif j and table[i][j] == table[i][j - 1] + 1:
            j -= 1
        else:
            if not i or not j:
                return False
            i, j = i - 1, j - 1
            if bits[i] == shifted[j]:
                if (i - j - s) % n == 0:
                    return False
                positions.append((i, j))
        if abs(i - j) >= s:
            return False
    return len(positions) >= n - cost


def averaging(gaps):
    m, total = len(gaps), sum(gaps)
    for window in (1, 2, m + 1, 3 * m + 2):
        counts = [sum(gaps[(i + j) % m] for j in range(window - 1)) for i in range(m)]
        if sum(counts) != total * (window - 1) or min(counts) * m > total * (
            window - 1
        ):
            return False
    return True


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    for n in range(1, 8 if args.quick else 11):
        checker.check(f'all balls at length {n}', family_checks(n, False))
        if n <= (5 if args.quick else 7):
            checker.check(
                f'distinct shift subsets at length {n}', family_checks(n, True)
            )
        if 2 <= n <= 8:
            checker.check(
                f'edit cost and drift at length {n}',
                all(
                    edit_alignment(bits, s)
                    for bits in product((0, 1), repeat=n)
                    for s in range(1, n // 2 + 1)
                ),
            )
    bits = (1, 1) + (0, 1) * 11
    shifts = list(range(2, 24, 2))
    distances = costs(bits)
    checker.check(
        'one change, nonconstant rounded word, no zero shift',
        large(len(shifts), 2)
        and all(distances[s] == 2 for s in shifts)
        and rounding(bits, distances, shifts, 2),
    )
    block = (0, 0, 0, 1, 1, 1)
    checker.check(
        'repeated shifts would fail',
        large(5, 2)
        and costs(block)[1] == 2
        and min(block.count(c) for c in (0, 1)) > 2,
    )
    checker.check(
        'averaging across seams',
        all(
            averaging(gaps) for m in range(1, 6) for gaps in product(range(3), repeat=m)
        ),
    )
    checker.check('elementary exponent', 2 * 111 - 20 == 202 and 20 + 91 == 111)
    checker.check('endpoint exponent', 2 * 128 - 25 == 231 and 25 + 103 == 128)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
