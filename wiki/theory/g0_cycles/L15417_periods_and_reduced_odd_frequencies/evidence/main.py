"""Check period labels and lattice strips in the proof of L15417.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15417_periods_and_reduced_odd_frequencies/evidence/main.py
Both modes use exact integers, fractions, and the repository tools.
Allow a few seconds. Small examples test the counting reductions, not
the infinite estimates or any external input.
"""

from bisect import bisect_left
from fractions import Fraction as Q
from itertools import product
from math import gcd

from tools import Checker, evidence_parser


def fixed(bits):
    count = 0
    carry = 0
    for i in reversed(range(len(bits))):
        if bits[i]:
            carry += 2**i * 3**count
            count += 1
    return Q(carry, 2 ** len(bits) - 3**count)


def labels(check, limit):
    valid = True
    same = True
    strict = set()
    count = 0
    for length in range(1, limit + 1):
        for bits in product((0, 1), repeat=length):
            if not any(bits):
                continue
            count += 1
            start = fixed(bits)
            x = start
            odd = 0
            for n in range(1, length + 1):
                bit = x.numerator % 2
                valid &= bits[n - 1] == bit
                x = (3**bit * x + bit) / 2
                odd += bit
                if x == start:
                    break
            valid &= x == start and bits[:n] * (length // n) == bits
            u = sum(bits)
            c = length // gcd(length, u)
            valid &= n % c == 0 and Q(odd, n) == Q(u, length)
            same &= start == fixed(bits * 2)
            if c < n < length:
                strict.add(start > 0)
    check('every marked nonzero word visited', count == 2 ** (limit + 1) - 2 - limit)
    check('actual first returns and reduced frequencies', valid)
    check('repeating preserves the fixed point', same)
    check('three distinct lengths at both signs', len(strict) == 2)


def strip(check, limit, scale):
    """Use r=ln(2)/scale and test membership without floating point."""
    powers = [3 ** (i * scale) for i in range(limit + 1)]
    pairs = []
    for j in range(1, limit + 1):
        i = bisect_left(powers, 1 << (scale * j - 1))
        if powers[i] <= 1 << (scale * j + 1):
            pairs.append((j, i))
    area = line = origin = True
    shapes = set()
    primitive = 0
    for end, (j, i) in enumerate(pairs):
        primitive += gcd(j, i) == 1
        if primitive > 1:
            origin &= 3 ** (scale * (primitive - 1)) <= 2 ** (4 * j)
        # Test all contiguous groups with at least three points.
        for begin in range(end - 1):
            a, b = pairs[begin]
            h = gcd(j - a, i - b)
            v, w = (j - a) // h, (i - b) // h
            rank_one = all(
                v * (y - b) == w * (x - a) for x, y in pairs[begin + 1 : end]
            )
            shapes.add(rank_one)
            size = end - begin + 1
            if rank_one:
                line &= size <= h + 1 and 0 <= w <= v
                line &= (
                    2 ** (scale * h * v - 2)
                    <= 3 ** (scale * h * w)
                    <= 2 ** (scale * h * v + 2)
                )
            else:
                area &= 3 ** (scale * (size - 2)) <= 2 ** (4 * (j - a))
    check(f'both strip cases, scale {scale}', len(shapes) == 2)
    check(f'translated strip area, scale {scale}', area)
    check(f'primitive line direction, scale {scale}', line)
    check(f'origin and primitive pairs, scale {scale}', primitive > 1 and origin)


def exponents(check):
    rho = Q(197, 390)
    target = Q(193, 390)
    check('strip and Fourier terms', 1 - rho == target == Q('.015') + Q('.95') * rho)
    check(
        'smaller term and final cutoff',
        Q('.0295') + Q('.85') * rho < Q('.46') < target < Q('.495'),
    )
    kappa = Q('13.3')
    gamma = Q('.000026')
    bound = Q('.99998')
    check(
        'translated strip exponents',
        max(1 - gamma, (kappa - gamma) / (1 + kappa)) < bound,
    )
    for a, sigma, tau, printed in (
        ('.5346', '.93523', '.967', '.999973058'),
        ('.53', '.9433', '.961', '.999922986'),
    ):
        check(
            f'gap count at {a}',
            2 * Q(a) * Q(sigma) + gamma * Q(tau) == Q(printed) < bound,
        )
        check(f'low visits at {a}', 2 * Q(a) - Q(1, 2) < bound)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    labels(checker.check, 12 if args.quick else 14)
    for scale in (4, 8):
        strip(checker.check, 192 if args.quick else 512, scale)
    exponents(checker.check)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
