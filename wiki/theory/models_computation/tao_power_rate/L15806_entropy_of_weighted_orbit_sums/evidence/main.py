"""Check digit entropies, powers and rational inequalities.

Run from the repository root with the shared tools package.
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15806_entropy_of_weighted_orbit_sums/evidence/main.py
Uses integers, exact fractions and rational bounds for logarithms.
Both modes take a few seconds or less. The full run tests 512 starts
and odd residues below 240. The quick run reduces both limits.
Finite tests do not establish the uniform estimates.
"""

from collections import Counter
from fractions import Fraction as Q
from math import prod

from tools import Checker, evidence_parser


def ln_small(z):
    """Enclose log(z) for 1 <= z <= 2 by the atanh series."""
    if not 1 <= z <= 2:
        raise ValueError('log argument')
    w = Q(z - 1, z + 1)
    lo = 2 * sum(w**i / i for i in range(1, 82, 2))
    err = 2 * w**83 / (83 * (1 - w**2))
    return lo, lo + err


LN2LO, LN2HI = ln_small(2)


def minus_log(t):
    """Bounds for -log2(t) with 0 < t <= 1."""
    if not 0 < t <= 1:
        raise ValueError('probability')
    e = 0
    while t < 1:
        t *= 2
        e += 1
    lo, hi = ln_small(t)
    return e - hi / LN2LO, e - lo / LN2HI


def entropy(t):
    return tuple(
        t * a + (1 - t) * b for a, b in zip(minus_log(t), minus_log(1 - t), strict=True)
    )


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def path(x, n):
    seq = []
    for _ in range(n):
        seq.append(x)
        x = step(x)
    return seq


def product_of_counts(items):
    return prod(a**a for a in Counter(items).values())


def variation(seq):
    """Raise two to the sample size times each digit entropy."""
    n = len(seq)
    if n < 2 or len(set(seq)) != n:
        return False
    shifted = seq[:]
    codes = [0] * n
    last_count = n**n
    last_gain = None
    rises = Q(1)
    for i in range(max(seq).bit_length()):
        codes = [u + (v % 2) * 2**i for u, v in zip(codes, shifted, strict=True)]
        shifted = [step(v) for v in shifted]
        count = product_of_counts(u % (2 << i) for u in seq)
        if count != product_of_counts(codes):
            return False
        gain = Q(last_count, count)
        if last_gain is not None and gain > last_gain:
            rises *= gain / last_gain
        last_gain = gain
        last_count = count
    return last_count == 1 and rises <= Q(n**n, (n - 1) ** (n - 1))


def valuation(n):
    if n == 0:
        raise ValueError('zero')
    return (n & -n).bit_length() - 1


def shifts(bound):
    """Negative powers are taken modulo 2^40."""
    number = 0
    for exponent in (-129, -64, -12, -1, 1, 2, 6, 2**17, 7 * 2**21):
        for a in range(1, bound, 2):
            for b in range(a + 4, bound, 4):
                d = pow(b, exponent, 1 << 40) - pow(a, exponent, 1 << 40)
                if not d or valuation(d) != valuation(exponent) + valuation(b - a):
                    return False, number
                number += 1
    return True, number


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    checker.check('Rational logarithm bracket', Q(2, 3) < LN2LO <= LN2HI < Q(7, 10))
    checker.check('Hundredth powers for log2(3)', 2**158 < 3**100 < 2**159)
    checker.check(
        'Entropy and slope bounds in the mixed sum estimate',
        Q(100, 158) < Q(633, 1000)
        and Q(633, 367) < Q(173, 100)
        and Q(173, 100) ** 5 < 2**4
        and Q(633, 1000) * Q(4, 5) < Q(52, 100)
        and Q(266, 1000) ** 2 * 3 / (4 * (1 - Q(266, 1000) ** 2)) < Q(6, 100),
    )
    checker.check(
        'Absolute surplus for arbitrary numbers of summands',
        Q(100, 94) * (1 + Q(52, 94)) * Q(6, 11) < Q(91, 100)
        and 2 - Q(100, 94) - Q(91, 100) > Q(2, 100)
        and Q(98, 100) / 12 > Q(100, 94) - 1,
    )
    for q, v, a, cost, gap, gamma in (
        (Q(5, 8), Q(93, 100), Q(48, 100), Q(367, 1000), Q(19, 100), Q(20, 1000)),
        (Q(3, 5), Q(945, 1000), Q(40, 100), Q(308, 1000), Q(17, 100), Q(13, 1000)),
    ):
        _, hi = entropy(v)
        lo, _ = entropy(2 * v * (1 - v))
        checker.check(
            f'Odd fraction {q}, cap and endpoint',
            hi < cost < 1 + Q(975, 1000) - 1 / q
            and lo - hi > gap > a * (v - Q(1, 2)) - a**2 / 8,
        )
        checker.check(
            f'Odd fraction {q}, sum of the linear bounds',
            a * (q - Q(1, 2)) / 2 - a**2 / 24 > gamma,
        )
    checker.check(
        'Tail of the odd digit profile',
        1 - (LN2HI / 20) ** 2 > Q(102, 100) * Q(975, 1000),
    )
    nmax = 64 if args.quick else 512
    length = 26 if args.quick else 70
    ok = True
    for x in range(1, nmax + 1):
        seq = []
        for y in path(x, length):
            if y in seq:
                break
            seq.append(y)
        ok &= variation(seq)
    checker.check(f'Endpoint loss and parity coding on {nmax} distinct segments', ok)
    ok, tested = shifts(36 if args.quick else 240)
    checker.check(f'Power identities on {tested} congruent odd input pairs', ok)
    n = 19
    for seq, label in [
        (path(1 << n, n), 'successive halvings'),
        ([x + 1 for x in path((1 << n) - 1, n)], 'shifted all-odd segment'),
    ]:
        checker.check(
            f'Only 2N-1 products for {label}',
            len(set(seq)) == n and len({x * y for x in seq for y in seq}) == 2 * n - 1,
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
