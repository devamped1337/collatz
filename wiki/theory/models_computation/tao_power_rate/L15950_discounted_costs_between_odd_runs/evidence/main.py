"""Check the discounted reset expansion and separating formal gaps.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15950_discounted_costs_between_odd_runs/evidence/main.py
at repository root with the shared tools. Allow a few seconds.
Finite integer checks do not test the subspace estimate.
"""

from __future__ import annotations

from itertools import combinations
from math import gcd

from tools import Checker, evidence_parser


def strip(a: int) -> int:
    """Remove the powers of three and five."""
    for p in (3, 5):
        while a % p == 0:
            a //= p
    return a


def numerator(bits: list[int]) -> int:
    """Evaluate the constant at denominator two to the word length."""
    a = 0
    for i, bit in enumerate(bits):
        a = 3 * a if bit else a + 2**i
    return a


def windows(checker: Checker, limit: int) -> None:
    """Test arbitrary selections of two or four runs among the first seven."""
    count = divided = failures = 0
    for seed in range(1, limit + 1, 2):
        bits = []
        runs = []
        x = seed
        while len(runs) < 7:
            if x % 2:
                d = ((x + 1) & -(x + 1)).bit_length() - 1
                runs.append((len(bits), d, (x + 1) >> d))
                bits.extend([1] * d)
                x = 3**d * ((x + 1) >> d) - 1
            else:
                bits.append(0)
                x //= 2
        for marks in [*combinations(runs, 2), *combinations(runs, 4)]:
            _, _, bank = marks[0]
            terms = [bank]
            prices = [strip(bank)]
            elapsed = 0
            for (c, d, _), (end, depth, m) in zip(marks, marks[1:]):
                gap = bits[c + d:end]
                a = numerator(gap)
                terms = [v * 3 ** (d + sum(gap)) for v in terms] + [a << elapsed]
                prices.append(strip(a))
                elapsed += len(gap) + depth
                failures += int(sum(terms) != m << elapsed)
            g = gcd(*prices)
            divided += int(g > 1)
            failures += int(sum(v // g for v in terms) % 2**elapsed != 0)
            for v, price in zip(terms, prices):
                failures += int(strip((v // g) // (v & -v)) != price // g)
            count += 1
    checker.check('selected windows', count == 56 * (limit // 2))
    checker.check('common division exercised', divided > 0)
    checker.check('prefix sums, costs and divisibility', failures == 0)


def gap(checker: Checker, q: int) -> None:
    """Construct the formal suffix backwards, then add prefix blocks."""
    tail = []
    u = 0
    for _ in range(q):
        for length in range(1, 5):
            v = 1 + 2**length * (u - 1)
            if v % 3 == 0 and (2 * v // 3) % 3 != 1:
                u = 2 * v // 3
                tail = [1] + [0] * length + tail
                break
        else:
            raise ArithmeticError('no inverse block')
    checker.check(f'integer preimage {q}', 3**q * u + numerator(tail) == 0)
    word = tail
    while 3 ** (4 * sum(word)) < 2 ** (4 * len(word) + 5 * q):
        word = [1] * 9 + [0] + word
    word = [0] + word
    a = numerator(word)
    checker.check(f'ternary divisor {q}', a % 3**q == 0)
    checker.check(f'raw cost {q}', a >= 2 ** (len(word) + q))
    checker.check(f'discount {q}', len(word) <= 29 * q and a // 3**q <= 2**len(word))


def main() -> int:
    quick = evidence_parser(__doc__).parse_args().quick
    checker = Checker()
    windows(checker, 128 if quick else 1024)
    for q in ([24, 32] if quick else [24, 32, 48, 64, 96, 128, 256]):
        gap(checker, q)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
