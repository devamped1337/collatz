"""Check mechanical minors, rotation returns, and ordinary gap witnesses.

Run uv run --no-sync python wiki/theory/g2_divergence/L15352_mechanical_gap_minors/evidence/main.py
from the repository root. Both modes use Python integers and fractions.
Full mode scans odd starts 3 through 999999 in a few seconds. With
--quick the scan ends at 9999. The finite tests do not prove the
infinite exclusions or the general witness bound.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd

from tools import Checker, evidence_parser

# Successive strict records from the working note, in increasing start order.
RECORDS = (
    (3, 2),
    (7, 4),
    (9, 5),
    (27, 8),
    (91, 10),
    (495, 11),
    (667, 12),
    (871, 16),
    (11623, 18),
    (28287, 20),
    (77671, 21),
    (149743, 22),
    (419839, 23),
    (559785, 24),
)


def check_minors(checker: Checker) -> None:
    """Compare the permutation expansion with the least assignment cost."""
    count = nonzero = 0
    for n in range(1, 5):
        assignments = []
        for perm in permutations(range(n)):
            inversions = sum(perm[i] > perm[j] for i, j in combinations(range(n), 2))
            assignments.append((perm, (-1) ** inversions))
        indices = list(combinations(range(5), n))
        for a, b in ((1, 1), (3, 2), (2, 4)):
            for r in range(1, 7):
                for p, t in product(range(r), repeat=2):
                    e = [(a - 1) * i + b * ((i * p + t) // r) for i in range(9)]
                    for rows, cols in product(indices, repeat=2):
                        terms = [
                            (sum(e[i + cols[j]] for i, j in zip(rows, perm)), sign)
                            for perm, sign in assignments
                        ]
                        det = sum(sign << cost for cost, sign in terms)
                        least = min(terms)[0]
                        if det and abs(det) != ((2**b - 1) ** (n - 1) << least):
                            checker.check(f'minor {e} {rows} {cols}', False)
                            return
                        count += 1
                        nonzero += bool(det)
    checker.check(
        'arbitrary minors, including singular cases', (count, nonzero) == (68250, 21657)
    )


def check_converse(checker: Checker) -> None:
    """Compare literal determinants to the allowable interval of slopes."""
    valid = 0
    for length in range(1, 8):
        for word in product(range(3), repeat=length):
            e = [0]
            for digit in word:
                e.append(e[-1] + digit)
            h = [1 << x for x in e]
            unit = True
            low, high = Fraction(-1), Fraction(3)
            for w in range(1, length + 1):
                starts = range(length + 1 - w)
                sums = [e[i + w] - e[i] for i in starts]
                low = max(low, Fraction(max(sums) - 1, w))
                high = min(high, Fraction(min(sums) + 1, w))
                for i, j in combinations(starts, 2):
                    d = abs(h[i] * h[j + w] - h[j] * h[i + w])
                    if d & (d - 1):
                        unit = False
            if unit != (low < high):
                checker.check(f'slope interval {word}', False)
                return
            if unit:
                valid += 1
                slope = (high + low) / 2
                phase = max(x - i * slope for i, x in enumerate(e))
                if any((phase + i * slope) // 1 != x for i, x in enumerate(e)):
                    checker.check(f'floor representation {word}', False)
                    return
    checker.check('finite mechanical representations', valid == 277)


def check_spacing(checker: Checker) -> None:
    """Test the signed displacement exclusions on exact rational grids."""
    c = Fraction(45, 34)
    bound = Fraction(77, 25)
    checker.check('growth margin', 5**34 < 2**79)
    checker.check('return margins', c * (1 + c) < bound and (c - 1) * bound < 1)
    checker.check(
        'last partial quotient', bound - 1 < 2 + 1 / bound and c < 1 + 1 / (bound - 1)
    )
    pairs = 0
    for r in range(3, 65):
        for p in range(1, r):
            if gcd(p, r) != 1:
                continue
            u, v, a, b = 1, r // p, p, r % p
            sign = 1
            while b:
                for h in range(1, u + v):
                    residue = (sign * h * p) % r
                    if (
                        residue < a
                        or residue > r - b
                        or (h < v and residue > r - a - b)
                        or (h < u and residue < a + b)
                    ):
                        checker.check(f'spacing {p}/{r} at {u}, {v}, {h}', False)
                        return
                pairs += 1
                u, v = v, (a // b) * v + u
                a, b, sign = b, a % b, -sign
    checker.check(f'{pairs} consecutive denominator pairs', pairs > 0)


def first_failure(x: int, limit: int) -> int:
    """Track the smallest and largest sums for each available width."""
    start = x
    e = [0]
    low = [0]
    high = [0]
    for n in range(1, limit + 1):
        z = 3 * x + 1
        gap = (z & -z).bit_length() - 1
        x = z >> gap
        e.append(e[-1] + gap - 1)
        low.append(e[n])
        high.append(e[n])
        for w in range(1, n):
            value = e[n] - e[n - w]
            if value < low[w]:
                low[w] = value
            elif value > high[w]:
                high[w] = value
            if high[w] - low[w] >= 2:
                return n
    raise ArithmeticError(f'missing witness at {start}')


def check_starts(checker: Checker, stop: int) -> None:
    """Find the first offending length and verify the bound at each start."""
    records = []
    largest = 0
    for x in range(3, stop, 2):
        length = first_failure(x, 97)
        # At the largest insufficient m the hypothesis must fail.
        m = length // 2 - 1
        if m >= 1 and 4 ** (m + 1) >= (x + 1) * 3 ** (m + 1):
            checker.check(f'cutoff at {x}', False)
            return
        if length > largest:
            largest = length
            records.append((x, length))
    checker.check(
        f'records on odd starts above 1 below {stop}',
        records == [row for row in RECORDS if row[0] < stop],
    )
    checker.check('common cutoff of 97 gaps', 4**49 >= 10**6 * 3**49)


def main() -> int:
    """Use the same grids and reduce only the ordinary scan in quick mode."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    check_minors(checker)
    check_converse(checker)
    check_spacing(checker)
    check_starts(checker, 10000 if args.quick else 1000000)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
