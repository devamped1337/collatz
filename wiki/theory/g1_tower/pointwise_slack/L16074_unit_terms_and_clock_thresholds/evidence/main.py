"""Check the unit sums and ordered paths of L16074 with exact integers.

Run from the repository root with
uv run --no-sync python wiki/theory/g1_tower/pointwise_slack/L16074_unit_terms_and_clock_thresholds/evidence/main.py
The standard library and tools suffice. Both modes take seconds or less.
Test one (--quick) or three heights and two or four clock pairs. These
samples do not establish the asymptotics or the conditional implications.
"""

from __future__ import annotations

from math import gcd

from tools import Checker, evidence_parser


def split_three(value: int) -> tuple[int, int]:
    """Remove the entire power of three from a positive integer."""
    if value <= 0:
        raise ValueError(value)
    exponent = 0
    while value % 3 == 0:
        value //= 3
        exponent += 1
    return exponent, value


def unit_sums(check: Checker, height: int, denominator: int) -> None:
    """Construct three exact counts at margin one over denominator."""
    width = 2
    g = 1
    while 6 * width * denominator <= (denominator - 1) * height:
        width *= 3
        g += 1
    modulus = 3**g
    exponents = {pow(2, i, modulus): i for i in range(1, width + 1)}
    check.check(f'unit coverage at {g}', len(exponents) == width)
    threshold = 0
    power = 1
    while power < 2**height:
        power *= 3**denominator
        threshold += 1
    lower = 2 + (threshold + g - 1) // g
    reserved = (height - 1).bit_length()
    terms = [1]
    remainder = 2**height - 1 - 2**reserved
    b, m = split_three(remainder)
    while b < threshold:
        term = 2 ** exponents[m % modulus] * 3**b
        terms.append(term)
        remainder -= term
        b, m = split_three(remainder)
    check.check(f'count at {height}', len(terms) + 1 <= lower <= height)
    check.check(
        f'margin at {height}',
        gcd(m, 6) == 1 and m**denominator < 2 ** ((denominator - 1) * height),
    )
    for count in (lower, (lower + height) // 2, height):
        pieces = [2**reserved]
        while len(pieces) + len(terms) < count:
            largest = max(pieces)
            if largest == 1:
                raise ArithmeticError('ran out of powers of two')
            pieces.remove(largest)
            pieces.extend((largest // 2, largest // 2))
        row = terms + pieces
        check.check(
            f'unit equation at {height}, {count} terms',
            len(row) == count
            and 1 in row
            and all(split_three(t >> ((t & -t).bit_length() - 1))[1] == 1 for t in row)
            and sum(row) + 3**b * m == 2**height,
        )


def ordered(check: Checker, g: int, k: int, edges: int) -> None:
    """Build backwards. Recover the binary clocks by forward valuation."""
    width = 2 * 3 ** (g - 1)
    modulus = 3**g
    choices = {pow(2, i, modulus): i for i in range(k, k + width)}
    bank = 1
    steps = []
    for _ in range(edges):
        clock = choices[pow(bank, -1, modulus)]
        depth, bank = split_three((bank << clock) - 1)
        steps.append((depth, clock))
    source = bank
    total = 0
    for depth, clock in reversed(steps):
        value = 3**depth * bank + 1
        actual = (value & -value).bit_length() - 1
        if gcd(bank, 6) != 1 or depth < g or not k <= actual == clock < k + width:
            raise ArithmeticError('failed forward edge')
        total += actual
        bank = value >> actual
    label = f'g={g}, k={k}'
    check.check(f'endpoint {label}', bank == 1)
    check.check(
        f'loss {label}',
        2 ** (99 * total + edges * (k + width - 1))
        > source**100 * 3 ** (100 * g * edges),
    )


def main() -> int:
    """Check both limiting integer cutoffs and the selected constructions."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    unit_sums(check, 128, 2)
    if not args.quick:
        unit_sums(check, 512, 5)
        unit_sums(check, 1024, 50)
    for g, k in ((5, 631), (6, 465)):
        exponent = k + 2 * 3 ** (g - 1) - 1
        check.check(f'cutoff {g}', 2**exponent < 3 ** (100 * g) < 2 ** (exponent + 1))
        ordered(check, g, k, 8 if args.quick else 48)
    if not args.quick:
        ordered(check, 1, 1, 32)
        ordered(check, 7, 13, 32)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
