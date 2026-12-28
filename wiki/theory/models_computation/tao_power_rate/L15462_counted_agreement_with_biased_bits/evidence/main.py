"""Integer tests for counted meetings and conditional bias sums.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15462_counted_agreement_with_biased_bits/evidence/main.py
Both modes use repository tools and take a few seconds or less.
--quick reduces the bit and difference ranges. These exact identities
do not certify the asymptotic bounds on disagreement or dilation.
"""

from collections import Counter
from itertools import product

from tools import Checker, evidence_parser


def walk(x, dates):
    count = 0
    for _ in range(dates):
        count += x % 2
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return x, count


def tie_words(check, limit):
    reduced = True
    for difference in range(2, limit + 1):
        if difference % 2 == 0:
            low, dates, target = 2, 1, difference // 2
        elif difference % 4 == 1:
            low, dates, target = 1, 2, (3 * difference + 1) // 4
        else:
            low, dates, target = 2, 2, (3 * difference - 1) // 4
        for high in range(8):
            y = low + (high << dates)
            a, i = walk(y, dates)
            b, j = walk(y + difference, dates)
            reduced &= i == j and b - a == target < difference
    check.check('fair prescriptions reduce each tie', reduced)
    check.check(
        'final tie meets with equal counts',
        all(walk(8 * i + 5, 3) == walk(8 * i + 4, 3) for i in range(limit)),
    )


def forced_ones(check, n):
    # Compare the original starts to the adjusted pair after k steps.
    correct = True
    outcomes = set()
    for k in range(1, n + 1):
        for m in range(1, 2 ** (n - k) + 1):
            x = (m << k) - 1
            correct &= walk(x, k) == (3**k * m - 1, k)
            correct &= walk(x + 1, k) == (m, 0)
            a, i = walk(3**k * m - 1, n - k)
            b, j = walk(m, n - k)
            met = walk(x, n) == walk(x + 1, n)
            outcomes.add(met)
            correct &= met == (a == b and k + i == j)
    check.check(
        'forced ones and both terminal outcomes', correct and len(outcomes) == 2
    )


def residue_test(check, n):
    size = 2**n
    agreements = set()
    correct = True
    for x, h in product(range(size), range(-8, 9)):
        first = x + 2 * size
        met = walk(first, n) == walk(first + h, n)
        agreements.add(met)
        high = first + 5 * size
        correct &= met == (walk(high, n) == walk(high + h, n))
    check.check(
        'representatives at positive and negative shifts',
        correct and len(agreements) == 2,
    )

    holds = True
    for gap, intercept in product(range(1, 11), range(-3, 4)):
        slope = 3**gap
        count = sum(
            all(
                walk(x, i)[1] == walk(slope * x + intercept, i)[1]
                for i in range(1, n + 1)
            )
            for x in range(size, 2 * size)
        )
        divisor = min(size, (slope - 1) & (1 - slope))
        holds &= count == (divisor if intercept % divisor == 0 else 0)
    check.check('length of a hold at each nonzero gap', holds)


def biases(weights, q):
    # Keep the common denominator of all prefix probabilities implicit.
    result = []
    for i in range(q):
        low = 2**i
        projected = Counter()
        for x, mass in weights.items():
            projected[x % (2 * low)] += mass
        result.append(sum(abs(projected[x] - projected[x + low]) for x in range(low)))
    return result


def dilation(check, m):
    q = m - 1
    size = 2**q
    exact = True
    examples = set()
    for numerator, denominator, shift in ((3, 7, -2), (11, 5, 3), (8, 1, 0), (1, 1, 0)):
        for mask in (0, 1, 5, 2**m - 1):
            # For Z in [i/a,(i+1)/a), floor((a Z+s)/b)=floor((i+s)/b).
            weights = Counter(
                ((i + shift) // denominator) % size
                for i in range(numerator * 2**m)
                if (i // numerator) & mask == mask
            )
            total = sum(weights.values())
            raw = biases(weights, q)
            changed = {(5 * x - 7) % size: mass for x, mass in weights.items()}
            exact &= total == numerator * 2 ** (m - mask.bit_count())
            exact &= raw == biases(changed, q)
            if numerator == denominator == 1:
                exact &= raw == [total * ((mask >> i) & 1) for i in range(q)]
            examples.update((value == 0, value == total) for value in raw)
    check.check('group restrictions and odd affine bias invariance', exact)
    check.check('fair, partial, and forced conditional biases', len(examples) == 3)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    n = 6 if args.quick else 10
    tie_words(check, 2**n)
    forced_ones(check, n)
    residue_test(check, n)
    dilation(check, n)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
