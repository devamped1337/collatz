"""Test the periodic split and the forced source residue by exact arithmetic.

Run from the repository root with the repository environment.
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15474_two_factor_inverse_rows/evidence/main.py
The full run tests all twelve-bit splits and six-bit source prefixes.
Quick mode uses eight and four bits. Both take a few seconds or less.
No finite test proves a norm limit.
"""

from fractions import Fraction
from itertools import product
from math import comb, prod

from tools import Checker, evidence_parser


def offset(bits):
    """Return 2^n times the offset of these n bits."""
    count = total = 0
    for bit in bits:
        total *= 2
        if bit:
            total += 3**count
            count += 1
    return total


def split(bits):
    """Use two phases with two bits per phase in each subblock."""
    sizes = [1, 1]
    chosen = [[], []]
    frozen = []
    for start in range(0, len(bits), 4):
        block = bits[start : start + 4]
        counts = [sum(block[phase::2]) for phase in range(2)]
        reference = [int(j // 2 < counts[j % 2]) for j in range(4)]
        side = int(sizes[0] > sizes[1])
        sizes[side] *= prod(comb(2, r) for r in counts)
        for i in range(2):
            chosen[i].extend(block if side == i else reference)
        frozen.extend(reference)
    return sizes, chosen, frozen


def check_splits(check, blocks):
    totals = [Fraction(0), Fraction(0)]
    for bits in product(range(2), repeat=4 * blocks):
        sizes, chosen, frozen = split(bits)
        weight = Fraction(9 ** bits[::2].count(0), 10 ** (2 * blocks))
        weight *= Fraction(
            2 ** sum(bits[1::2]) * 7 ** bits[1::2].count(0), 9 ** (2 * blocks)
        )
        for i in range(2):
            totals[i] += weight * 3 ** sum(bits) / sizes[i]
        if (
            offset(bits) + offset(frozen) != sum(map(offset, chosen))
            or any(sum(word) != sum(bits) for word in chosen)
            or max(sizes) > 16 * min(sizes)
        ):
            check.check('whole subblock assignment', False, str(bits))
            return
    check.check('whole subblock assignment', True, f'{2 ** (4 * blocks)} words')
    bound = 16 * (9 * Fraction(17, 18) ** 2) ** blocks
    check.check('squared expectations in (2)', all(s * s <= bound for s in totals))


def check_sources(check, n):
    """Invert the same prefix at each possible trit source class modulo nine."""
    for bits in product(range(2), repeat=n):
        count = sum(bits)
        modulus = 3 ** (count + 2)
        scale = pow(2**n, -1, modulus)
        tail = offset(bits + (1,) * 4) * pow(2 ** (n + 4), -1, modulus)
        for a in range(9):
            y = (tail + 3**count * scale * (a + 1)) % modulus
            x = y or modulus
            for bit in bits:
                if bit and x % 3 != 2:
                    check.check('admitted prefix', False, str((bits, a, y)))
                    return
                x = (2 * x - 1) // 3 if bit else 2 * x
            if x % 9 != a:
                check.check('source translation', False, str((bits, a, x)))
                return
    check.check('source translation modulo nine', True, f'{9 * 2**n} tests')


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    check_splits(check, 2 if args.quick else 3)
    check_sources(check, 4 if args.quick else 6)
    check.check(
        'two phases, ell=512 and m=64 in (2)',
        2**512 * (513**2 * 17**512) ** 32 < 18 ** (512 * 32),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
