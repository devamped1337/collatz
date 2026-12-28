"""Exact mixed phases and parity lifts for the joint sieve.

Run at the repository root with uv run --no-sync python and this file.
Quick mode checks all words through length four, full through seven.
These finite tests use the repository tools and take a few seconds.
They do not bound Fourier sums or test an asymptotic.
"""

from fractions import Fraction
from itertools import product
from math import lcm

from tools import Checker, evidence_parser


def carry(word):
    """Compose the affine branches with a common power-of-two denominator."""
    value = 0
    for j, bit in enumerate(word):
        if bit:
            value = 3 * value + (1 << j)
    return value


def phase(word, n, k, a, q, b, u):
    """Read the whole character directly from the integer carry."""
    c = carry(word)
    scale = 3 ** (k + sum(word))
    return (
        Fraction(a * c * pow(q * scale, -1, 1 << n), 1 << n)
        + Fraction(b * c * pow(scale, -1, u), u)
    ) % 1


def check_phases(word, k, a, q, b, u):
    n = len(word) + 2
    original = phase(word, n, k, a, q, b, u)
    # An auxiliary proposed total of zero permits negative backward ranks.
    for total in (sum(word), 0):
        previous = None
        for j in range(len(word) + 1):
            rank = k + total + 1 - sum(word[j:])
            modulus = 1 << (n - j)
            dyadic = a * pow(q, -1, modulus) * pow(3, -rank, modulus)
            odd = (b << j) * pow(3, -rank, u)
            angle = Fraction(dyadic, modulus) + Fraction(odd, u)
            mu = (angle + Fraction(1, 2)) % 1 - Fraction(1, 2)
            z = Fraction(3) ** rank * mu - Fraction(a, q * modulus)
            if z.denominator % 2 == 0:
                return False
            if total == sum(word):
                if lcm(q, u) % z.denominator:
                    return False
                if word[j : j + 2] == (1, 0):
                    other = word[:j] + (0, 1) + word[j + 2 :]
                    if (phase(other, n, k, a, q, b, u) - original - mu) % 1:
                        return False
            if previous is not None:
                old_mu, old_z, old_rank = previous
                correction = 3 ** word[j - 1] * mu - 2 * old_mu
                if correction not in {-2, -1, 0, 1, 2}:
                    return False
                if z != 2 * old_z + Fraction(3) ** old_rank * correction:
                    return False
            previous = mu, z, rank
    return True


def check_lifts(m, k, q):
    # Compare the arc test with direct iteration in a partial block.
    start = 11
    length = (1 << m) // 3 + 1
    actual = set()
    for i in range(length):
        x = start + 2 * q * 3**k * i
        word = []
        for _ in range(m):
            word.append(x % 2)
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        if x % 4 == 1:
            actual.add((tuple(word), i))
    predicted = set()
    modulus = 1 << (m + 2)
    for bits in product((0, 1), repeat=m - 1):
        word = (1, *bits)
        power = 3 ** sum(word)
        v = (
            ((1 << m) - carry(word) - power * start)
            * pow(q * power * 3**k, -1, modulus)
            % modulus
        )
        if v < 2 * length:
            predicted.add((word, v // 2))
    return actual == predicted


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    stop = 4 if args.quick else 7
    for a, q, b, u in [(0, 1, 2, 5), (-3, 5, 0, 1), (2, 5, 1, 5), (1, 7, 3, 25)]:
        for k in (0, 2):
            check.check(
                f'mixed phase {a}/{q}, {b}/{u}, K={k}',
                all(
                    check_phases(word, k, a, q, b, u)
                    for m in range(1, stop + 1)
                    for word in product((0, 1), repeat=m)
                ),
            )
    for q in (1, 5, 25, 35):
        for k in (0, 1):
            check.check(
                f'odd endpoint and source block for q={q}, K={k}',
                all(check_lifts(m, k, q) for m in range(1, stop + 1)),
            )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
