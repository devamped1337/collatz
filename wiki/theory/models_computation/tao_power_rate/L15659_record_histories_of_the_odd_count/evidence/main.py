"""Check record lists, gap arithmetic, reflection, and freezing on finite words.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15659_record_histories_of_the_odd_count/evidence/main.py
Both modes use integer arithmetic. They test finite identities only.
"""

from collections import Counter
from functools import cache
from itertools import accumulate, product
from math import comb

from tools import Checker, evidence_parser


@cache
def record(word):
    walk = tuple(accumulate((2 * bit - 1 for bit in word), initial=0))
    high = tuple(accumulate(walk, max))
    low = tuple(accumulate(walk, min))
    counts = tuple(sorted(Counter(walk[:-1]).items()))
    return walk[-1], high, low, counts


@cache
def blocks(word, spacing, phase):
    n = len(word)
    cuts = [0] + [i for i in range(1, n) if (n - i) % spacing == phase] + [n]
    return tuple(record(word[i:j]) for i, j in zip(cuts, cuts[1:]))


def join(left, right):
    a, high, low, first = left
    b, peak, depth, second = right
    counts = Counter(dict(first))
    for level, count in second:
        counts[a + level] += count
    return (
        a + b,
        high + tuple(max(high[-1], a + h) for h in peak[1:]),
        low + tuple(min(low[-1], a + h) for h in depth[1:]),
        tuple(sorted(counts.items())),
    )


def check_lists(check, word):
    """Split at every inner date, including dates inside grid pieces."""
    splits = 0
    for spacing in (3, 5):
        for phase in range(spacing):
            target = blocks(word, spacing, phase)
            for s in range(1, len(word)):
                left = blocks(word[:-s], spacing, (phase - s) % spacing)
                right = blocks(word[-s:], spacing, phase)
                if phase == s % spacing:
                    result = left + right
                else:
                    result = left[:-1] + (join(left[-1], right[0]),) + right[1:]
                check.check(f'cut {word} {spacing} {phase} {s}', result == target)
                splits += 1
    return splits


def numerator(positions, n):
    return sum(3**i << (n - s) for i, s in enumerate(positions))


def check_gaps(check, word, positions):
    """Invert the numerator and check the carry at every proper gap split."""
    p = len(positions)
    if not p:
        return 0
    total = positions[-1]
    value = numerator(positions, total)
    sizes = [total]
    for i in range(p - 1, 0, -1):
        value -= 3**i
        g = (value & -value).bit_length() - 1
        sizes.append(sizes[-1] - g)
        value >>= g
    check.check(f'invert {word}', value == 1 and sizes[::-1] == positions)

    count = 0
    for m in range(1, p):
        s = positions[m - 1]
        other = [t - s for t in positions[m:]]
        for h in (p + 1, p + 2):
            modulus = 3**h
            top = 3 ** (h - 1)
            unit = pow(2, -s, modulus)
            full = numerator(positions, total) * pow(2, -total, modulus) % modulus
            right = numerator(positions[:m], s) * unit % modulus
            left = numerator(other, total - s) * pow(2, s - total, modulus)
            left %= 3 ** (h - m)
            rd, rlow = divmod(right, top)
            ld, llow = divmod(left, 3 ** (h - m - 1))
            carry = (rlow + unit * 3**m * llow) // top
            digit = (carry + rd + unit * ld) % 3
            check.check(f'carry {word} {m} {h}', digit == full // top)
            count += 1
    return count


def predicted(word, positions, limit):
    """Generate the integer endpoints from the interval and input trit."""
    n, p = len(word), len(positions)
    q = numerator(positions, n)
    lower = (q >> n) + 1
    upper = (q + 3**p * limit) >> n
    modulus = 3 ** (p + 1)
    for c in range(3):
        residue = (q + 3**p * c) * pow(2, -n, modulus)
        first = lower + (residue - lower) % modulus
        for y in range(first, upper + 1, modulus):
            yield word, c, y


def observed(x, n):
    c = x % 3
    bits = []
    for _ in range(n):
        bits.append(x % 2)
        x = (3 * x + 1 if x % 2 else x) // 2
    return tuple(bits), c, x


def check_paths(check, n, law, pairs):
    """Count paths below each barrier and freeze histories at all dates."""
    cases = 0
    for u in range(-n, n + 1, 2):
        mass = 0
        for h in range(max(0, u), n + 1):
            mass += pairs[u, h]
            expected = comb(n, (n + u) // 2) - comb(n, (n + 2 * h + 2 - u) // 2)
            check.check(f'reflect {n} {u} {h}', mass == expected)
            cases += 1
    for k in range(n + 1):
        frozen = Counter()
        late = 0
        for path, count in law.items():
            frozen[path[: k + 1] + (path[k],) * (n - k)] += count
            if path[-1] > path[k]:
                late += count
        norm = sum(
            abs(law[path] - frozen[path]) for path in law.keys() | frozen.keys()
        )
        check.check(f'freeze {n} {k}', norm == 2 * late)
    return cases


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    depth = 6 if args.quick else 9
    words = splits = carries = starts = barriers = freezes = 0
    for n in range(1, depth + 1):
        limit = 3 * 2**n + 5
        law = Counter()
        pairs = Counter()
        expected = Counter()
        for word in product((0, 1), repeat=n):
            words += 1
            endpoint, high, _, _ = record(word)
            law[high] += 1
            pairs[endpoint, high[-1]] += 1
            splits += check_lists(check, word)
            positions = [i for i, bit in enumerate(reversed(word), 1) if bit]
            carries += check_gaps(check, word, positions)
            expected.update(predicted(word, positions, limit))

        actual = Counter(observed(x, n) for x in range(1, limit + 1))
        check.check(f'endpoint progressions at {n}', expected == actual)
        starts += limit
        barriers += check_paths(check, n, law, pairs)
        freezes += n + 1

    totals = words, splits, carries, starts, barriers, freezes
    print('Words, splits, carries, starts, barriers, freezes', totals)
    target = (
        (126, 4128, 402, 408, 105, 27)
        if args.quick
        else (1022, 57376, 6168, 3111, 289, 54)
    )
    check.check('complete ranges', totals == target)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
