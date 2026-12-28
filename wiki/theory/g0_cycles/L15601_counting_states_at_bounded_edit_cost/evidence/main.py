"""Check states per primitive cycle with exact arithmetic.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15601_counting_states_at_bounded_edit_cost/evidence/main.py
Add --quick for a small sample. Allow a few seconds locally.
These finite tests do not establish the limiting assertions.
"""

from fractions import Fraction
from itertools import product
from tools import Checker, evidence_parser


def fixed_point(word):
    """Compose the branches and solve the resulting affine equation."""
    carry = 0
    for i, bit in enumerate(word):
        if bit:
            carry = 3 * carry + 2**i
    return Fraction(-carry, 3 ** sum(word) - 2 ** len(word))


def period(word):
    """Return the first rotation that restores the original word."""
    if isinstance(word, bytearray):
        return (word + word).index(word, 1)
    return next((i for i in range(1, len(word) + 1) if word[i:] + word[:i] == word))


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    for n in range(2, (7 if args.quick else 12) + 1):
        points = set()
        words = set()
        for word in product((0, 1), repeat=n):
            if period(word) != n:
                continue
            x = fixed_point(word)
            if x.denominator != fixed_point(word[1:] + word[:1]).denominator:
                raise ArithmeticError(
                    'failed check for x.denominator == fixed_point(word[1:] + word[:1]).denominator'
                )
            if x.numerator % 2 != word[0]:
                raise ArithmeticError('failed check for x.numerator % 2 == word[0]')
            points.add(x)
            words.add(min((word[i:] + word[:i] for i in range(n))))
        checker.check(str(n), len(points) == n * len(words) > 0, str(len(points)))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
