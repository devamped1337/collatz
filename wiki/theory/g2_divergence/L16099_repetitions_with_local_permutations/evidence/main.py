"""Check finite cut identities and translations for L16099.

Run from the repository root with
uv run --no-sync python wiki/theory/g2_divergence/L16099_repetitions_with_local_permutations/evidence/main.py
Use Python integers and the repository checker. Both modes take Q=1,3,5.
Full mode compares seven-step signed paths and translations in all ten-bit
words, quick mode four steps and seven bits. Allow a few seconds.
No run verifies the Subspace Theorem, profile argument, or an infinite orbit.
"""

from __future__ import annotations

from itertools import combinations, product

from tools import Checker, evidence_parser


def trajectory(x: int, q: int, length: int) -> list[int]:
    """Generate the actual numerators including the terminal output."""
    sites = [x]
    for _ in range(length):
        x = x // 2 if x % 2 == 0 else (3 * x + q) // 2
        sites.append(x)
    return sites


def offset(word: list[int]) -> int:
    """Compute a branch offset in reverse order, independently of the states."""
    power = 1
    value = 0
    for index in reversed(range(len(word))):
        if word[index]:
            value += power << index
            power *= 3
    return value


def cuts(first: list[int], second: list[int], q: int) -> int:
    """Cut at every return of the odd count difference and test the sums."""
    x = [site % 2 for site in first[:-1]]
    y = [site % 2 for site in second[:-1]]
    weight = sum(x)
    total = 3**weight * (first[0] - second[0])
    start = 0
    intervals = 0
    for end in range(1, len(x) + 1):
        if sum(x[:end]) != sum(y[:end]):
            continue
        if x[start:end] != y[start:end]:
            intervals += 1
            bias = offset(x[start:end]) - offset(y[start:end])
            if abs(bias) >= 3 ** (end - start):
                raise ArithmeticError('block bias exceeds the bound')
            total += (q * bias * 3 ** (weight - sum(x[:end]))) << start
        expected = (3 ** sum(x[end:]) * (first[end] - second[end])) << end
        if total != expected or (not total and end < len(x)):
            raise ArithmeticError(f'cut at {end} for {first}, {second}')
        start = end
    if start != len(x) or (not total and x[-1] == y[-1]):
        raise ArithmeticError('missed the last cut or an impossible final match')
    return intervals


def pairs(q: int, length: int) -> tuple[int, int, int]:
    """Count admissible pairs, common terminals, and the largest block count."""
    half = 1 << (length - 1)
    paths = [trajectory(x, q, length) for x in range(-half, half)]
    count, merges, most = 0, 0, 0
    for first, second in combinations(paths, 2):
        if sum(x % 2 for x in first[:-1]) != sum(x % 2 for x in second[:-1]):
            continue
        if any(first[t] == second[t] for t in range(length)):
            continue
        most = max(most, cuts(first, second, q))
        count += 1
        merges += first[-1] == second[-1]
    return count, merges, most


def trim(length: int) -> int:
    """Test earliest representatives against every earlier-translated interval."""
    covered = 0
    for bits in product('01', repeat=length):
        word = ''.join(bits)
        earlier = []
        representatives = []
        for a in range(length):
            for b in range(a + 1, length + 1):
                if word.find(word[a:b]) < a:
                    earlier.append((a, b))
                else:
                    representatives.append((a, b))
        for start, end in earlier:
            for a, b in representatives:
                mesh = b - a
                if end - start > 2 * mesh:
                    covered += 1
                    if a < end - mesh and b > start + mesh:
                        raise ArithmeticError(f'earlier translation inside {word}')
    return covered


def main() -> int:
    """Check all prescribed pairs and translated interiors."""
    args = evidence_parser(__doc__ or 'Check L16099.').parse_args()
    check = Checker()
    length, width = (4, 7) if args.quick else (7, 10)
    expected = (
        ((25, 2), (19, 3), (26, 2))
        if args.quick
        else ((1582, 21), (1414, 40), (1590, 19))
    )
    for q, target in zip((1, 3, 5), expected, strict=True):
        count, merges, most = pairs(q, length)
        check.check(
            f'cut sums and terminal merges at Q = {q}', (count, merges) == target
        )
        check.check(f'separate blocks at Q = {q}', most == length // 2)
    count = trim(width)
    print(f'{count} nonempty trimmed intervals paired with representatives')
    check.check(
        'translations with nonempty trimmed interiors',
        count == (346 if args.quick else 10176),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
