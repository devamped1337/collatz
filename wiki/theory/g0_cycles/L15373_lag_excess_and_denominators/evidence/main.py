"""Check the finite lag identities and examples of L15373.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L15373_lag_excess_and_denominators/evidence/main.py

Allow a few seconds using Python integers, fractions, and tools.
The full check covers primitive words through period 7, quick through 6.
The asymptotic tradeoff and the integer cycle application are on paper.
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Iterator
from fractions import Fraction
from itertools import accumulate, combinations, pairwise
from math import gcd, prod

from tools import Checker, evidence_parser, odd_part, syracuse, v2

Word = tuple[int, ...]


def necklaces(limit: int) -> Iterator[Word]:
    """Choose the least rotation of each primitive composition."""
    for p in range(2, limit + 1):
        for total in range(p + 1, 2 * p):
            for cuts in combinations(range(1, total), p - 1):
                gaps = tuple(b - a for a, b in pairwise((0, *cuts, total)))
                if all(gaps < gaps[i:] + gaps[:i] for i in range(1, p)):
                    yield gaps


def denominators(gaps: Word) -> tuple[int, list[int]]:
    """Evaluate every normalized lag difference at every origin."""
    p, total = len(gaps), sum(gaps)
    d = 2**total - 3**p
    a = list(accumulate(gaps * 2, initial=0))
    sites = []
    for i in range(p):
        value = 0
        for j in range(p):
            value = 3 * value + 2 ** (a[i + j] - a[i])
        sites.append(Fraction(value, d))
    q = sites[0].denominator
    if len(set(sites)) != p or any(x.denominator != q for x in sites):
        raise ArithmeticError(f'period or denominator at {gaps}')

    losses = [q]
    for lag in range(1, p):
        b = lag * total // p
        loss = gcd(q, 2**b - 3**lag)
        for i, x in enumerate(sites):
            power = a[i + lag] - a[i] - b
            diff = Fraction(2) ** power * sites[(i + lag) % p] - x
            if odd_part(diff.denominator) * loss != q:
                raise ArithmeticError(f'lag {lag} at {i} in {gaps}')
        losses.append(loss)
    return d, losses


def packing(losses: list[int]) -> bool:
    """Group prime power layers by least spacing and bound the mean loss."""
    q, *rest = losses
    factors: Counter[int] = Counter()
    remaining = q
    prime = 2
    while prime * prime <= remaining:
        while remaining % prime == 0:
            factors[prime] += 1
            remaining //= prime
        prime += 1
    if remaining > 1:
        factors[remaining] += 1

    weights = [1] * len(losses)
    for prime, exponent in factors.items():
        for k in range(1, exponent + 1):
            hits = [i for i, g in enumerate(losses) if g % prime**k == 0]
            if len(hits) > 1:
                t = min(b - a for a, b in pairwise(hits))
                weights[t] *= prime
    if any(w > 2 ** (4 * t) for t, w in enumerate(weights)):
        return False
    # Round the observed mean up and log2(q) down in the squared inequality.
    upper = Fraction((prod(rest) ** 16 - 1).bit_length(), 16 * len(rest))
    lower = Fraction((q**16).bit_length() - 1, 16)
    return upper * (upper + 4) <= 8 * lower


def geometry(gaps: Word) -> tuple[bool, bool]:
    """Compare lag marks with unordered pairs, then test every seam."""
    p, total = len(gaps), sum(gaps)
    g = gcd(total, p)
    a = list(accumulate(gaps * 2, initial=0))
    heights = [p * a[i] - i * total for i in range(p)]
    marks = [sum(a[i + j] - a[i] != j * total // p for i in range(p)) for j in range(p)]
    excess = sum(marks) - p * (p - g) // 2
    distances = [abs(u - v) for u, v in combinations(heights, 2)]
    if excess != sum(1 + (d % p == 0) for d in distances if d >= p):
        raise ArithmeticError(f'tied baseline at {gaps}')
    jump = False
    for height in set(heights):
        b = 2 * height - g
        low = {i for i, u in enumerate(heights) if 2 * u < b - 2 * p}
        high = {i for i, u in enumerate(heights) if 2 * u > b + 4 * p}
        jump |= any((i - 1) % p in low for i in high)
        cost = sum(gaps[i - 1] for i in high)
        if p * cost > (total + 4 * p) * len(high) + p * len(low):
            raise ArithmeticError(f'run at {b} in {gaps}')
    if g == 1:
        counts = Counter(distances)
        if any(counts[j * total % p] != p - marks[j] for j in range(1, p)):
            raise ArithmeticError(f'phase counts at {gaps}')
        energy = sum((p - j) ** 2 - counts[j] ** 2 for j in range(1, p))
        k = sum((p - j) * (p - j - counts[j]) for j in range(1, p))
        if 2 * p * energy < excess**2 or 2312 * k < p * excess:
            raise ArithmeticError(f'restricted energy at {gaps}')
    return jump, g > 1


def longest_repeat(word: Word) -> int:
    """Find the last length with a collision between cyclic factors."""
    n = len(word)
    doubled = word * 2
    for length in range(1, n + 1):
        if len({doubled[i : i + length] for i in range(n)}) == n:
            return length - 1
    raise ArithmeticError(f'imprimitive word {word}')


def lag_runs(gaps: Word) -> bool:
    """Predict both repeat lengths from maximal runs of equal lag sums."""
    p = len(gaps)
    a = list(accumulate(gaps * 2, initial=0))
    binary = tuple(bit for gap in gaps for bit in (1,) + (0,) * (gap - 1))
    # Two starts in the same zero run can repeat all but one of its zeros.
    binary_repeat = max(gaps) - 2
    gap_repeat = 0
    for lag in range(1, p):
        sums = [a[i + lag] - a[i] for i in range(p)]
        longest = 0
        for i in range(p):
            if sums[i] == sums[i - 1]:
                continue
            end = i
            while sums[(end + 1) % p] == sums[i]:
                end += 1
            longest = max(longest, end - i + 1)
            # Extend the matching ones to the first unequal bits on each side.
            left = min(gaps[i - 1], gaps[(i + lag - 1) % p]) - 1
            right = min(gaps[end % p], gaps[(end + lag) % p])
            binary_repeat = max(binary_repeat, left + a[end] - a[i] + right)
        gap_repeat = max(gap_repeat, longest - 1)
        disagreements = p - max(Counter(sums).values())
        if (longest + 1) * disagreements < p:
            return False
    return (gap_repeat, binary_repeat) == (longest_repeat(gaps), longest_repeat(binary))


def folded_marks(gaps: Word) -> bool:
    """Compare the support of each folded difference with the marked residues."""
    p, total = len(gaps), sum(gaps)
    a = list(accumulate(gaps * 2, initial=0))
    heights = [p * a[i] - i * total for i in range(p)]
    base = min(heights)
    powers = [h - base for h in heights]
    for lag in range(1, p):
        lower, shift = divmod(lag * total, p)
        # Reduce each monomial of (z^shift - 1) F by z^p = 2.
        folded = [0] * p
        for power in powers:
            folded[(power + shift) % p] += 1 << ((power + shift) // p)
            folded[power % p] -= 1 << (power // p)
        for i, power in enumerate(powers):
            depth, residue = divmod(power, p)
            delta = a[i + lag] - a[i] - lower
            expected = (1 << (depth + delta)) - (1 << depth)
            if folded[residue] != expected or bool(folded[residue]) != bool(delta):
                return False
    return True


def cancellation() -> bool:
    """Test the prefix cancellation on four different positive origins."""
    starts = (49, 179, 51, 177)
    columns = []
    for x in starts:
        powers = []
        power = 1
        for _ in range(10):
            powers.append(power)
            power <<= v2(3 * x + 1)
            x = syracuse(x)
        columns.append(tuple(powers))
    return (
        len(set(columns)) == 4
        and all(a + b == c + d for a, b, c, d in zip(*columns))
        and sum(starts) < 2**10
        and sum(starts[:2]) == sum(starts[2:])
    )


def lifted_word(p: int) -> bool:
    """Recover a chosen excursion and isolated lifts from the resulting gaps."""
    total = (3**p).bit_length()
    residues = [-i * total % p for i in range(p)]
    base = [1 + (r < total - p) for r in residues]
    height = max(i for i in range(p) if i**50 <= p**17)
    k = max(i for i in range(p) if i**100 <= p**67)
    c = [0] * p
    c[1] = height
    i = 1
    while c[i]:
        c[i + 1] = max(0, c[i] + 1 - base[i])
        i += 1
    blocked = {r + j for r in residues[1:i] for j in (-1, 0, 1)}
    available = [r for r in range(2, 4 * k + 1, 2) if r not in blocked]
    if 4 * k >= total - p or len(available) * 2 < 3 * k:
        return False
    for r in available[:k]:
        c[residues.index(r)] = 1
    gaps = [base[i] + c[(i + 1) % p] - c[i] for i in range(p)]
    a = list(accumulate(gaps, initial=0))
    recovered = [a[i] * p - i * total for i in range(p)]
    return (
        min(gaps) > 0
        and a[p] == total
        and gcd(total, p) == 1
        and max(recovered) // p == height
        and recovered == [p * d + r for d, r in zip(c, residues)]
    )


def main() -> int:
    """Check signed laps, repeated factors, cancellation, and lifted words."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    words = list(necklaces(6 if args.quick else 7))
    cases = set()
    jumps = 0
    valid = True
    for gaps in words:
        d, losses = denominators(gaps)
        valid &= packing(losses)
        jump, tied = geometry(gaps)
        jumps += jump
        cases.add((d > 0, tied))
    checker.check(
        f'{len(words)} primitive laps, both signs and both phase cases',
        len(cases) == 4 and len(words) == (112 if args.quick else 357),
    )
    checker.check(
        f'run bound including {jumps} laps with direct low to high jumps',
        jumps == (2 if args.quick else 14),
    )
    checker.check('prime power packing and mean loss', valid)
    checker.check(
        'cyclic gap and binary repeats from lag sums', all(map(lag_runs, words))
    )
    checker.check(
        'folded coefficients and support at every lag for coprime totals',
        all(folded_marks(w) for w in words if gcd(len(w), sum(w)) == 1),
    )
    d, losses = denominators((7,) + (1,) * 20)
    checker.check(
        'period 21 repeated prime',
        d == -losses[0]
        and packing(losses)
        and [i for i, v in enumerate(losses) if v % 5 == 0] == [0, 2, 7, 9, 14, 16]
        and [i for i, v in enumerate(losses) if v % 25 == 0] == [0, 7, 14],
    )
    checker.check('ten columns from four starts', cancellation())
    checker.check('lifted gaps', all(lifted_word(p) for p in (1009, 2003)))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
