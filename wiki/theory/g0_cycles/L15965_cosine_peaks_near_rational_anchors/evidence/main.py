"""Check the 88-box certificate, translated decoders and forced changes.

Run uv run --no-sync python wiki/theory/g0_cycles/L15965_cosine_peaks_near_rational_anchors/evidence/main.py
from the repository root with the shared tools. Allow a few seconds.
Use --quick for smaller decoder and rotation checks. Both modes verify
the large rational witness directly, with no floating-point logarithms.
"""

from __future__ import annotations

from collections import Counter
from itertools import combinations
from math import comb, gcd

from tools import Checker, evidence_parser


def words(s: int, p: int):
    for ones in combinations(range(s), p):
        yield tuple(int(i in ones) for i in range(s))


def numerator(word: tuple[int, ...]) -> int:
    value = 0
    for i, bit in enumerate(word):
        if bit:
            value = 3 * value + (1 << i)
    return value


def layers(s: int, p: int, d: int) -> int:
    a = s * (p + 1) * ((p << s) // (3 * d) + 3)
    ell = 4 * (100 * a * s - 1).bit_length()
    if 100 * a * s * 21**ell >= 25**ell:
        raise ArithmeticError('leakage bound')
    return ell


def certificate(checker: Checker) -> None:
    """Find a candidate with truncated input, then check the true residual."""
    s, p, m = 301994, 190537, 1941
    t = 3**p
    d = (1 << s) - t
    checker.check('strip', 4 * s < 7 * p and t > 15000000 * d > 0)
    checker.check('primitive totals', gcd(p, s) == 1)
    checker.check('layers', layers(s, p, d) == 404 and 2 * 21**4 < 25**4)
    scale = 1 << 79648
    a, b = scale, scale * t // d
    previous, u = 0, 1
    while u < 1 << 39800:
        quotient, remainder = divmod(a, b)
        a, b = b, remainder
        previous, u = u, previous + quotient * u
    v = (2 * u * t + d) // (2 * d)
    error = abs(u * t - v * d)
    checker.check('reduced witness', gcd(u, v) == 1 and u.bit_length() == 39801)
    checker.check('true error', error << 39800 < d)
    limit = 1 << 39799
    checker.check(
        'distance floor', limit < u and 2 * limit * error < d and 2 * u < 1 << 39802
    )

    one, zero = 17325, 13935
    height = 4000
    k = max(3**one, 1 << (one + zero))
    cleared = 2 * k << (2 * height)
    checker.check('rectangle', k == 1 << 31260 and cleared == 1 << 39261)
    checker.check('two centers', cleared <= limit and cleared << 39802 < 1 << 79750)
    single = 1 << (35799 + height)
    checker.check('one center', single <= limit and single << 39802 < 1 << 79750)
    boxes = (p // one + 1, (s - p) // zero + 1)
    checker.check('bin cap', boxes == (11, 8) and boxes[0] * boxes[1] == 88)
    checker.check('moment saving', 632 * 35799 - s == 22322974)

    left, right = 136500, 79800
    ones, zeros = p - left, s - p - right
    bound = (p + 1) * max(3**ones << left, 1 << (s - right))
    checker.check('padded core', (ones, zeros) == (54037, 31657) and bound << 79750 < d)
    count = (comb(ones - 1, m - 1) * comb(zeros - 1, m - 1) + m - 1) // m
    checker.check('anchor count', (1 << 22561) < count < (1 << 22562))


def decoder(checker: Checker, s: int, p: int) -> None:
    """Decode all words at every target using integer numerators over D."""
    d = (1 << s) - 3**p
    ell = layers(s, p, d)
    grid = {}
    for word in words(s, p):
        values = [numerator(word[i:] + word[:i]) for i in range(s)]
        cut = values.index(min(values))
        count = sum(word[:cut])
        units = [pow(2, -i, d) * 3**sum(word[:i]) % d for i in range(s)]
        seen = set()
        for target in range(d):
            errors = [(u * (values[0] - target) + d // 2) % d - d // 2 for u in units]
            bad = tuple(5 * abs(e) >= d for e in errors)
            corrections = []
            for i, bit in enumerate(word):
                j = (i + 1) % s
                c, rem = divmod(3**bit * errors[i] - 2 * errors[j], d)
                if rem or abs(c) > 2 or (c and not (bad[i] or bad[j])):
                    raise ArithmeticError('sparse correction')
                corrections.append(c)
            code = (bad, tuple(corrections))
            if code in seen or any(bad) != (values[0] % d != target):
                raise ArithmeticError('residual decoding')
            seen.add(code)
            integer = (values[cut] - errors[cut]) // d
            y = integer * d + units[cut] * target % d
            start = y
            for offset in range(s):
                i = (cut + offset) % s
                bit = (y + corrections[i]) % 2
                if bit != word[i] or y != values[i] - errors[i]:
                    raise ArithmeticError('parity decoding')
                y = (3**bit * y + (bit + corrections[i]) * d) // 2
            if y != start or count > p or not -1 <= integer <= (p << s) // (3 * d) + 1:
                raise ArithmeticError('record range')
            grid[target] = grid.get(target, 0) + 1
    checker.check(
        f'translated records at {s}', len(grid) == d and sum(grid.values()) == comb(s, p) * d
    )
    checker.check(f'cosine layers at {s}', ell % 4 == 0 and ell > 0)


def boxes(checker: Checker, p: int, side: int, quick: bool) -> None:
    """Use common denominator three to clear two centers in one step."""
    t = 3**p
    s = t.bit_length()
    d = (1 << s) - t
    k = 1 << (2 * side)
    margin = min(min(t * i % d, -t * i % d) for i in range(1, 5 * k + 1))
    seen = set()
    hist = Counter()
    for frame, center in (((), 3), ((1, 0), 5)):
        a = p - 8 - sum(frame)
        b = s - p - 6 - len(frame) + sum(frame)
        cores = words(14, 8)
        if quick:
            cores = ((1, 1, 1, 1, 0, 0) + w for w in words(8, 4))
        for core in cores:
            word = frame + (1,) * a + core + (0,) * b
            value = numerator(word)
            if 2 * k * abs(3 * value - center * t) >= margin:
                raise ArithmeticError('anchor separation')
            if any(s % j == 0 and word[j:] + word[:j] == word for j in range(1, s)):
                raise ArithmeticError('short period')
            r, ones = value % d, 0
            for i, bit in enumerate(word):
                key = (r, ones // side, (i - ones) // side)
                if key in seen:
                    raise ArithmeticError('repeated box')
                seen.add(key)
                hist[r] += 1
                r = ((3**bit * r + (r % 2) * d) // 2) % d
                ones += bit
            if r != value % d:
                raise ArithmeticError('rotation seam')
    count = comb(8, 4) if quick else comb(14, 8)
    checker.check(f'rotations at {p}', len(seen) == 2 * count * s)
    cap = (1 + p // side) * (1 + (s - p) // side)
    checker.check(f'peak at {p}', max(hist.values()) <= cap)


def quota(checker: Checker) -> None:
    """Compare the prefix stopping rule with actual final run starts."""
    charges = {}
    for w in words(8, 5):
        changes = [i for i, bit in enumerate(w) if bit != (w[i - 1] if i else 0)]
        free = [i for i in range(1, 8) if w[:i].count(w[i - 1]) == (3, 5)[w[i - 1]]]
        cyclic = sum(w[i] != w[i - 1] for i in range(8))
        if free != [changes[-1]] or len(changes) - 1 > cyclic:
            raise ArithmeticError('final run charge')
        charges[w] = len(changes), free[0]
    sample = ('11101001', '10100111', '11011001', '10011011')
    witness = [tuple(map(int, row)) for row in sample]
    values = [numerator(w) for w in witness]
    checker.check(
        'witness', values == [347, 797, 383, 761] and sum(values[:2]) == sum(values[2:])
    )
    checker.check(
        'forced changes',
        len(charges) == 56
        and [charges[w] for w in witness] == [(5, 7), (5, 5), (5, 7), (5, 6)],
    )


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    certificate(checker)
    quota(checker)
    decoder(checker, 8, 5)
    boxes(checker, 48, 2, args.quick)
    if not args.quick:
        decoder(checker, 10, 6)
        boxes(checker, 61, 3, False)
        boxes(checker, 77, 5, False)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
