"""Check the signed first-visit formula and selected binary crossings.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15860_component_masses_from_selected_binary_losses/evidence/main.py
The signed formula uses sites through 31 and dates through 10, or 11 and 7
with --quick. Crossings use even dates through 14 or 10. Both modes need
only integer arithmetic, the standard library, and the repository harness.
Allow a few seconds. No limit or existence of escape is tested.
"""

from collections import Counter
from math import comb

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def first_rows(last, depth):
    """Record each target once per start, keeping the starting trit."""
    counts = Counter()
    signs = Counter()
    for x in range(1, (last << depth) + 1):
        z, j = x, 0
        seen = set()
        for p in range(depth + 1):
            if z in seen:
                break
            if z <= last:
                counts[z, p, j] += 1
                signs[z, p, j] += 3 * (x % 3 == 2) - 1
            seen.add(z)
            j += z % 2
            z = step(z)
    return counts, signs


def binomial(n, j):
    return comb(n, j) if 0 <= j <= n else 0


def check_rows(check, last, depth):
    counts, signs = first_rows(last, depth)
    for y in range(1, last + 1):
        z, k = y, 0
        for period in range(1, depth + 1):
            k += z % 2
            z = step(z)
            if z == y:
                break
        else:
            period = depth + 1

        for p in range(depth + 1):
            for j in range(p + 1):
                # Multiply the first-visit identity by y times 2**p.
                total = comb(p, j)
                if p >= period:
                    total -= 3**k * binomial(p - period, j - k)
                for r in range(p):
                    for i in range(r + 1):
                        total += 3**i * signs[y, r, i] * binomial(p - 1 - r, j - 1 - i)
                check.check(
                    f'first visit at {y}, {p}, {j}', total == 3**j * counts[y, p, j]
                )


def crossings(p):
    """Group the powers crossed by forward paths, with a separate first-visit total."""
    all_visits = Counter()
    first_visits = Counter()
    for x in range(1, (1 << p) + 1):
        z, j = x, 0
        seen = set()
        for _ in range(p):
            seen.add(z)
            j += z % 2
            z = step(z)
        if not (0 <= p - 2 * j and (p - 2 * j) ** 2 <= 2 * p):
            continue
        lo, denominator = z << p, 3**j
        h = lo.bit_length() - denominator.bit_length()
        if denominator << h < lo:
            h += 1
        hi = step(z) << (p + 1)
        if h < p and denominator * 3 ** (z % 2) << h < hi:
            key = z, j, p - h
            all_visits[key] += 1
            if z not in seen:
                first_visits[key] += 1
    return all_visits, first_visits


def inverse_counts(y, p, j):
    """Build inverse paths, marking any earlier visit to the final site."""
    paths = [(y, 0, True)]
    for _ in range(p):
        parents = []
        for z, i, first in paths:
            parents.append((2 * z, i, first and 2 * z != y))
            if z % 3 == 2 and i < j:
                odd = (2 * z - 1) // 3
                parents.append((odd, i + 1, first and odd != y))
        paths = parents
    return sum(i == j for _, i, _ in paths), sum(
        first for _, i, first in paths if i == j
    )


def check_crossings(check, p):
    all_visits, first_visits = crossings(p)
    expected = Counter()
    strict = Counter()
    n = p // 2
    for j in range(n + 1):
        if (n - j) ** 2 > n:
            continue
        power = 3**j
        for m in range(1, power.bit_length()):
            y, remainder = divmod(power, 1 << m)
            if y % 2 and 3 * remainder < 1 << m:
                expected[y, j, m], strict[y, j, m] = inverse_counts(y, p, j)
    check.check(f'all crossings at {p}', all_visits == expected)
    check.check(f'first crossings at {p}', first_visits == strict)
    if p == 10:
        check.check(
            'four visits to one with just one first visit',
            (all_visits[1, 4, 6], first_visits[1, 4, 6]) == (4, 1),
        )
        check.check(
            'four first visits to five off center',
            (all_visits[5, 4, 4], first_visits[5, 4, 4]) == (4, 4),
        )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    last, depth, end = (11, 7, 10) if args.quick else (31, 10, 14)
    print(
        f'First visits through site {last}, date {depth}. Crossings at even dates 2 to {end}.'
    )
    check_rows(check, last, depth)
    for p in range(2, end + 1, 2):
        check_crossings(check, p)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
