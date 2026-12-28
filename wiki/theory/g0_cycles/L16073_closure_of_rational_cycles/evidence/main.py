"""Build and replay the finite rational cycles of L16073.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L16073_closure_of_rational_cycles/evidence/main.py
The standard library and tools suffice. Both modes take seconds or less.
Exact integer and fraction checks exercise two (--quick) or four targets,
including cancellation at five. They do not prove density.
"""

from __future__ import annotations

from fractions import Fraction as Q
from math import gcd

from tools import Checker, evidence_parser


def intercept(word: str) -> int:
    """Return the intercept multiplied by two to the length."""
    value = 0
    for i, bit in enumerate(word):
        if bit == '1':
            value = 3 * value + (1 << i)
    return value


def pairs(modulus: int) -> list[str]:
    """Keep one prefix per attainable intercept residue at each pair count."""
    words = {0: ''}
    inverse = pow(4, -1, modulus)
    for _ in range(modulus - 1):
        words = {
            (3 * value + delta) * inverse % modulus: word + pair
            for value, word in words.items()
            for delta, pair in ((1, '10'), (2, '01'))
        }
    return list(words.values())


def close(
    check: Checker,
    start: Q,
    dyadic: int,
    depth: int,
    floor: int,
    guarded: bool,
    unit: int,
    classes: tuple[int, int, int, int, int, int],
    divisor: int,
    residue: tuple[int, int],
) -> None:
    """Choose a word, then compute and check its return from scratch."""
    length, weight, modulus, nu, kappa, target = classes
    prefix = ''
    u = dyadic
    for _ in range(depth):
        prefix += str(u % 2)
        u = (3 * u + 1) // 2 if u % 2 else u // 2
    suffix = ''
    z = start
    v = unit
    for _ in range(4):
        gap = next(g for g in range(2, 6) if (2**g * v) % 9 in (4, 7))
        suffix = '1' + '0' * (gap - 1) + suffix
        v = (2**gap * v - 1) // 3
        z = (2**gap * z - 1) / 3

    blocks = pairs(modulus)
    check.check('all intercepts', len(blocks) == modulus)
    marker = max(depth + 2, weight, 4) + 1
    climb = 6 * (marker + length + 2 * modulus + floor.bit_length() + 3)
    head = prefix + '110' * climb + '1' * marker + '0'
    tail = suffix
    for j in range(1, 16385):
        if 8 * z >= 9 * floor + 5:
            z = (8 * z - 5) / 9
            tail = '110' + tail
        else:
            z = (4 * z - 1) / 3
            tail = '10' + tail
        if j & (j - 1) or z >= 3 * floor + 1:
            continue
        fixed = head + blocks[0] + tail
        h = (kappa - fixed.count('1')) % weight
        ell = 1 + (nu - len(fixed) - h - 1) % length
        front = head + '1' * h + '0' * ell
        value = intercept(front) * pow(2, -len(front), modulus) % modulus
        inverse = pow(2, -len(tail), modulus)
        slope = pow(3, tail.count('1'), modulus) * inverse
        offset = intercept(tail) * inverse
        block = next(
            pair
            for pair in blocks
            if (
                (pow(3, modulus - 1, modulus) * value + intercept(pair))
                * pow(2, -len(pair), modulus)
                * slope
                + offset
                - target
            )
            % modulus
            == 0
        )
        word = front + block + tail
        n, k = len(word), word.count('1')
        determinant = 2**n - 3**k
        x = Q(intercept(word), determinant)
        if start < x < start + Q(1, 256):
            break
    else:
        raise ArithmeticError('no approximant within the test range')

    p, q = x.as_integer_ratio()
    check.check('nonintegral and positive determinant', q > 1 and determinant > 0)
    check.check('length and weight', (n - nu) % length == (k - kappa) % weight == 0)
    check.check('intercept', (intercept(word) - target * 2**n) % modulus == 0)
    check.check('two', (p - q * dyadic) % (1 << depth) == 0)
    check.check('three', (p - q * unit) % 81 == 0)
    check.check('divisor', determinant % divisor == 0)
    a, base = residue
    check.check('other primes', gcd(q, 6 * base) == 1 and (p - q * a) % base == 0)
    y = p
    for i, bit in enumerate(word):
        if i and y == p:
            raise ArithmeticError('shorter period')
        if y % 2 != int(bit) or y < floor * q:
            raise ArithmeticError('wrong parity or floor')
        if guarded and y + q < q * ((y + q) & -(y + q)):
            raise ArithmeticError('valuation inequality')
        y = (3 * y + q) // 2 if y % 2 else y // 2
    check.check('literal return', y == p)
    print(f'floor={floor}, guarded={guarded}, M={modulus}, N={n}, K={k}')


def main() -> int:
    """Run both floor regimes and the selected residue tests."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    close(check, Q(1), -1, 5, 1, False, 5, (3, 4, 1, 0, 2, 0), 1, (0, 1))
    c = (1 - 3**4 * pow(2, -4, 25)) * 2
    close(check, Q(3), 3, 3, 3, True, 7, (20, 20, 25, 4, 4, c), 5, (2, 5))
    if not args.quick:
        close(check, Q(6), 6, 4, 3, True, 8, (12, 12, 35, 1, 0, 6), 1, (12, 35))
        close(check, Q(22, 7), 0, 0, 3, True, 1, (2, 3, 7, 1, 2, 3), 1, (0, 1))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
