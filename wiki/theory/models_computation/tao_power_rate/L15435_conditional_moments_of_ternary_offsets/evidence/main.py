"""Test the finite Fourier lift with exact cyclotomic arithmetic.

Run from the repository root with uv run --no-sync python and this file.
Both modes take a few seconds or less. The quick mode uses fewer label
strings. No limiting entropy or density estimate is checked.
"""

from itertools import combinations, product

from tools import Checker, evidence_parser

LENGTH = 8
P = 2**LENGTH


def alphabet(count):
    """Use words whose first one, if present, is at an odd position."""
    return [
        word
        for word in combinations(range(1, LENGTH + 1), count)
        if not word or word[0] % 2
    ]


def numerator(word, length):
    return sum(3**i << (length - pos) for i, pos in enumerate(word))


def quotients(sets, depth):
    """Enumerate whole prefixes, before restricting to the observed trits."""
    length = LENGTH * len(sets)
    modulus = 3**depth
    rows = [[] for _ in range(modulus)]
    reference = None
    for words in product(*sets):
        positions = [LENGTH * i + pos for i, word in enumerate(words) for pos in word]
        value = numerator(positions, length)
        if reference is None:
            reference = value
        digit, remainder = divmod(value - reference, 3)
        if remainder:
            raise ValueError('inconsistent common scale')
        root = (digit * pow(2, -length, modulus)) % modulus
        rows[root].append(((root << length) - digit) // modulus)
    return rows


def lift_test(counts, check):
    """Compare direct character sums to lifts on every observable segment."""
    sets = [alphabet(d) for d in counts]
    total = sum(counts)
    order = 3**total
    depth = 0
    previous = [[0]]
    cases = 0
    for k, (count, words) in enumerate(zip(counts, sets, strict=True), start=1):
        ref = numerator(words[0], LENGTH)
        digits = [(numerator(word, LENGTH) - ref) // 3 for word in words]
        for h in range(1 if count else 0, count + 1):
            rows = quotients(sets[:k], depth + h)
            width = 3**h
            # After a partial segment only the zero frequency is requested.
            steps = 3 ** (total - depth - h) if h == count else 1
            for index in range(steps):
                freq = index * 3 ** (depth + h)
                for root, values in enumerate(rows):
                    z, low = divmod(root, 3**depth)
                    diff = [0] * order
                    for v in values:
                        diff[(freq * v) % order] += width
                    for y in range(freq // width, order, order // width):
                        for v in previous[low]:
                            for digit in digits:
                                diff[(y * (P * v + P**k * z - digit)) % order] -= 1
                    # Reduce by Phi_(3^total) = 1 + X^(order/3) + X^(2 order/3).
                    cut = order // 3
                    if (
                        diff[:cut] != diff[cut : 2 * cut]
                        or diff[:cut] != diff[2 * cut :]
                    ):
                        check.check(
                            'lift identity', False, str((counts, k, h, freq, root))
                        )
                        return
                    cases += 1
        depth += count
        previous = rows
    expected = order * len(counts) + sum(
        3 ** (sum(counts[:i]) + 1) for i, count in enumerate(counts) if count == 2
    )
    check.check(f'full and partial lifts {counts}', cases == expected, str(cases))


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    check.check('alphabet sizes', [len(alphabet(d)) for d in range(3)] == [1, 4, 16])
    lists = [(1, 0, 2), (2, 1)]
    if not args.quick:
        lists.extend([(0, 2, 2), (1, 2, 0, 1), (1, 1, 2)])
    for counts in lists:
        lift_test(counts, check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
