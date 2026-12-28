"""Count common first sites for signed odd offsets by two methods.

uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15804_first_site_collisions_at_signed_offsets/evidence/main.py
Run from the repository root. No external input. All checks are exact.
Quick mode reduces the starts, offsets and finite lists. The full run
takes seconds. No asymptotic comparison is inferred from a finite table.
"""

from collections import Counter
from itertools import combinations, product
from math import comb, factorial, prod

from tools import Checker, evidence_parser


def valuation(a):
    """Exponent of three for a nonzero signed integer."""
    if not a:
        raise ValueError('zero has no finite valuation')
    n = 0
    while a % 3 == 0:
        a //= 3
        n += 1
    return n


def step(x, c):
    return (3 * x + c) // 2 if x % 2 else x // 2


def tables(checker, quick):
    cut, odd_limit, integral, counts, prefix = True, True, True, True, True
    total = nt = 0
    for sign, abs_c, level in product(
        (-1, 1), ((1, 3, 9, 27) if quick else (1, 3, 5, 9, 15, 27, 45, 81)), (140, 153)
    ):
        bound = 1024 if quick else 4096
        horizon = 7 if quick else 9
        c = sign * abs_c
        a = valuation(c)
        direct = Counter()
        inverse = Counter()
        for x in range(level + 1, bound + 1):
            y = x
            odd = 0
            for t in range(1, horizon + 1):
                odd += y % 2
                y = step(y, c)
                if y <= level:
                    cut &= level < 2 * y <= 2 * level
                    b = valuation(y)
                    odd_limit &= a == b or odd <= min(a, b)
                    if odd <= a:
                        direct[y, odd, t] += 1
                    break
        for y in range(level // 2 + 1, level + 1):
            for k in range(min(a, valuation(y)) + 1):
                for n in range(1, horizon + 1):
                    for ones in combinations(range(n), k):
                        v = y
                        hit = True
                        for t in reversed(range(n)):
                            old = v
                            if t in ones:
                                v, rem = divmod(2 * v - c, 3)
                                integral &= not rem and v % 2 == 1
                            else:
                                v *= 2
                            integral &= step(v, c) == old
                            hit &= v > level
                        # Compare the closed formula for the full suffix.
                        offset = sum(
                            3**i * 2**pos for i, pos in enumerate(reversed(ones))
                        )
                        prefix &= 3**k * v == 2**n * y - c * offset
                        if hit and v <= bound:
                            inverse[y, k, n] += 1
        counts &= direct == inverse
        total += sum(direct.values())
        nt += 1
    checker.check('Every first site is in the upper half', cut)
    checker.check('A mismatched terminal valuation bounds the odd count', odd_limit)
    checker.check('Integral odd inverse and exact parity on every step', integral)
    checker.check('Closed inverse intercept for signed offsets', prefix)
    checker.check(
        f'Forward and inverse tables on {nt} cases with {total} occurrences',
        counts and total > 0,
    )


def leading(checker, quick):
    """Compare exponents and denominators without taking a limit."""
    top = constants = ordered = True
    for d in range(2, 5 if quick else 8):
        for vals in combinations(range(6 if quick else 10), d):
            entries = [
                [min(a, b) + 1 for i, b in enumerate(vals) if i != j]
                for j, a in enumerate(vals)
            ]
            powers = [sum(row) for row in entries]
            maximizers = [j for j, x in enumerate(powers) if x == max(powers)]
            top &= maximizers == [d - 2, d - 1]
            expected = prod(factorial(i + 1) for i in vals[:-1])
            constants &= all(
                prod(factorial(i) for i in entries[j]) == expected for j in maximizers
            )
    for k in range(6):
        for n in range(k + 1, 22 if quick else 46):
            ordered &= sum(comb(t, k) for t in range(1, n + 1)) == comb(
                n + 1, k + 1
            ) - int(k == 0)
    checker.check('Exactly the two largest valuations maximize the exponent', top)
    checker.check('The two leading factorial denominators agree', constants)
    checker.check('Date ordering, including the exclusion of time zero', ordered)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    tables(checker, args.quick)
    leading(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
