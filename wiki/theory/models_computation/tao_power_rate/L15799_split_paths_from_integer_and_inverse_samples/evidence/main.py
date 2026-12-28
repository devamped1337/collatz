"""Compare terminal integrality with adjusted ranks on every inverse word.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15799_split_paths_from_integer_and_inverse_samples/evidence/main.py
from the repository root with Python and the shared tools. Full mode uses
eight steps, --quick uses six. Exact rational and integer runs take a few
seconds. These tests check the finite comparisons only.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction

from tools import Checker, evidence_parser


def inverse(v: Fraction, word: int, n: int) -> Fraction:
    """Start at the prescribed root and invert the low-bit-first parity list."""
    for j in reversed(range(n)):
        v = (2 * v - 1) / 3 if word >> j & 1 else 2 * v
    return v


def rational_site(x: Fraction, n: int) -> Fraction:
    """Advance using reduced numerators without tracking a denominator exponent."""
    for _ in range(n):
        x = (3 * x + 1) / 2 if x.numerator % 2 else x / 2
    return x


def path(x: int, n: int, count: int = 0) -> list[tuple[int, int]]:
    """Record the integer sites and adjusted odd counts."""
    sites = [(x, count)]
    for _ in range(n):
        odd = x % 2
        count += odd
        x = (3 * x + 1) // 2 if odd else x // 2
        sites.append((x, count))
    return sites


def readings(x: int, n: int) -> dict[tuple[int, int, int], tuple[int, int]]:
    """Return the terminal pair for each parent and all probes."""
    rows = path(x, n), path(x + 1, n)
    result = {(s, 0, -1): row[-1] for s, row in enumerate(rows)}
    for j in range(n + 1):
        (y, p), (_, q) = rows[0][j], rows[1][j]
        if j < n:
            for s, row in enumerate(rows):
                site, count = row[j]
                result[s, j, 0] = path(site + 1, n - j, count)[-1]
        for k in range(1, q - p + 1):
            result[0, j, k] = path(3**k * y, n - j, p + k)[-1]
    return result


def verify_word(n: int, word: int, z: int, stats: Counter[str]) -> None:
    """Test the same probes by forward iteration on a rational and two lifts."""
    steps = 2 if z % 3 == 2 else 1
    v = Fraction((z << steps) - 1, 3)
    u = inverse(v, word, n)
    if v.denominator != 3 or rational_site(v, steps) != z:
        raise ArithmeticError(f'wrong root for {z}')
    if u.denominator != 3 ** (word.bit_count() + 1) or rational_site(u, n) != v:
        raise ArithmeticError(f'wrong inverse for {(z, word)}')
    period = 1 << n
    x = period + (u.numerator * pow(u.denominator, -1, period)) % period
    bits = sum((site % 2) << j for j, (site, _) in enumerate(path(x, n)[:-1]))
    if bits != word:
        raise ArithmeticError(f'wrong parity for {(z, word)}')
    first = readings(x, n)
    second = readings(x + period, n)
    if first.keys() != second.keys():
        raise ArithmeticError(f'probe range changed for {(z, word)}')
    stats['words'] += 1
    p = first[0, 0, -1][1]
    d = first[1, 0, -1][1] - p
    if u > 0 and d > 0:
        stats['retained'] += 1
        stats[f'root {steps}'] += 1
    for key, (site, count) in first.items():
        s, j, k = key
        if second[key] != (site + 3**count, count):
            raise ArithmeticError(f'wrong quotient slope for {(word, key)}')
        parent = (s, 0, -1)
        if (first[key] == first[parent]) != (second[key] == second[parent]):
            raise ArithmeticError(f'counted agreement changed for {(word, key)}')
        probe = rational_site(u + s, j)
        if k == 0:
            probe += 1
        elif k > 0:
            probe *= 3**k
        endpoint = rational_site(probe, n - j)
        rank = count - p
        if (endpoint.denominator == 1) != (rank >= 1):
            raise ArithmeticError(f'wrong rank for {(z, word, key)}')
        stats['comparisons'] += 1
        if u > 0 and d > 0 and k >= 0:
            stats['power' if k else 'neighbor'] += 1
            stats['interior'] += int(0 < rank < d)
            stats['zero'] += int(rank == 0)
            stats['saturated'] += int(probe.denominator == 1)
            stats['omitted count fails'] += int(count > 0 and rank <= 0)
            stats['omitted power fails'] += int(rank > 0 and rank <= k)


def main() -> int:
    """Exhaust the words at the chosen length for six target integers."""
    args = evidence_parser(__doc__).parse_args()
    n = 6 if args.quick else 8
    stats: Counter[str] = Counter()
    for z in range(1, 7):
        for word in range(1 << n):
            verify_word(n, word, z, stats)
    checker = Checker()
    checker.check('all inverse words', stats['words'] == 6 * 2**n)
    checker.check(
        'both root choices retained', min(stats['root 1'], stats['root 2']) > 0
    )
    checker.check(
        'all retained neighbors', stats['neighbor'] == 2 * n * stats['retained']
    )
    for key in (
        'power',
        'interior',
        'zero',
        'saturated',
        'omitted count fails',
        'omitted power fails',
    ):
        checker.check(key, stats[key] > 0)
    print(dict(stats))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
