"""Check the rational-center change of variables with exact integers.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15522_balanced_sine_sums_at_rational_centers/evidence/main.py
Use --quick for smaller ranges. Both modes take a few seconds or less with
the repository tools. The checks cover the finite representative sets,
prefixes, cycle at seven, and label counts. They do not test the limits.
"""

from __future__ import annotations

from collections import defaultdict
from itertools import combinations
from math import comb, gcd

from tools import Checker, evidence_parser


def orbit(d, x, n):
    """Compute the odd positions and terminal site by direct iteration."""
    positions = []
    for j in range(n):
        if x % 2:
            positions.append(j)
            x = 3 * x + d
        x //= 2
    return tuple(positions), x


def carry(positions):
    """Numerator of the affine offset for the specified odd positions."""
    value = 0
    for j in positions:
        value = 3 * value + 2**j
    return value


def centered_starts(k):
    """Compute all balanced residues by the inverse word formula."""
    size = 2 ** (2 * k)
    factor = -pow(3, -k, size)
    return {factor * carry(bits) % size for bits in combinations(range(2 * k), k)}


def check_centers(q, k, i, h, starts):
    """Compare the two descriptions of x before the cutoff is changed."""
    trits = 3**h
    d = trits * q
    m = 2 * k - i
    period = q * 2**i
    span = d * 2 ** (2 * k)
    rows = defaultdict(set)
    for x in range(1 - span // 2, 1 + span // 2):
        bits, z = orbit(d, x, m)
        last = k - len(bits)
        if 0 <= last <= i:
            y, remainder = divmod(z, trits)
            if remainder:
                return False, 0
            rows[x % trits, last, y % period].add(x)

    centers = 0
    denominator = d * 2**i
    for a in range(denominator):
        if gcd(a, denominator if h else q) != 1:
            continue
        shift = a * 2**m
        expected = {(s * d - shift) % span for s in starts}
        expected = {x if x <= span // 2 else x - span for x in expected}
        if 0 in expected or len(expected) != comb(2 * k, k):
            return False, a
        actual = set()
        for last in range(i + 1):
            hits = 0
            for y in range(period):
                u, remainder = divmod(y + a * 3 ** (k - h - last), q)
                if remainder == 0 and len(orbit(1, u, i)[0]) == last:
                    hits += 1
                    actual.update(rows.get((-shift % trits, last, y), ()))
            if hits != comb(i, last):
                return False, a
        if actual != expected:
            return False, a
        centers += 1
    return True, centers


def prefixes(q, depth):
    """Check the parametrization at the h-th odd departure and its continuation."""
    count = 0
    for h in range(1, 4):
        d = 3**h * q
        for t in range(h, depth + 1):
            for earlier in combinations(range(t - 1), h - 1):
                bits = (*earlier, t - 1)
                for y in (-3, -1, 0, 1, 3):
                    x = 2**t * y - q * carry(bits)
                    if orbit(d, x, t) != (bits, 3**h * y):
                        return -1
                    extra, z = orbit(q, y, 3)
                    full = bits + tuple(t + j for j in extra)
                    if orbit(d, x, t + 3) != (full, 3**h * z):
                        return -1
                count += 1
    return count


def grid(i):
    """Enumerate all word labels and compare with the inverse count tests."""
    size = 2**i
    counts = [len(orbit(1, x, i)[0]) for x in range(size)]
    rows = []
    inverse = [pow(3, -j, size) for j in range(i + 1)]
    for y in (1, 2):
        labels = [0] * size
        for j in range(i + 1):
            for bits in combinations(range(i), j):
                labels[(carry(bits) + 3**j * y) % size] += 1
        for v, value in enumerate(labels):
            if value != sum(
                counts[(y - r * v) % size] == j for j, r in enumerate(inverse)
            ):
                return False
        rows.append(labels)
    first, second = rows
    if i == 3 and [a + b for a, b in zip(first, second, strict=True)] != [
        2,
        3,
        2,
        1,
        2,
        1,
        2,
        3,
    ]:
        return False
    difference = sum(abs(a - b) for a, b in zip(first, second, strict=True))
    mismatches = sum(counts[u] != counts[u - 1] for u in range(size))
    return difference <= 2 * mismatches


def main():
    """Check every center and word in each declared range."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    offsets = (1, 7) if args.quick else (1, 5, 7, 25)
    centers = words = total = 0
    for q in offsets:
        for k in range(1, 4 if args.quick else 5):
            starts = centered_starts(k)
            for h in range(k):
                for i in range(k - h):
                    ok, value = check_centers(q, k, i, h, starts)
                    check.check(
                        f'centered rows at q={q}, k={k}, i={i}, h={h}', ok, f'a={value}'
                    )
                    if ok:
                        centers += value
                        words += value * len(starts)
        total += prefixes(q, 6 if args.quick else 9)
    expected = (161, 2604, 82) if args.quick else (2356, 126542, 516)
    coverage = centers, words, total
    check.check(
        'centers, word representatives, and prefixes',
        coverage == expected,
        str(coverage),
    )
    for i in range(1, 9 if args.quick else 14):
        check.check(f'both label counts and their difference at depth {i}', grid(i))

    cycle = (5, 11, 20, 10)
    check.check(
        'the balanced lap at seven',
        tuple(orbit(7, x, 1)[1] for x in cycle) == cycle[1:] + cycle[:1]
        and len(orbit(7, 5, 4)[0]) == 2,
    )
    check.check(
        'all eligible minima lead to five, as does a negative start',
        {x for x in range(1, 8) if gcd(x, 42) == 1} == {1, 5}
        and orbit(7, 1, 1)[1] == orbit(7, -1, 3)[1] == 5,
    )
    hits = [sum((y + 3**k) % 7 == 0 for y in cycle) for k in range(6)]
    check.check('the six phases at one seventh', hits == [1, 1, 1, 0, 1, 0], str(hits))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
