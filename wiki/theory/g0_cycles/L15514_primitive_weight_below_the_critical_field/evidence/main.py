"""Check primitive rotations and reversed gap windows by exact arithmetic.

From the repository root with the repository tools installed, run
uv run --no-sync python wiki/theory/g0_cycles/L15514_primitive_weight_below_the_critical_field/evidence/main.py
Use negative primitive cycles of length at most 15, or 10 with --quick.
Both modes take a few seconds or less. The window test uses mean gap
at most 3/2. No asymptotic, pressure limit, or crossing is certified.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import pairwise, product
from math import gcd

from tools import Checker, evidence_parser


def prefix_counts(limit):
    """Count words by appending a bit, then remove every proper power."""
    counts = Counter({(0, 0): 1})
    primitive = Counter()
    for n in range(1, limit + 1):
        for k in range(1, n + 1):
            if 3**k < 2**n:
                continue
            counts[n, k] = counts[n - 1, k] + counts[n - 1, k - 1]
            primitive[n, k] = counts[n, k] - sum(
                primitive[n // j, k // j]
                for j in range(2, gcd(n, k) + 1)
                if n % j == k % j == 0
            )
    return primitive


def passes(word):
    power = 1
    for i, bit in enumerate(word, 1):
        if bit == '1':
            power *= 3
        if power < 2**i:
            return False
    return True


def backward(word):
    """Trace a lap forwards and choose the ending site for x=3/2."""
    carry = 0
    for i, bit in enumerate(word):
        if bit == '1':
            carry = 3 * carry + 2**i
    start = Fraction(carry, 3 ** word.count('1') - 2 ** len(word))
    a, b = start.numerator, start.denominator
    sites = []
    for i, bit in enumerate(word):
        if a <= 0 or a % 2 != int(bit) or gcd(a, b) != 1:
            raise ArithmeticError((word, i))
        if bit == '1':
            sites.append((i, a))
            a = (3 * a - b) // 2
        else:
            a //= 2
    if a != start.numerator or gcd(b, 6) != 1:
        raise ArithmeticError(word)

    sites.reverse()
    gaps = []
    partial = [0]
    for (i, a), (j, c) in zip(sites, sites[1:] + sites[:1]):
        gap = (i - j) % len(word) or len(word)
        if 3 * c != (a << gap) + b:
            raise ArithmeticError((word, gap))
        gaps.append(gap)
        partial.append(partial[-1] + 2 * gap - 3)
    end = partial.index(min(partial))
    if any(
        2 * sum(gaps[(end - j) % len(gaps)] for j in range(1, u + 1)) > 3 * u
        for u in range(1, len(gaps) + 1)
    ):
        raise ArithmeticError((word, end))
    return b, sites, gaps, end


def windows(cycles, cutoff, divide):
    """Check the congruence, magnitude, spacing, and geometric sum."""
    modulus = 1
    length = 0
    while modulus < (cutoff if divide else cutoff**2):
        modulus *= 3
        length += 1
    groups = defaultdict(list)
    for b, sites, gaps, end in cycles:
        if b > cutoff or (divide and cutoff % b):
            continue
        m = len(gaps)
        u = tuple(gaps[i % m] for i in range(end - length, end))
        a = sites[(end - length) % m][1]
        constant = sum(3**j << sum(u[j + 1 :]) for j in range(length))
        if (a << sum(u)) + b * constant != modulus * sites[end % m][1]:
            raise ArithmeticError((u, a, b, modulus))
        slack = 3 * length - 2 * sum(u)
        if slack < 0:
            raise ArithmeticError(u)
        # Y times 2^W is (c + d sqrt(2)) times 2^floor(W).
        c, d = (4, 3) if slack % 2 else (3, 2)
        scale = b << (slack // 2)
        if max(0, a - c * scale) ** 2 > 2 * (d * scale) ** 2:
            raise ArithmeticError((u, a, b))
        groups[u].append(Fraction(a, b))

    total = collisions = 0
    for u, values in groups.items():
        total += 2 ** ((3 * length - 2 * sum(u)) // 2)
        values.sort()
        for x, y in pairwise(values):
            gap = y - x
            if gap < 1 or gap.numerator % modulus:
                raise ArithmeticError((u, x, y))
            collisions += 1
    # All slacks have the same parity, and exp(2S(3/2)) = 27/4.
    if total**2 * 2 ** (length % 2) * 4**length > 27**length:
        raise ArithmeticError((cutoff, divide, total))
    return sum(map(len, groups.values())), collisions


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    limit = 10 if args.quick else 15
    marked = Counter()
    cycles = []
    for n in range(1, limit + 1):
        for bits in product('01', repeat=n):
            k = bits.count('1')
            if 3**k < 2**n:
                continue
            word = ''.join(bits)
            if (word + word).index(word, 1) != n:
                continue
            rotations = [word[i:] + word[:i] for i in range(n)]
            if min(rotations) != word:
                continue
            count = sum(map(passes, rotations))
            if not count:
                raise ArithmeticError(word)
            marked[n, k] += count
            if 2 * n <= 3 * k:
                cycles.append(backward(word))

    check.check(
        'all primitive marks by length and weight', marked == prefix_counts(limit)
    )
    counts = sum(marked.values()), len(cycles)
    expected = (137, 46) if args.quick else (2857, 647)
    check.check(
        'all surviving marks and cycles in the gap test',
        counts == expected,
        str(counts),
    )
    for divide in (True, False):
        cutoffs = (1, 2, 115, 217, 2465, 26281, 3**limit)
        result = [windows(cycles, cutoff, divide) for cutoff in cutoffs]
        if divide:
            expected = (
                [2, 2, 5, 11, 4, 2, 2] if args.quick else [2, 2, 5, 11, 44, 202, 2]
            )
            pairs = [1, 1, 0, 1, 0, 0, 0]
        else:
            expected = (
                [2, 2, 10, 19, 41, 46, 46]
                if args.quick
                else [2, 2, 12, 22, 97, 408, 647]
            )
            pairs = [1, 0, 0, 0, 0, 0, 0]
        check.check(
            'divisibility windows' if divide else 'cutoff windows',
            result == list(zip(expected, pairs)),
            str(result),
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
