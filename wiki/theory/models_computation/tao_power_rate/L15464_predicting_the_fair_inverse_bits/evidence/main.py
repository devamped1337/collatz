"""Test the finite posterior by two enumerations with exact integers.

Run from the repository root with uv run --no-sync python and this file.
The full run takes a few seconds. The quick run uses fewer bits. Neither
run checks a limiting distribution or an entropy asymptotic.
"""

from collections import defaultdict

from tools import Checker, evidence_parser


def rectangles(n):
    """List the images of the unit strip, with both coordinates scaled by 2^n."""
    rows = []
    for bits in range(1 << n):
        offset = 0
        for i in range(n):
            if bits >> i & 1:
                offset = 3 * offset + (1 << i)
        rows.append((bits, 3 ** bits.bit_count(), offset))
    return rows


def track(u, d, n, a, b, v):
    """Follow the translated label for seed (a/b, v), clearing 3^n."""
    den = 3**n
    if d >= 0:
        x = (3**d * u - (3**d * a // b)) * den
    else:
        x = (u + (-v) % (3 ** (-d))) * 3 ** (n + d)
    states = [(d, x)]
    bits = 0
    for i in range(n):
        if x % 2:
            x = 3 * x + den
            d += 1
            bits |= 1 << i
        x //= 2
        states.append((d, x))
    return bits, states


def compare(n, seed, rows):
    """Compare words, counts, and partitions for every possible true word."""
    a, b, v = seed
    tested = set()
    splits = set()
    for u in range(1 << n):
        tracks = {d: track(u, d, n, a, b, v) for d in range(-n, n + 1)}
        bits, states = tracks[0]
        tested.add(bits)
        _, scale, offset = rows[bits]
        real = scale * a + b * offset
        ternary = scale * v + offset
        # Test exact inclusion in every image, with the real right edge excluded.
        words = {
            word
            for word, width, left in rows
            if b * left <= real < b * (left + width) and (ternary - left) % width == 0
        }
        partners = {
            d: word for d, (word, path) in tracks.items() if path[-1] == states[-1]
        }
        if partners != {bits.bit_count() - w.bit_count(): w for w in words}:
            return False, splits
        if len(partners) != len(words):
            return False, splits
        for k in range(n + 1):
            prefix = defaultdict(set)
            classes = defaultdict(set)
            for d, word in partners.items():
                prefix[word >> (n - k)].add(word)
                classes[tracks[d][1][n - k]].add(word)
            groups = set(map(frozenset, classes.values()))
            if groups != set(map(frozenset, prefix.values())):
                return False, splits
            splits.add(tuple(sorted(map(len, classes.values()))))
    return len(tested) == 1 << n, splits


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    seeds = [(0, 1, 0), (1, 3, 4), (13, 17, -1), (22, 23, 47)]
    cases = set()
    for n in range(1, 1 + (8 if args.quick else 10)):
        rows = rectangles(n)
        for seed in seeds:
            ok, splits = compare(n, seed, rows)
            check.check(f'{n} bits, seed {seed}, every suffix length', ok)
            cases.update(splits)
    check.check('multiple partners can share a prefix', (2,) in cases)
    check.check('two compatible words can have different prefixes', (1, 1) in cases)
    check.check('unequal positive posterior masses occur', (1, 2) in cases)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
