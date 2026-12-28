"""Check first active inputs, positive cutoffs, and exact duration coefficients.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15875_first_active_powers_and_vertical_frequencies/evidence/main.py
Use integer and rational arithmetic through cutoff 256 and date 23,
reduced to 64 and 13 with --quick. Expect a few seconds or less.
No complex convergence or limit is tested.
"""

from collections import defaultdict
from fractions import Fraction
from math import comb

from tools import Checker, evidence_parser


def terminal(x):
    while not x % 2:
        low = x & -x
        if low == x:
            return low.bit_length() - 1
        x = (3 * x + low) // 4
    return 0


def weight(x):
    return Fraction(6 * (x % 3 == 2), 2 * x - 1) - Fraction(1, x)


def check_cutoffs(check, limit):
    active = {}
    for x in range(1, limit + 1):
        y = x
        while y <= limit and not terminal(y):
            y *= 2
        active[x] = y

    for bound in range(1, limit + 1):
        signed = sum(weight(x) for x in active if active[x] <= bound)
        crossing = remainder = 0
        for u in range(1, bound + 1, 2):
            image = (3 * u + 1) // 2
            if image <= bound and active[image] <= bound < active[u]:
                crossing += Fraction(2, u)
            if active[u] <= bound:
                power = (bound // u).bit_length() - 1
                remainder += Fraction(1, u << power)
        check.check(f'positive cut at {bound}', signed == crossing + remainder)


def passage(h, m):
    if m < 0:
        return 0
    steps = 2 * m + h
    return Fraction(h * comb(steps, m), steps * 2**steps)


def check_durations(check, last, expected):
    sources = defaultdict(Fraction)
    masses = defaultdict(Fraction)
    level = [1]
    visits = 0
    for date in range(last + 1):
        following = []
        for x in level:
            visits += 1
            y = x
            excess = high = odd = 0
            product = Fraction(1)
            for _ in range(date):
                if y % 2:
                    odd += 1
                    product *= Fraction(3 * y, 3 * y + 1)
                    y = (3 * y + 1) // 2
                    excess += 1
                    high = max(high, excess)
                else:
                    y //= 2
                    excess -= 1
            # The departure just after arrival can set the maximum.
            high = max(high, excess + 1)
            first = high - excess
            check.check(
                f'first active at {x}',
                terminal(x << high) == first
                and all(terminal(x << r) == 0 for r in range(high))
                and terminal(x << (high + 1)) == first + 1,
            )
            check.check(
                f'product at {x}', y == 1 and product == Fraction(x * 3**odd, 2**date)
            )
            sources[odd, high, first] += weight(x)
            k = terminal(x)
            if k:
                masses[odd, k] += Fraction(1, x)

            following.append(2 * x)
            if x > 2 and x % 3 == 2:
                following.append((2 * x - 1) // 3)
        level = following

    pairs = 0
    for k in range(1, last + 1):
        for n in range((last - k) // 2 + 1):
            value = 2 * (passage(k + 1, n) - passage(k + 1, n - 1))
            for (i, j, first), coefficient in sources.items():
                if first <= k and i < n:
                    value += coefficient * passage(k + 2 - first + j, n - i - 1)
            check.check(f'coefficient at {n}, {k}', value == masses[n, k])
            pairs += 1
    print('Visitors and coefficients', visits, pairs)
    check.check('first visits', visits == expected)
    check.check('coefficient grid', pairs == (last + 1) ** 2 // 4)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    cutoff, last, expected = (64, 13, 117) if args.quick else (256, 23, 2023)
    print('Cutoff and last date', cutoff, last)
    check_cutoffs(check, cutoff)
    check_durations(check, last, expected)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
