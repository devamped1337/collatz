"""Check the odd-count reader and the shared-suffix identity at all cuts.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16011_streaming_memory_for_the_odd_count/evidence/main.py
Use exact Python integers and the shared checker. Allow a few seconds.
Check all words of lengths 1 through 10 (6 with --quick), without
drawing conclusions about entropy rates or asymptotic errors.
"""

from collections import defaultdict
from itertools import combinations

from tools import Checker, evidence_parser


def departures(x, n):
    """Encode the first departure in the low bit."""
    word = 0
    for i in range(n):
        word |= (x % 2) << i
        x = (3 * x + 1 if x % 2 else x) // 2
    return word, x


def check_reader(n, check):
    """Compare the residue update with a fresh orbit of each prefix."""
    states = [(0, 0)]
    transitions = 0
    for length in range(1, n + 1):
        modulus = 1 << (n - length)
        extended = []
        for bit in range(2):
            for v, (j, residue) in enumerate(states):
                prefix = v + (bit << (length - 1))
                z = (residue + 3**j * bit) % (2 * modulus)
                site = 3 * (z // 2) + 2 if z % 2 else z // 2
                state = j + z % 2, site % modulus
                word, y = departures(prefix, length)
                count = word.bit_count()
                check.check(f'range {n}, {length}, {prefix}', y < 3**count)
                check.check(
                    f'update {n}, {length}, {prefix}', state == (count, y % modulus)
                )
                extended.append(state)
                transitions += 1
        states = extended
    return transitions


def check_pairs(n, check):
    """Compare distinct prefixes of equal count, including residue collisions."""
    words = [departures(x, n)[0] for x in range(1 << n)]
    check.check(f'permutation {n}', sorted(words) == list(range(1 << n)))
    pairs = disagreements = 0
    for length in range(n + 1):
        width = 1 << length
        groups = defaultdict(list)
        for v in range(width):
            row = [word >> length for word in words[v::width]]
            count = (words[v] % width).bit_count()
            groups[count].append((v, row))
        for group in groups.values():
            for (v, row), (u, other) in combinations(group, 2):
                distance = square = 0
                for p, q in zip(row, other, strict=True):
                    distance += (p ^ q).bit_count()
                    square += (p.bit_count() - q.bit_count()) ** 2
                check.check(
                    f'common suffix {n}, {length}, {v}, {u}', square == distance
                )
                pairs += 1
                disagreements += distance
    return pairs, disagreements


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    maximum = 6 if args.quick else 10
    transitions = pairs = disagreements = 0
    for n in range(1, maximum + 1):
        transitions += check_reader(n, check)
        count, distance = check_pairs(n, check)
        pairs += count
        disagreements += distance
    print(
        'Maximum length, transitions, pairs, disagreements',
        maximum,
        transitions,
        pairs,
        disagreements,
    )
    check.check('nonzero distance', disagreements > 0)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
