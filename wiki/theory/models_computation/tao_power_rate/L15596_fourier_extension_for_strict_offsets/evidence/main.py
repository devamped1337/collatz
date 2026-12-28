"""Test strict splits, binary characters and column deletion with integers.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15596_fourier_extension_for_strict_offsets/evidence/main.py
from the repository root. Only Python and repository tools are needed.
Quick mode uses one strict row and eight bits. Full mode adds two rows
and uses fourteen bits. Both take a few seconds at most. These examples
check finite identities and do not prove any limiting or norm estimate.
"""

from __future__ import annotations

from itertools import combinations
from math import comb

from tools import Checker, evidence_parser


def advance(x: int, steps: int) -> tuple[int, int]:
    """Return the state and the number of odd departures."""
    count = 0
    for _ in range(steps):
        if x % 2:
            count += 1
            x = 3 * x + 1
        x //= 2
    return x, count


def strict(z: int, steps: int) -> list[tuple[int, int]]:
    """Find strict visits by taking inverse steps from the target."""
    sites = [(z, 0)]
    for i in range(1, steps + 1):
        row = []
        for y, h in sites:
            row.append((2 * y, h))
            if y % 3 == 2:
                x = (2 * y - 1) // 3
                if x**16 > 2**i * z**16:
                    row.append((x, h + 1))
        sites = row
    return sites


def split(checker: Checker, length: int, m: int, expected: int) -> None:
    """Reconstruct central starts from shorter rows and their congruences."""
    z = 65
    h = length // 2
    direct = []
    for x in range(1, z * 2**length // 3**h + 1):
        sites = [x]
        for _ in range(length):
            sites.append(advance(sites[-1], 1)[0])
        if sites[-1] != z or sum(y % 2 for y in sites[:-1]) != h:
            continue
        if all(y**16 > 2 ** (length - i) * z**16 for i, y in enumerate(sites[:-1])):
            direct.append(x)

    shorter = strict(z, length - m)
    lifted = []
    offsets = []
    phases = []
    d = m // 2
    for r in range(1, 2**m + 1):
        v, q = advance(r, m)
        correction = 2**m * v - 3**q * r
        for y, j in shorter:
            if j + q != h or (y - v) % 3**q:
                continue
            x = r + 2**m * ((y - v) // 3**q)
            lifted.append(x)
            u = z * 2**length - 3**h * x
            old = z * 2 ** (length - m) - 3**j * y
            offsets.append(u - 2**m * old == 3**j * correction)
            phases.append((u - z * 2**length + 3**h * r) % (2**d * 3**h) == 0)

    checker.check(
        f'length {length} starts', len(direct) == expected and sorted(lifted) == direct
    )
    checker.check(f'length {length} shifted offsets', all(offsets))
    checker.check(f'length {length} center phases', all(phases))


def binomial(n: int, q: int) -> int:
    """Count tails, including impossible residual counts."""
    return comb(n, q) if 0 <= q <= n else 0


def characters(checker: Checker, m: int) -> None:
    """Group all starts first by count and then by character conductor."""
    d = m // 2
    words = [(x, advance(x, m)[1]) for x in range(1, 2**m + 1)]
    energy = [comb(m, q) ** 2 for q in range(m + 1)]
    for k in range(1, d + 1):
        half = 2 ** (k - 1)
        counts = [[0] * (2 * half) for _ in range(m + 1)]
        for x, q in words:
            counts[q][x % (2 * half)] += 1
        valid = True
        for r in range(half):
            prefix = advance(r or half, k - 1)[1]
            for q, row in enumerate(counts):
                a = binomial(m - k, q - prefix)
                b = binomial(m - k, q - prefix - 1)
                valid &= sorted((row[r], row[r + half])) == sorted((a, b))
                energy[q] += half * (row[r] - row[r + half]) ** 2
        checker.check(f'primitive sign pairs at {k} bits', valid)
    checker.check(
        'all count characters',
        all(
            row[r] == binomial(m - d, q - advance(r or 2**d, d)[1])
            for q, row in enumerate(counts)
            for r in range(2**d)
        ),
    )
    checker.check(
        'Parseval over primitive denominators',
        all(
            energy[q] == 2**d * sum(v * v for v in row) for q, row in enumerate(counts)
        ),
    )


def bases(checker: Checker) -> None:
    """Count inclusion in column bases by integer minors in rank three."""
    unit = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    for last, expected in [((-1, -1, -1), [3, 3, 3, 3]), ((-1, -1, 0), [2, 2, 3, 2])]:
        cols = (*unit, last)
        inclusion = [0] * 4
        for ids in combinations(range(4), 3):
            (a, b, c), (d, e, f), (g, h, i) = (cols[j] for j in ids)
            if a * (e * i - f * h) + b * (f * g - d * i) + c * (d * h - e * g):
                for j in ids:
                    inclusion[j] += 1
        checker.check(f'bases with last column {last}', inclusion == expected)


def main() -> int:
    """Run the finite checks for Sections 4, 5 and 8."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    split(checker, 22, 4, 4)
    if not args.quick:
        split(checker, 26, 5, 8)
        split(checker, 32, 6, 12)
    characters(checker, 8 if args.quick else 14)
    bases(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
