"""Check periodic references, endpoint integrality and normalized differences.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L15819_separate_references_for_marked_intervals/evidence/main.py
Uses shared tools, integers and exact fractions from the standard library.
No input files. Full mode covers all binary periods through nine steps,
quick mode through six. Both test partial steps and take seconds.
These finite identities do not certify the uniform estimates.
"""

from fractions import Fraction as F
from itertools import product

from tools import Checker, evidence_parser


def affine(steps):
    h = r = carry = 0
    for d, p, c in steps:
        carry = 3**p * carry + 2**h * c
        h += d
        r += p
    return h, r, carry


def fixed(steps):
    h, r, carry = affine(steps)
    return F(carry, 2**h - 3**r)


def endpoints(steps, bits):
    h, r, carry = affine(steps)
    z = fixed(steps)
    if abs(carry) > 11 * len(steps) * 2**h * 3**r or z.denominator % 2 == 0:
        return False
    if bits and carry > 3 ** len(steps) - 2 ** len(steps):
        return False
    n = len(steps)
    for i, (d, p, c) in enumerate(steps):
        if bits and z.numerator % 2 != p:
            return False
        z = (3**p * z + c) / 2**d
        if z != fixed(steps[i + 1 :] + steps[: i + 1]):
            return False
    if z != fixed(steps):
        return False
    # The second rational state uses a prescribed affine list including
    # a partial final period. Choose a nonintegral initial difference.
    path = steps + steps[: n // 2]
    h, r, _ = affine(path)
    x = z + F(2**h, 5)
    initial = x
    for d, p, c in path:
        x = (3**p * x + c) / 2**d
        z = (3**p * z + c) / 2**d
    return (x - z) * 5 == 3**r and (initial - fixed(steps)) * 5 == 2**h


def cut_check(bits):
    # Place a common mark between two arbitrary cuts and check both
    # non-Archimedean coordinate bounds after clearing differences.
    n = len(bits)
    a = n // 3
    b = n - n // 3
    ra = sum(bits[:a])
    rb = sum(bits[:b])
    start = F(2 ** (b - a), 7)
    end = F(3 ** (rb - ra), 7)
    left = 7 * F(2**a, 3**ra) * start
    right = 7 * F(2**b, 3**rb) * end
    return (
        left == right and left.numerator % 2**b == 0 and 3**ra % left.denominator == 0
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    for n in range(1, 7 if args.quick else 10):
        ok = cut = True
        for w in product((0, 1), repeat=n):
            ok &= endpoints([(1, e, e) for e in w], True)
            cut &= cut_check(w)
        checker.check(f'Fixed points at all phases of {n}-letter periods', ok)
        checker.check(f'Paired cuts through {n} letters', cut)
    pairs = [(3, 2, 0), (7, 3, 11)]
    checker.check(
        'Partial pair maps, including prescribed but illegal steps',
        all(
            endpoints(list(w), False)
            for n in range(1, 6)
            for w in product(pairs, repeat=n)
        ),
    )
    checker.check(
        'Zero, negative and positive reference starts',
        [fixed([(1, 0, 0)]), fixed([(1, 1, 1)]), fixed([(1, 1, 1), (1, 0, 0)])]
        == [0, -1, 1],
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
