"""Check radii, forbidden patterns, periodic starts, and shortcut followers.

Run from the repository root with
uv run --no-sync python wiki/theory/g2_divergence/L16064_exact_radii_for_thue_morse_blocks/evidence/main.py
Only the standard library and repository helpers are required. Both modes
take a few seconds or less. Full mode checks shifts through level 7, the
level-one guard to length 16, and followers to length 8. Quick mode takes
levels through 4 and lengths 10 and 4. Integer and rational arithmetic
test finite identities, without deciding infinite following.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import prod

from tools import Checker, evidence_parser

Word = tuple[int, ...]


def blocks(k: int) -> tuple[Word, Word]:
    """Generate the two blocks by digit sums."""
    word = tuple(i.bit_count() % 2 for i in range(2**k))
    return word, tuple(1 - x for x in word)


def radius(k: int, r: Fraction) -> Fraction:
    """Evaluate the proposed maximum of the unscaled deviation."""
    q = r ** (2**k)
    factor = prod(1 - r ** (2**h) for h in range(k))
    return (1 - (1 - r) * (1 - 2 * q) * factor / (1 - q)) / 2


def extrema(k: int, r: Fraction) -> bool:
    """Compare all shifts and both repeated tails with the closed formula."""
    first, second = blocks(k)
    expected = radius(k, r)
    witnesses = set()
    for tail in (first, second):
        value = (
            (1 - r) * sum(d * r**i for i, d in enumerate(tail)) / (1 - r ** len(tail))
        )
        for word in (first, second):
            z = value
            for i in reversed(range(len(word))):
                z = (1 - r) * word[i] + r * z
                error = abs(word[i] - z)
                if error > expected:
                    return False
                if error == expected:
                    witnesses.add((word, tail, i))
    return witnesses == {(first, second, 0), (second, first, 0)}


def pairing(r: Fraction, length: int) -> int:
    """Propagate all terminal series values backwards through the guard."""
    limit = radius(1, r)
    front = [('', Fraction(0), Fraction(1))]
    for _ in range(length):
        new = []
        for word, a, b in front:
            for digit in (0, 1):
                low = max(digit - limit, (1 - r) * digit + r * a)
                high = min(digit + limit, (1 - r) * digit + r * b)
                if low <= high:
                    new.append((str(digit) + word, low, high))
        front = new
    for word, _, _ in front:
        start = next((i for i, d in enumerate(word) if d != word[0]), length)
        parities = {i % 2 for i in range(start, length - 1) if word[i] == word[i + 1]}
        if len(parities) > 1 or '0111' in word or '1000' in word:
            raise ArithmeticError((r, word))
    return len(front)


def carry(word: Word) -> int:
    """Compose the numerator recurrence in base 9/8."""
    c = 0
    for i, digit in enumerate(word):
        c = 9 * c + 8**i * digit
    return c


def periodic(k: int) -> bool:
    """Compute the two fixed points from complete block carries."""
    m = 2**k
    x, y = (Fraction(carry(word), 9**m - 8**m) for word in blocks(k))
    d = 9 ** (m // 2) + 8 ** (m // 2)
    gap = y - x
    return (
        x + y == 1
        and x.denominator == y.denominator == gap.denominator == d
        and gap.numerator == prod(9 ** (2**j) - 8 ** (2**j) for j in range(k - 1))
    )


def followers(length: int) -> int:
    """Construct finite followers and check shortcut steps and nearest integers."""
    modulus = 8**length
    inverse = pow(9**length, -1, modulus)
    starts = set()
    for word in product((0, 1), repeat=length):
        residue = carry(word) * inverse % modulus
        starts.add(residue)
        m = residue + modulus
        x = 2 * m - 7
        # Use a zero tail for the real series only.
        power = (m - Fraction(carry(word), 9**length)) / 8
        for digit in word:
            error = power - round(power)
            if m != 8 * round(power) + digit or abs(error) > Fraction(1, 9):
                raise ArithmeticError((word, m, power))
            for bit in (1, 1, 0) if digit else (1, 0, 1):
                if x % 2 != bit:
                    raise ArithmeticError((word, x))
                x = (3 * x + 1) // 2 if bit else x // 2
            m += m // 8
            power *= Fraction(9, 8)
            if x != 2 * m - 7:
                raise ArithmeticError((word, m, x))
    return len(starts)


def main() -> int:
    """Run the finite comparisons in both normalizations."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    maximum = 4 if args.quick else 7
    length = 10 if args.quick else 16
    for r in map(Fraction, ('1/4', '1/2', '2/3', '8/9', '19/20')):
        check.check(
            f'extreme shifts at r={r}',
            all(extrema(k, r) for k in range(maximum + 1)),
        )
        count = pairing(r, length)
        check.check(
            f'{count} permitted words of length {length} at r={r}',
            count == (198 if args.quick else 1754),
        )
    check.check(
        'three power thresholds',
        [radius(k, Fraction(8, 9)) / 8 for k in range(3)]
        == [Fraction(1, 9), Fraction(89, 1377), Fraction(59561, 951345)],
    )
    check.check(
        'reduced periodic points and gaps',
        all(periodic(k) for k in range(1, maximum + 3)),
    )
    n = 4 if args.quick else 8
    check.check(f'all binary prefixes of length {n}', followers(n) == 2**n)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
