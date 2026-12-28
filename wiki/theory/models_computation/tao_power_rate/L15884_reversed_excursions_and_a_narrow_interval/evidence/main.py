"""Check completion counts and trit inversion in L15884 with exact integers.

Run from the root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15884_reversed_excursions_and_a_narrow_interval/evidence/main.py
Uses the standard library and tools. Both modes take a few seconds or less.
Short excursions and widened windows test proof identities, not (3).
"""

from collections import Counter
from itertools import product
from math import comb

from tools import Checker, evidence_parser


def completion_counts(length, check):
    """Count strict words by their prefixes and compare with first passage."""
    counts = Counter()
    for word in product((0, 1), repeat=length):
        height = 0
        for bit in word[:-1]:
            height += 2 * bit - 1
            if height <= 0:
                break
        else:
            if height == 1 and word[-1] == 0:
                for size in range(1, length):
                    counts[word[:size]] += 1
    half = length // 2
    check.check(
        f'excursions at {length}', half * counts[(1,)] == comb(length - 2, half - 1)
    )
    for prefix, count in counts.items():
        remaining = length - len(prefix)
        height = 2 * sum(prefix) - len(prefix)
        check.check(
            f'completions at {length}, {prefix}',
            remaining * count == height * comb(remaining, (remaining - height) // 2),
        )
    return len(counts)


def numerator(word):
    """Compute the dyadic numerator directly in reverse order."""
    total = 0
    power = 1
    for bit in word:
        total = 2 * total + bit * power
        if bit:
            power *= 3
    return total


def orbit(x, duration):
    """Read departures chronologically and keep the strict final records."""
    bits = []
    height = peak = 0
    for _ in range(duration):
        bit = x % 2
        bits.append(bit)
        peak = max(peak, height)
        height += 2 * bit - 1
        x = (3 * x + 1) // 2 if bit else x // 2
    if height > peak:
        return tuple(reversed(bits)), x
    return None


def windows(duration, free, check):
    """Compare (2) and (5) with omega=min(1,W)/2 and no duration gate."""
    tails = [(word, numerator(word)) for word in product((0, 1), repeat=free)]
    unit = 2**free
    direct = set()
    tested = 0
    for prefix in product((0, 1), repeat=duration):
        if not prefix[-1]:
            continue
        height = 0
        for bit in prefix:
            height += 2 * bit - 1
            if height <= 0:
                break
        else:
            modulus = 3 ** sum(prefix)
            limit = min(2**duration, modulus) * unit
            for word, _ in tails:
                integer, remainder = divmod(numerator(prefix + word), unit << duration)
                if remainder % modulus == 0 and 0 < 2 * remainder <= limit:
                    direct.add((prefix, word, integer))
                tested += 1
    inverse = set()
    for x in range(1, max(value for _, value in tails) // unit + 1, 2):
        result = orbit(x, duration)
        if result is None:
            continue
        prefix, endpoint = result
        modulus = 3 ** sum(prefix)
        limit = min(2**duration, modulus) * unit
        for word, value in tails:
            if 0 < 2 * modulus * (value - x * unit) <= limit:
                inverse.add((prefix, word, endpoint))
    check.check(f'trit and real tests at {duration}', direct == inverse)
    return tested, len(direct)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    length, depth, free = (10, 7, 4) if args.quick else (16, 11, 6)
    prefixes = sum(completion_counts(p, check) for p in range(2, length + 1, 2))
    pairs = hits = 0
    for duration in range(1, depth + 1):
        tested, passed = windows(duration, free, check)
        pairs += tested
        hits += passed
    print('Completable prefixes, window tests, matches', prefixes, pairs, hits)
    expected = (98, 384, 2) if args.quick else (2974, 17600, 11)
    check.check('window and prefix coverage', (prefixes, pairs, hits) == expected)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
