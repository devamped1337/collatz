"""Check the finite bounds for twenty-two odd primes in a positive cycle.

From the repository root run
uv run --no-sync python wiki/research/g0_cycles/odd_prime_support/evidence/main.py

Both modes take about a second using Python integers and the repository
harness. They check the small prime candidates, eight Pell deficits,
all positive gap quadruples of sum at most 38 and the product comparisons
for larger sums. The argument on paper supplies the reduction
and uses the period bound of L14485.
"""

from __future__ import annotations

from itertools import combinations
from math import comb, gcd, isqrt, prod

from tools import Checker, evidence_parser


def deficit(z: int, r: int) -> int:
    """Sum the deficits at threshold r for z small primes."""
    b = 21 - z
    f = max(0, z - 4)
    total = 0
    for k in range(b + 1):
        for h in range(z - f + 1):
            n = (b - k + h) // 2
            t = r - k
            if t <= 0:
                continue
            if t == 1:
                extra = min(n, h // 2)
            else:
                extra = n * (t - 2) + min(2 * n, h)
            total += 2 ** (1 + f) * comb(b, k) * comb(z - f, h) * (t + extra)
    return total


def prime_bound(x: int, primes: list[int]) -> int:
    """Bound the number of distinct primes at least 29 in one correction."""
    count = 0
    for p in primes:
        if x % p == 0:
            if p >= 29:
                count += 1
            while x % p == 0:
                x //= p
    return count + (x.bit_length() - 1) // 7


def windows(checker: Checker, primes: list[int]) -> None:
    """Enumerate the four cumulative gaps through 38 and check each window."""
    count = 0
    pairs = 0
    worst = -38
    for cuts in combinations(range(1, 39), 4):
        dates = (0, *cuts)
        bound = 0
        for i in range(4):
            correction = 1
            for j in range(i + 1, 5):
                correction = 3 * correction + 2 ** (dates[j] - dates[i])
                bound += prime_bound(correction, primes)
                pairs += 1
        worst = max(worst, bound - dates[4] + 2)
        count += 1
    checker.check('positive gap quadruples', count == comb(38, 4) == 73815)
    checker.check('ten corrections per window', pairs == 10 * count)
    checker.check('maximum excess over s - 2', worst == 0, f'got {worst}')


def main() -> int:
    """Run every finite check in both modes."""
    evidence_parser('Check the Pell deficits and six-site bounds.').parse_args()
    checker = Checker()
    primes = [p for p in range(2, 224) if all(p % d for d in range(2, isqrt(p) + 1))]
    candidates = [
        p
        for p in primes
        if 5 <= p <= 23
        and any(
            gcd(j, 6) == 1 and p % (2 * j) in (1, 2 * j - 1)
            for j in range(2, (p + 1) // 2 + 1)
        )
    ]
    checker.check('small primes at indices above one', candidates == [11, 13, 19, 23])
    rows = [
        (11, 14860036),
        (11, 20258324),
        (10, 15122812),
        (10, 20868512),
        (9, 15460728),
        (9, 19983728),
        (8, 13552064),
        (8, 17741824),
    ]
    for z, (r, expected) in zip(range(8), rows, strict=True):
        b = 21 - z
        total = deficit(z, r)
        checker.check(f'deficit for z = {z}', total == expected, f'got {total}')
        checker.check(
            f'period comparison for z = {z}', (3 * r - b - 5) * 10781274 > 3 * total
        )

    windows(checker, [p for p in primes if p < 128])
    checker.check('correction product', 5**4 * 19**3 * 65**2 * 211 < 2**42)
    large = [p for p in primes if p >= 29]
    checker.check('first 38 large primes', prod(large[:38]) > 2**252)
    checker.check(
        'largest and next factors', large[37] == 211 < 29**2 and large[38] > 64
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
