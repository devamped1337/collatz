"""Check the ordered intercept and the bit and residue transitions.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15792_positive_first_integers_on_inverse_paths/evidence/main.py
from the repository root. Use --quick for shorter words and fewer levels.
Both modes use exact arithmetic and the shared tools.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def residue(x: Fraction, modulus: int) -> int:
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def step(x: Fraction) -> tuple[int, Fraction]:
    bit = residue(x, 2)
    return bit, (3**bit * x + bit) / 2


def paths(n: int) -> int:
    count = 0
    rows = ((1, 0), (-1, 1), (0, -4), (2, Fraction(1, 9)))
    seen = {}
    for word in product((0, 1), repeat=n):
        for v in (Fraction(1), Fraction(1, 3), Fraction(7, 9)):
            u = v
            for b in reversed(word):
                u = (2 * u - b) / 3**b
            r = residue(u, 2**n)
            if seen.setdefault(r, word) != word:
                raise ValueError((word, r))
            for degree, shift in rows:
                x, y = u, Fraction(3) ** degree * u + shift
                base = Fraction(r)
                other = Fraction(3) ** degree * base + shift
                d = degree
                for bit in word:
                    j, x = step(x)
                    i, y = step(y)
                    p, base = step(base)
                    q, other = step(other)
                    d += i - j
                    diff = Fraction(3) ** d * (x - base)
                    if (j, p, q) != (bit, bit, i) or y - other != diff:
                        raise ValueError((word, v, degree, shift))
                if x != v:
                    raise ValueError((word, x))
                count += 1
    return count

def transitions(k: int) -> int:
    count = 0
    for d in range(1, k + 1):
        for a in range(-3**d, 3**d + 1):
            moves = []
            for x in (Fraction(4, 3), Fraction(7, 3)):
                j, low = step(x)
                i, high = step(3**d * x + a)
                level = d + i - j
                updated = high - 3**level * low
                moves.append(i - j)
                target = 3**i * a + i - 3**level * j
                if updated.denominator != 1 or 2 * updated != target:
                    raise ValueError((d, a, x))
                if level:
                    recovered = 2 * updated - i + 3**level * j
                    if (2 * updated - i) % 3**i or recovered / 3**i != a:
                        raise ValueError((level, updated))
                count += 1
            if sum(moves):
                raise ValueError((d, a, moves))
    return count


def densities(k: int) -> Fraction:
    prev = [Fraction(1)]
    for d in range(1, k + 1):
        m = 3**d
        period = 2 * 3 ** (d - 1)
        cur = [Fraction(0)] * m
        for gap in range(1, period + 1):
            prob = Fraction(2 ** (period - gap), 2**period - 1)
            for t, weight in enumerate(prev):
                a = (1 + 3 * t) * pow(2, -gap, m) % m
                cur[a] += 3 * prob * weight
        for a, weight in enumerate(cur):
            even = cur[2 * a % m]
            odd = 3 * prev[((2 * a - 1) // 3) % len(prev)] if a % 3 == 2 else 0
            if even + odd != 2 * weight:
                raise ValueError((d, a))
        prev = cur
    return sum(prev)


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    n, k = (5, 3) if args.quick else (8, 5)
    checker.check('inverse words and ordered slopes', paths(n) == 12 * 2**n)
    samples = 2 * (3 ** (k + 1) - 3 + k)
    checker.check('moves and incoming rows', transitions(k) == samples)
    checker.check('reverse bits and trits', densities(k) == 3**k)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
