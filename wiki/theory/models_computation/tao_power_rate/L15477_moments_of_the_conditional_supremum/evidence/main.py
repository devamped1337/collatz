"""Check finite masks, cuts, and reversed lifts in L15477.

Run from the repository root with uv run --no-sync python and this file.
The repository tools are required. Both modes take a few seconds or less.
The quick mode shortens label strings. All calculations are exact.
No infinite density test, pressure estimate, or rate is verified.
"""

from collections import Counter
from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def numerator(i, j):
    """One bit at i in the first half and one at j in the second."""
    return 2 ** (20 - i) + 3 * 2 ** (10 - j)


def factor_test(check):
    reference = numerator(1, 1)
    check.check(
        'split into two groups of ten choices',
        all(
            numerator(i, j) == numerator(i, 1) + numerator(1, j) - reference
            for i, j in product(range(1, 11), repeat=2)
        ),
    )
    check.check('strict group log tests', 10**49 > 9**50)
    check.check('finite mean criterion for the full set', 49 * 9 + 9 * 100 < 50 * 100)
    check.check('failed group first moments', 49 * 9 + 9 * 10 > 50 * 10)


def norm(sizes):
    """Count all offsets on the quotient for these consecutive labels."""
    modulus = 9 ** len(sizes)
    counts = Counter({0: 1})
    factor = pow(2, -20, modulus)
    for size in sizes:
        next_counts = Counter()
        for i, j in product(range(1, size + 1), repeat=2):
            shift = factor * numerator(i, j)
            for start, mass in counts.items():
                next_counts[(start + shift) % modulus] += mass
        counts = next_counts
        factor = (factor * 9 * pow(2, -20, modulus)) % modulus
    return Fraction(modulus * max(counts.values()), counts.total())


def cut_test(check, limit):
    norms = {(): Fraction(1)}
    for length in range(1, limit + 1):
        for labels in product((1, 10), repeat=length):
            value = norm(labels)
            norms[labels] = value
            check.check(
                f'cuts of {labels}',
                value >= 1
                and all(
                    value <= norms[labels[:i]] * norms[labels[i:]]
                    for i in range(1, length)
                )
                and value >= Fraction(9, labels[0] ** 2) * norms[labels[1:]],
            )


def new_characters(counts):
    """Enumerate reversed circle lifts on a common integer grid."""
    duration = 4
    scale = 2**duration
    order = 3 ** sum(counts)
    paths = [(0,)]
    for count in reversed(counts):
        choices = 3**count
        step = order // choices
        paths = [
            (*path, start // choices + j * step)
            for path in paths
            for start in [(scale * path[-1]) % order]
            for j in range(choices)
        ]
    frequencies = set()
    for path in paths:
        h = (scale * path[-1]) % order
        frequencies.add(h)
        prior = 0
        for j, count in enumerate(counts, start=1):
            phase = h * 3**prior * pow(scale, -j, order) % order
            if phase != path[-j]:
                return False
            prior += count
        # Project by two and take the centered representative.
        first = (2 * path[1] + order // 2) % order - order // 2
        carry, remainder = divmod(3 ** counts[-1] * first, order)
        if remainder or bool(carry) != bool(h % (3 ** counts[-1])):
            return False
    return len(frequencies) == len(paths) == order


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    limit = 2 if args.quick else 4
    factor_test(check)
    cut_test(check, limit)
    for n in range(1, limit + 1):
        check.check(
            f'reversed lifts and first carries for {n} labels',
            all(new_characters(counts) for counts in product(range(3), repeat=n)),
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
