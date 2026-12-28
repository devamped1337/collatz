"""Test the cycles of T_q at q = 2^n - 3^j that parity words give.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15325_cycles_at_the_height_of_the_offset/evidence/main.py
It takes a few seconds with exact integer arithmetic and needs no data
files. Use --quick for smaller ranges. The checks cover the cycle of every
word for all small (n, j), of both signs of q, the count of cycles, the
bound on the least odd member, the exact sum of the numerators, the count
of words with a run of zeros, and the counts of cycles and of their members
by height for moderate n at j = floor(n/2). They do not test any statement
for all n.
"""

from __future__ import annotations

from itertools import combinations
from math import comb, prod

from tools import Checker, evidence_parser


def step(q: int, x: int) -> int:
    """Apply T_q once on the integers."""
    return x // 2 if x % 2 == 0 else (3 * x + q) // 2


def numerator(ones: tuple[int, ...]) -> int:
    """Return c_w for the word with odd letters at the increasing positions ones."""
    j = len(ones)
    return sum(3 ** (j - 1 - rank) * 2**p for rank, p in enumerate(ones))


def rotate(ones: tuple[int, ...], n: int) -> tuple[int, ...]:
    """Return the positions of the odd letters of the word shifted by one."""
    return tuple(sorted((p - 1) % n for p in ones))


def cycle_of(q: int, start: int, limit: int) -> list[int]:
    """Return the sites start, T_q start, ... up to the first return to start."""
    sites = [start]
    x = step(q, start)
    while x != start:
        sites.append(x)
        x = step(q, x)
        if len(sites) > limit:
            raise ValueError('no return within the limit')
    return sites


def check_construction(checker: Checker, quick: bool) -> None:
    """Test every word of every type (n, j) up to a bound, both signs of q."""
    top = 10 if quick else 13
    ok = True
    reflected = True
    total = 0
    negative = 0
    for n in range(1, top + 1):
        for j in range(1, n + 1):
            q = 2**n - 3**j
            ok &= q % 2 == 1 and q % 3 != 0
            negative += q < 0
            seen = set()
            for ones in combinations(range(n), j):
                total += 1
                c = numerator(ones)
                seen.add(c)
                # sign, parity of the first site and one step of the map
                ok &= c > 0 and c % 2 == (ones[0] == 0)
                ok &= step(q, c) == numerator(rotate(ones, n))
                reflected &= step(-q, -c) == -numerator(rotate(ones, n))
                # the first n sites have the parities of the word and the orbit closes
                x = c
                for i in range(n):
                    ok &= x % 2 == (i in ones)
                    x = step(q, x)
                ok &= x == c
            ok &= len(seen) == comb(n, j)
    checker.check(
        f'Every word gives a positive cycle: {total} words, {negative} types with q < 0', ok
    )
    checker.check('The reflected sites form a cycle of T_(-q)', reflected)


def check_counts(checker: Checker, quick: bool) -> None:
    """Test that the cycles are the rotation classes, with the right lengths."""
    top = 10 if quick else 13
    ok = True
    for n in range(1, top + 1):
        for j in range(1, n + 1):
            q = 2**n - 3**j
            classes = set()
            cycles = set()
            for ones in combinations(range(n), j):
                orbit = [ones]
                for _ in range(n - 1):
                    orbit.append(rotate(orbit[-1], n))
                classes.add(min(orbit))
                sites = cycle_of(q, numerator(ones), n)
                cycles.add(min(sites))
                ok &= len(sites) == len(set(orbit))
                ok &= set(sites) == {numerator(v) for v in orbit}
            ok &= len(cycles) == len(classes) and n * len(classes) >= comb(n, j)
    checker.check('The cycles are the rotation classes of words', ok)
    named = cycle_of(-1, numerator((0, 1)), 3) == [5, 7, 10]
    named &= cycle_of(5, numerator((0,)), 3) == [1, 4, 2]
    found = {min(cycle_of(5, numerator(ones), 5)) for ones in combinations(range(5), 3)}
    named &= found == {19, 23} and 2**5 - 3**3 == 5 and 2**3 - 3**2 == -1
    named &= cycle_of(23, numerator((0, 1)), 5) == [5, 19, 40, 20, 10]
    named &= cycle_of(23, numerator((0, 2)), 5) == [7, 22, 11, 28, 14] and 2**5 - 3**2 == 23
    checker.check('Named cycles of T_(-1), T_5 and T_23 arise from words', named)


def check_least_odd(checker: Checker, quick: bool) -> None:
    """Test the product over odd sites and the bound on the least odd site."""
    top = 11 if quick else 14
    ok = True
    for n in range(2, top + 1):
        for j in range(1, n // 2 + 1):
            q = 2**n - 3**j
            for ones in combinations(range(n), j):
                sites = cycle_of(q, numerator(ones), n)
                odd = [x for x in sites if x % 2]
                repeat = n // len(sites)
                ok &= prod(3 * x + q for x in odd) ** repeat == 2**n * prod(odd) ** repeat
                ok &= min(odd) <= q
    checker.check('For 2j <= n the least odd site of each cycle is at most q', ok)


def numerator_sum(n: int, j: int) -> int:
    """Return the sum of c_w over all words of length n with j odd letters."""
    return sum(
        2**i * sum(comb(n - 1 - i, u) * 2**u * comb(n - 1 - u, j - 1 - u) for u in range(j))
        for i in range(n)
    )


def check_moments(checker: Checker, quick: bool) -> None:
    """Test the sum of the numerators, the zero runs and the binomial bounds."""
    top = 12 if quick else 16
    exact = True
    runs = True
    for n in range(2, top + 1):
        j = n // 2
        exact &= numerator_sum(n, j) == sum(
            numerator(ones) for ones in combinations(range(n), j)
        )
        for r in range(1, n - j + 1):
            count = sum(1 for ones in combinations(range(n), j) if ones[0] >= r)
            runs &= count == comb(n - r, j)
    checker.check('Closed form of the sum of numerators', exact)
    checker.check('Words that begin with r zeros number C(n-r, j)', runs)
    span = 80 if quick else 160
    mean = True
    ratio = True
    central = True
    size = True
    for n in range(2, span + 1):
        for j in {n // 2, (n + 1) // 2} if n <= 60 else {n // 2}:
            mean &= numerator_sum(n, j) <= comb(n, j) * j * 2 ** (n - 1)
        j = n // 2
        for r in range(1, n - j + 1):
            ratio &= comb(n - r, j) * n**r <= comb(n, j) * (n - j) ** r
        central &= 4 * n * comb(n, j) ** 2 >= 4**n and (n + 1) * comb(n, j) >= 2**n
        size &= n < 5 or 2 ** (n - 1) <= 2**n - 3**j < 2**n
    checker.check(f'Mean numerator at most j 2^(n-1) for n <= {span}', mean)
    checker.check('C(n-r, j) <= C(n, j) ((n-j)/n)^r', ratio)
    checker.check('C(n, n/2) >= 2^n / (2 sqrt n), and 2^(n-1) <= q < 2^n for n >= 5', central and size)


def has_zero_run(mask: int, n: int, r: int) -> bool:
    """Test whether the cyclic word mask has r consecutive zeros."""
    full = (1 << n) - 1
    zeros = ~mask & full
    run = zeros
    for _ in range(r - 1):
        zeros = ((zeros >> 1) | (zeros << (n - 1))) & full
        run &= zeros
    return run != 0


def check_heights(checker: Checker, quick: bool) -> None:
    """Count the cycles and their members by height at j = floor(n/2)."""
    top = 16 if quick else 20
    omega = 6
    ok = True
    least = True
    report = ''
    for n in range(6, top + 1):
        j = n // 2
        q = 2**n - 3**j
        cap = omega * n**2 * 2**n
        r = (omega * n - 1).bit_length()  # the least r with 2^r >= omega n
        floor = 2 ** (n - r)
        total = comb(n, j)
        value = {}
        high = 0
        runs = 0
        for ones in combinations(range(n), j):
            c = numerator(ones)
            value[c] = sum(1 << p for p in ones)
            high += c > cap
            runs += has_zero_run(value[c], n, r)
        # walk each cycle once
        seen = set()
        cycles = 0
        full_length = 0
        good_cycles = 0
        good_words = 0
        too_high = 0
        for c in value:
            if c in seen:
                continue
            sites = cycle_of(q, c, n)
            seen.update(sites)
            cycles += 1
            least &= min(sites) <= q
            low, top_site = min(sites), max(sites)
            too_high += len(sites) * (top_site > cap)
            # a word without r cyclic zeros has every site at least 2^(n-r)
            ok &= has_zero_run(value[c], n, r) or low >= floor
            if floor <= low and top_site <= cap:
                good_words += len(sites)
                good_cycles += len(sites) == n
            full_length += len(sites) == n
        short = total - n * full_length
        # the three exceptional sets and the resulting counts
        ok &= 2 * cap * high <= total * j * 2**n  # Markov with the mean numerator
        ok &= too_high <= n * high and runs <= n * comb(n - r, j)
        ok &= short <= n * 2 ** (n // 2)
        ok &= good_words >= total - too_high - runs
        ok &= 2 * good_words >= total and 12 * n * floor > 2**n
        ok &= n * cycles >= total
        ok &= (24 * good_words) ** 2 * n**5 >= cap**2
        # cycles of exact length n in range, against the stated lower bound
        ok &= 2 * n * good_cycles * 2 ** (n // 2) >= total * (2 ** (n // 2) - 2 * n * (n + 1))
        report = f'n={n}: {good_cycles} of {cycles} cycles in range'
    checker.check(f'Counts by height for 6 <= n <= {top} ({report})', ok)
    checker.check('Every cycle has its least member at most q', least)


def main() -> int:
    """Run the finite tests."""
    args = evidence_parser('Check the cycles of T_q at q = 2^n - 3^j (L15325).').parse_args()
    checker = Checker()
    check_construction(checker, args.quick)
    check_counts(checker, args.quick)
    check_least_odd(checker, args.quick)
    check_moments(checker, args.quick)
    check_heights(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
