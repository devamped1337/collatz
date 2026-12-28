"""Check signed periodic references, cut locations, and digit recovery.

From the repository root run
uv run --no-sync python wiki/theory/g1_tower/L16063_periodic_pieces_at_odd_density_one/evidence/main.py
Both modes take a few seconds or less. Exact integers, fractions, and
repository tools. Use --quick for five-bit words instead of seven and
fewer grids. The checks cover finite identities, not the existence of
an infinite orbit of odd density one or the asymptotic lower bounds.
"""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import pairwise, product
from math import ceil, floor

from tools import Checker, evidence_parser


def step(x: Q, odd: int) -> Q:
    """Apply a prescribed shortcut branch."""
    return (3 * x + 1) / 2 if odd else x / 2


def fixed(word: tuple[int, ...]) -> tuple[Q, int]:
    """Return the fixed point and the unreduced period denominator."""
    image = Q(0)
    for bit in word:
        image = step(image, bit)
    denominator = 2 ** len(word) - 3 ** sum(word)
    return image * 2 ** len(word) / denominator, abs(denominator)


def recurrence(word: tuple[int, ...], cut: int, sign: int) -> bool:
    """Use signed rational starts and two independent periodic pieces."""
    n = len(word)
    target = sign * Q(5 * 3**n + 1, 5)
    x = target
    for bit in reversed(word):
        x = (2 * x - 1) / 3 if bit else 2 * x
    v = x.denominator
    if v <= 1 or x * sign <= 0:
        return False
    refs = []
    d = 1
    for piece in (word[:cut], word[cut:]):
        d *= fixed(piece)[1]
        refs.extend(fixed(piece[i:] + piece[:i])[0] for i in range(len(piece)))
    evens = 0
    z = v * d * (x - refs[0])
    for t, bit in enumerate(word):
        if x.numerator % 2 != bit or z.denominator != 1:
            return False
        x = step(x, bit)
        evens += 1 - bit
        if t + 1 == n:
            return x == target
        new = v * d * 3**evens * (x - refs[t + 1])
        correction = 2 * v * d * 3**evens * (step(refs[t], bit) - refs[t + 1])
        if correction.denominator != 1 or 2 * new != 3 * z + correction:
            return False
        if t + 1 != cut and correction:
            return False
        z = new
    return False


def grid(m: int, q: int) -> bool:
    """Test every possible cut in each rational grid neighborhood."""
    width = Q(5 * m, q)
    n = 2 * q // 5
    h, r = floor(width / 50), ceil(width / 25)
    starts = [floor(m + (i + 1) * width) - h for i in range(n)]
    shifts = [floor(j * width) for j in range(q - n)]
    if starts[0] < m or starts[-1] + shifts[-1] >= 6 * m:
        return False
    cuts = set()
    for j in range(q + 1):
        point = m + j * width
        cuts.update(range(ceil(point - width / 100), floor(point + width / 100) + 1))
    for first, last in pairwise(shifts):
        if last - first <= r:
            return False
        for s in starts:
            if any(s + first + r < cut <= s + last for cut in cuts):
                return False
    return True


def recover(samples: tuple[int, ...], digits: tuple[int, ...]) -> bool:
    """Recover the digits from the integer obtained after clearing powers of two."""
    gaps = [b - a for a, b in pairwise(samples)]
    total = sum(d * 3**s * 2 ** (samples[-1] - s) for s, d in zip(samples, digits))
    for j in range(len(samples) - 1, 0, -1):
        modulus = 2 ** gaps[j - 1]
        multiplier = 3 ** samples[j]
        digit = total * pow(multiplier, -1, modulus) % modulus
        if digit != digits[j]:
            return False
        total = (total - multiplier * digit) // modulus
    return total == digits[0]


def main() -> int:
    """Check the recurrence, sampling intervals, and final digit separation."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    n = 5 if args.quick else 7
    count = sum(
        recurrence(word, cut, sign)
        for word in product((0, 1), repeat=n)
        for cut in range(1, n)
        for sign in (-1, 1)
    )
    check.check(
        'signed words at every internal cut',
        count == 2 ** (n + 1) * (n - 1),
        str(count),
    )
    for m, q in ((5000, 31), (3840, 24), (5017, 33), (6144, 37))[
        : 2 if args.quick else 4
    ]:
        check.check(f'grid m={m}, q={q}', grid(m, q))
    for samples in ((0, 2, 5, 9), (0, 4, 7, 9)):
        count = sum(recover(samples, digits) for digits in product(range(4), repeat=4))
        check.check(f'digit recovery at {samples}', count == 4**4, str(count))
    check.check('count and recovery inequalities', 3**5 < 2**8 and 3**2 > 2**3)
    depth = 10 if args.quick else 15
    start = 2
    for b in range(1, depth + 1):
        length = sum(
            2 * (j.bit_length() - 1) + j % 2 + 1 for j in range(2**b, 2 ** (b + 1))
        )
        check.check(f'dyadic block b={b}', start < length == (4 * b + 3) * 2 ** (b - 1))
        start += length
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
