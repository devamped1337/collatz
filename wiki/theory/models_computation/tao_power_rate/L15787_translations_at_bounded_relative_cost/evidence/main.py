"""Check the two orders in (9) and translation restarts in sections 1 and 8.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15787_translations_at_bounded_relative_cost/evidence/main.py
from the repository root with the shared tools. Integer arithmetic only.
Allow a few seconds. Use --quick for shorter lists and words.
No infinite distance or asymptotic rate is evaluated.
"""

from __future__ import annotations

from collections import Counter
from itertools import combinations, product
from math import comb, gcd

from tools import Checker, evidence_parser


def basis_checks(checker: Checker, length: int) -> None:
    """Test the interval charge on restrictions in a rational plane."""
    # Different nonzero labels denote distinct rational directions.
    widths = list(range(1, length + 1))
    ends = [j * (j + 3) // 2 for j in widths]
    tested = skipped = 0
    for word in product(range(5), repeat=length):
        active = [i for i, label in enumerate(word) if label]
        dimension = min(2, len(set(word) - {0}))
        costs = [
            sum(ends[i] for i in basis)
            for basis in combinations(active, dimension)
            if len({word[i] for i in basis}) == dimension
        ]
        greedy = []
        for order in (active, active[::-1]):
            kept = []
            for i in order:
                if len(kept) < 2 and all(word[i] != word[j] for j in kept):
                    kept.append(i)
            greedy.append(kept)
        chosen = [sum(ends[i] for i in basis) for basis in greedy]
        if chosen != [min(costs), max(costs)]:
            raise ArithmeticError(f'nonoptimal basis for {word}')
        ranks = []
        for cut in range(ends[-1]):
            left = {word[i] for i in active if ends[i] <= cut}
            right = {word[i] for i in active if ends[i] > cut}
            ranks.append(min(2, len(left)) + min(2, len(right)) - dimension)
        if sum(ranks) != max(costs) - min(costs):
            raise ArithmeticError(f'rank integral for {word}')
        for i in active:
            if i not in greedy[0]:
                if min(ranks[ends[i] - widths[i] : ends[i]]) < 1:
                    raise ArithmeticError(f'unpaid interval at {word}, {i}')
                skipped += 1
        tested += 1
    checker.check('all planar lists', tested == 5**length)
    # Rank zero occurs once. Rank one has a single nonzero label.
    rank_one = 4 * (2**length - 1)
    total_rank = rank_one + 2 * (tested - rank_one - 1)
    expected = length * 4 * 5 ** (length - 1) - total_rank
    checker.check('skipped nonzero forms', skipped == expected)
    print(f'{tested} lists, {skipped} skipped forms')


def run_word(x: int, depth: int) -> tuple[int, int]:
    """Return the shortcut endpoint and number of odd inputs."""
    count = 0
    for _ in range(depth):
        if x % 2:
            x = (3 * x + 1) // 2
            count += 1
        else:
            x //= 2
    return x, count


def restarts(checker: Checker, n: int, tail: int) -> None:
    """Compare complete lifted paths with the conditional shift mixture."""
    b = n // 2
    modulus = 2**tail
    checker.check('denominator within shell', 3**b <= 2**n)
    tests = 0
    for width in range(4):
        d = n - width
        period = 2 ** (d + tail)
        count = 0
        for k in range(2**width, 2 ** (width + 1)):
            if gcd(k, 6) != 1:
                continue
            count += 1
            numerator = k * 2**d
            if not 2**n <= numerator < 2 ** (n + 1):
                raise ArithmeticError(f'outside shell at {d}, {k}')
            lift = numerator * pow(3, -b, period) % period
            direct = Counter()
            predicted = Counter()
            for x in range(period):
                u, p = run_word(x, d)
                v, shifted = run_word(x + lift, d)
                if p != shifted or (v - u - k * pow(3, p - b, modulus)) % modulus:
                    raise ArithmeticError(f'bad restart at {d}, {k}, {x}')
                gap = run_word(x + lift, d + tail)[1] - run_word(x, d + tail)[1]
                direct[p, gap] += 1
                tests += 1
            for p in range(d + 1):
                shift = k * pow(3, p - b, modulus)
                for u in range(modulus):
                    gap = run_word(u + shift, tail)[1] - run_word(u, tail)[1]
                    predicted[p, gap] += comb(d, p)
            checker.check(f'gap law at {d}, {k}', direct == predicted)
        checker.check(f'numerators at {width}', count == (1, 0, 2, 2)[width])
    checker.check('all input words', tests == 7 * 2 ** (n + tail - 2))
    print(f'{tests} lifted inputs')


def main() -> int:
    """Choose the finite domains and check each exact comparison."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    length, n, tail = (3, 6, 2) if args.quick else (5, 10, 4)
    basis_checks(checker, length)
    restarts(checker, n, tail)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
