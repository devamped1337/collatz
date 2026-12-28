"""Check the frequency division and the two delayed rows on small words.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15782_two_observations_after_shared_bits/evidence/main.py
from the repository root with Python and the shared tools.
The checks use integer arithmetic and take about one second.
They test finite identities, not asymptotic estimates.
"""

from __future__ import annotations

from itertools import pairwise

from tools import Checker, evidence_parser


def run(x: int, length: int) -> tuple[int, int]:
    """Return the final site and the number of odd departures."""
    count = 0
    for _ in range(length):
        if x % 2:
            count += 1
            x = 3 * x + 1
        x //= 2
    return x, count


def first_digits(checker: Checker, n: int) -> dict[int, int]:
    """Compute centered numerators directly by modular reduction."""
    period = 1 << n
    half = period // 2
    powers = [pow(4 * pow(3, -1, period), p, period) for p in range(n // 2 + 1)]
    first = {}
    bounded = True
    exact = True
    for r in range(-half, half):
        if not r:
            continue
        values = [(r * a + half) % period - half for a in powers]
        for p, (x, y) in enumerate(pairwise(values)):
            digit = 4 * x - 3 * y
            bounded &= digit % period == 0 and abs(digit) <= 3 * period
            if digit and r not in first:
                first[r] = p
                exact &= x * 3**p == r * 4**p and r % 3**p == 0
    checker.check('first digit for every nonzero frequency', len(first) == period - 1)
    checker.check('integral digits of modulus at most three', bounded)
    checker.check('ordinary divisibility up to the first digit', exact)
    return first


def suffix(checker: Checker, n: int, first: dict[int, int]) -> None:
    """Read the same two counts on each side of the suffix permutation."""
    s = 4
    size = 1 << (n - s)
    phases = 0
    signs = set()
    injective = True
    records = True
    characters = True
    for rows in (((0, 5), (1, -7)), ((1, -3), (0, 4))):
        for v in range(1 << s, 2 << s):
            starts = [3**e * v + a for e, a in rows]
            prefix = [run(x, s) for x in starts]
            counts = [j + e for (_, j), (e, _) in zip(prefix, rows, strict=True)]
            if abs(counts[0] - counts[1]) > 2:
                continue
            p = min(counts)
            frequencies = {
                r: r // 3**p
                for r, j in first.items()
                if j >= p and 2 * abs(r) < size * 3**p
            }
            injective &= len({f % size for f in frequencies.values()}) == len(frequencies)
            for u in range(size):
                shifted = 3**p * u % size
                for row, (x, (y, j)) in enumerate(zip(starts, prefix, strict=True)):
                    original = x + 3 ** rows[row][0] * (u << s)
                    short = y + 3 ** (counts[row] - p) * shifted
                    records &= run(original, s)[1] == j
                    records &= run(original, n)[1] == j + run(short, n - s)[1]
                for r, f in frequencies.items():
                    characters &= (r * u - f * shifted) % size == 0
                    if p > 0:
                        signs.add(r > 0)
                        phases += 1
    checker.check('earlier and later counts for both rows', records)
    checker.check('phases after division on both signs', characters and len(signs) == 2)
    checker.check('distinct reduced frequencies on every prefix', injective)
    print(f'{phases} phase comparisons with positive division exponent')


def delayed(checker: Checker, n: int, m: int) -> None:
    """Vary the unread quotient over a complete period for both rows."""
    period = 1 << n
    size = 1 << m
    slopes = True
    lifts = True
    outcomes = set()
    tests = 0
    for e, offset in ((0, 0), (1, -17), (2, 13)):
        for low in range(period):
            for u in (0, 3, 11):
                previous = None
                for h in range(size):
                    v = (h + 1) * period + low
                    numerator = 3**e * (8 * v + 5 + offset)
                    actual, count = run(numerator // 8, n)
                    new = 3**count * (numerator + 8 * 3**e * u) // (8 * period)
                    if previous is not None:
                        a, b, c = previous
                        slopes &= (actual - a, new - b, count - c) == (
                            3 ** (e + count), 3 ** (e + count), 0
                        )
                    previous = actual, new, count
                    shift = new - actual
                    residue = actual % size + (1 + abs(shift)) * size
                    agree = run(actual, m) == run(new, m)
                    lifts &= agree == (run(residue, m) == run(residue + shift, m))
                    if shift:
                        outcomes.add(agree)
                    tests += 1
    checker.check('equal slopes for the true and shifted sites', slopes)
    checker.check('agreement depends only on low bits and displacement', lifts)
    checker.check('both outcomes at nonzero displacement', outcomes == {False, True})
    print(f'{tests} delayed comparisons')


def main() -> int:
    """Exercise both cuts and show why an interval can be skipped."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    checker.check(
        'final agreement can hide an earlier count difference',
        run(4, 4) == run(5, 4) and run(4, 2)[1] != run(5, 2)[1],
    )
    n = 8 if args.quick else 10
    suffix(checker, n, first_digits(checker, n))
    delayed(checker, 4 if args.quick else 6, 3 if args.quick else 5)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
