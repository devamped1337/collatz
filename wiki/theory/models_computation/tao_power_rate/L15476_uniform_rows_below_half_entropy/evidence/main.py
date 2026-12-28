"""Check the entropy comparison and ternary source shift in L15476.

Run from the repository root with uv run --no-sync python and this file.
The repository tools are required. Use exact rational and integer arithmetic.
Both modes take a few seconds or less. The quick option shortens the words.
No asymptotic bound, conditional moment, or density regularity is checked.
"""

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def entropy_check(check):
    """Compare the two bounds at B = 258 after removing logarithms."""
    bound = (
        2
        * Fraction(22, 7)
        * Fraction(68, 25)
        * (Fraction(3 * 258, 16) + Fraction(1, 12))
    )
    check.check(
        'binomial entropy at the grid spacing', Fraction(256, 243) ** 129 > bound
    )
    check.check('derivative comparison', Fraction(1, 516) < Fraction(13, 1024))
    check.check('full word moment at the shorter test length', 17 * 3**16 < 4**16)


def follow(root, word):
    """Evaluate inverse branches without using the offset formula."""
    for bit in word:
        root *= 2
        if bit:
            if root % 3 != 1:
                return None
            root = (root - 1) // 3
    return root


def source_classes(word, depth):
    """Compare every endpoint fibre with both affine and forced-word cosets."""
    m = len(word)
    positions = [i for i, bit in enumerate(word, 1) if bit]
    count = len(positions)
    width = 3**depth
    modulus = 3 ** (count + depth)
    unit = pow(2, -m, modulus)
    offset = sum(3**j * pow(2, -i, modulus) for j, i in enumerate(positions))
    fibres = {}
    for root in range(1, modulus + 1):
        leaf = follow(root, word)
        if leaf is not None:
            fibres.setdefault(leaf % width, []).append(root % modulus)
    forced = [
        root % modulus
        for root in range(1, modulus + 1)
        if follow(root, word + (1,) * depth) is not None
    ]
    if len(forced) != 1:
        return False
    for u in range(width):
        predicted = (offset + 3**count * unit * u) % modulus
        shifted = (forced[0] + 3**count * unit * (u + 1)) % modulus
        if fibres.get(u) != [predicted] or shifted != predicted:
            return False
    return True


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    entropy_check(check)
    for length in range(5 if args.quick else 8):
        for depth in range(4):
            check.check(
                f'leaf and forced root for {length} bits and {depth} trits',
                all(
                    source_classes(word, depth)
                    for word in product((0, 1), repeat=length)
                ),
            )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
