"""Check the halving identity and the comparison chain for the shift constant.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14665_upper_bound_for_the_constant_of_a_shift/evidence/main.py
Allow two minutes. With --quick the run takes a few seconds.

For the starts x and x + k the program checks with exact arithmetic:

- by enumeration of x modulo 2^m, that the sum of |J_m(x+k) - J_m(x)| agrees
  with the recursion of the pair (0, k);
- the halving identity for 0 <= m <= 12: for k = 2^v q the mean gap at
  date v + m is the binomial average of the mean gaps at date m for 3^b q;
- the identity E log2(3^B |q|) = H(2^v q) as an identity of integer powers;
- along every word of a fixed length, that the normalized intercept stays
  below the comparison chain that defines the collapse bound.

Last it uses the number of departures from a tie before collapse to
estimate the mean gap at collapse for some shifts, next to sqrt(2 H/(pi gamma)).
No check reads the estimates. The bound itself has no explicit constant.
"""

from __future__ import annotations

import math
import random
from fractions import Fraction
from functools import cache
from math import comb

from tools import Checker, evidence_parser

Pair = tuple[int, int]

GAMMA = 1 - math.log2(3) / 2


def shortcut(x: int) -> int:
    """Apply the shortcut map to any integer."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def successors(pair: Pair) -> tuple[Pair, Pair]:
    """Return the pairs after one step for lower parity 0 and 1."""
    a, i = pair
    if i % 2 == 0:
        return ((a, i // 2), (a, (3 * i + 1 - 3**a) // 2))
    if a >= 1:
        return ((a + 1, (3 * i + 1) // 2), (a - 1, (i - 3 ** (a - 1)) // 2))
    return ((1, (3 * i + 1) // 2), (1, (1 - 3 * i) // 2))


@cache
def gap_sum(pair: Pair, m: int) -> int:
    """Sum of the gap at date m over all words of length m."""
    if pair == (0, 0):
        return 0
    if m == 0:
        return pair[0]
    first, second = successors(pair)
    return gap_sum(first, m - 1) + gap_sum(second, m - 1)


def enumerated_sum(k: int, m: int) -> int:
    """Sum |J_m(x+k) - J_m(x)| over x modulo 2^m by following the paths."""
    total = 0
    for u in range(2**m):
        x, y, gap = u, u + k, 0
        for _ in range(m):
            gap += y % 2 - x % 2
            x, y = shortcut(x), shortcut(y)
        total += abs(gap)
    return total


def check_enumeration(chk: Checker, m: int) -> None:
    """Compare the recursion with the integer paths."""
    ok = all(
        enumerated_sum(k, m) == gap_sum((0, k), m) for k in (1, 6, 7, 40, 96, -11, 729)
    )
    chk.check('the pair recursion agrees with the integer paths', ok)


def check_halving(chk: Checker, m: int) -> None:
    """Check the halving identity at every date through m after the halvings."""
    ok = True
    cases = 0
    for v in range(1, 7):
        for q in (1, 5, 7, -11, 27, 101):
            for date in range(m + 1):
                left = Fraction(gap_sum((0, 2**v * q), v + date), 2 ** (v + date))
                right = sum(
                    Fraction(comb(v, b) * gap_sum((0, 3**b * q), date), 2 ** (v + date))
                    for b in range(v + 1)
                )
                ok = ok and left == right
                cases += 1
    chk.check(f'the halving identity holds through date {m} after the halvings', ok)
    chk.check('the grid has 36 shifts at every date', cases == 36 * (m + 1))


def check_height(chk: Checker) -> None:
    """Check the averaged height as an identity of integer powers."""
    ok = True
    for v in range(8):
        for q in (1, 5, 7, 11, 101):
            # 2^v E log2(3^B q) = log2 of the product; compare with
            # 2^v (log2 |k| - gamma v) = log2 of (|k|^2 3^v / 4^v)^(2^(v-1))
            product = 1
            for b in range(v + 1):
                product *= (3**b * q) ** comb(v, b)
            target = Fraction((2**v * q) ** 2 * 3**v, 4**v) ** (2**v)
            ok = ok and product**2 == target
    chk.check('the mean of log2(3^B |q|) is log2|k| - gamma v', ok)


def check_comparison(chk: Checker, depth: int) -> None:
    """Check rho_j <= U_j along every word of the given length."""
    ok = True
    for k in (1, 96, 1000, -777, 2**15 + 1):
        layer = {((0, k), Fraction(abs(k)))}
        for _ in range(depth):
            following = set()
            for pair, bound in layer:
                for bit, image in enumerate(successors(pair)):
                    larger = Fraction(3**bit, 2) * bound + Fraction(1, 2)
                    ok = ok and abs(image[1]) <= larger * 3 ** image[0]
                    following.add((image, larger))
            layer = following
    chk.check('the normalized intercept stays below the comparison chain', ok)


def collapse_gap(k: int, rng: random.Random) -> int:
    """Count the departures from a tie before the normalized intercept is <= 5."""
    gap, beta, power, count = 0, k, 1, 0
    while abs(beta) > 5 * power:
        bit = rng.getrandbits(1)
        if beta % 2 == 0:
            beta = (3 * beta + 1 - power) // 2 if bit else beta // 2
        elif gap == 0:
            beta = (1 - 3 * beta) // 2 if bit else (3 * beta + 1) // 2
            gap, power = 1, 3
            count += 1
        elif bit:
            gap -= 1
            power //= 3
            beta = (beta - power) // 2
        else:
            beta = (3 * beta + 1) // 2
            gap += 1
            power *= 3
    return count


def observe(quick: bool) -> None:
    """Print seeded estimates of the mean gap at the collapse date."""
    size, runs = (128, 500) if quick else (512, 4000)
    rng = random.Random(14665)
    odd = rng.getrandbits(size // 2 - 1) | 1 << (size // 2 - 1) | 1
    generic = rng.getrandbits(size) | 1 << (size - 1)
    shifts = (
        (f'2^{size - 1}', 2 ** (size - 1)),
        (f'2^{size - 1}+1', 2 ** (size - 1) + 1),
        (f'2^{size // 2} times an odd number', odd << (size // 2)),
        ('a random number', generic),
    )
    print(f'  {runs} seeded runs per shift of {size} bits (no check):')
    for name, k in shifts:
        valuation = (k & -k).bit_length() - 1
        height = math.log2(k) - GAMMA * valuation
        counts = [collapse_gap(k, rng) for _ in range(runs)]
        mean = sum(counts) / runs
        error = (sum((c - mean) ** 2 for c in counts) / runs / runs) ** 0.5
        bound = math.sqrt(2 * height / (math.pi * GAMMA))
        print(
            f'    {name}: mean gap at collapse {mean:.2f}'
            f' (standard error {error:.2f}), sqrt(2H/(pi gamma)) = {bound:.2f}'
        )


def main() -> int:
    """Run every finite check, then print the observations."""
    args = evidence_parser(__doc__ or 'Check the upper bound.').parse_args()
    chk = Checker()
    check_enumeration(chk, 9 if args.quick else 12)
    check_halving(chk, 8 if args.quick else 12)
    check_height(chk)
    check_comparison(chk, 9 if args.quick else 13)
    observe(args.quick)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
