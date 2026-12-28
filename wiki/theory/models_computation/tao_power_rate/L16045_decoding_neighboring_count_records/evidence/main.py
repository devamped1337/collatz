"""Check both parity decoders and mean squared trit bias on complete binary periods.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16045_decoding_neighboring_count_records/evidence/main.py
Use exact integers and fractions with tools. Check lengths through 10 (quick 7)
and ternary credits zero to two. Allow a few seconds. No asymptotic test.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from itertools import pairwise

from tools import Checker, evidence_parser


def advance(x: int, n: int) -> tuple[int, int]:
    """Read the final site and odd count."""
    j = 0
    for _ in range(n):
        j += x % 2
        x = (3 * x + 1 if x % 2 else x) // 2
    return x, j


def bias(n: int, d: int, intercept: int, credit: int) -> Fraction:
    """Compute the mean squared character by grouping all words."""
    cells = defaultdict(lambda: [0, 0, 0])
    for z in range(1 << n):
        x, p = advance(3**d * z + intercept, n)
        y, q = advance(z, n)
        p += d
        relation = x - 3 ** (p - q) * y if p >= q else y - 3 ** (q - p) * x
        # The lower initial row gives the same bias at every order change.
        modulus = 3 ** (q + credit)
        offset = (y - pow(2, -n, 3 * modulus) * 3**q * z) % (3 * modulus)
        trit, residue = divmod(offset, modulus)
        cells[p, q, relation, residue][trit] += 1
    total = Fraction()
    for a, b, c in cells.values():
        total += Fraction(a * a + b * b + c * c - a * b - a * c - b * c, a + b + c)
    return total / (1 << n)


def decode(upper: int, lower: int, gap: int, n: int) -> tuple[int, int]:
    """Keep the final intercept only modulo 3^n."""
    x, k = advance(upper, n)
    y, j = advance(lower, n)
    first = upper - 3**gap * lower
    last = (x - 3 ** (gap + k - j) * y) % 3**n
    numerator = ((last << n) - 3**k * first) % 3**n
    high = -pow(3, -k, 1 << n) * numerator % (1 << n)
    low = pow(3, -gap, 1 << n) * (high - first) % (1 << n)
    return high, low


def main() -> int:
    """Run the finite comparisons."""
    args = evidence_parser(__doc__).parse_args()
    top = 7 if args.quick else 10
    check = Checker(quiet=True)
    for d, intercept in ((0, 1), (1, -1), (3, 17), (4, -80)):
        for credit in range(3):
            values = [bias(n, d, intercept, credit) for n in range(top + 1)]
            check.check(f'bias {d} {credit}', all(a >= b for a, b in pairwise(values)))
    count = 0
    for n in range(1, top + 1):
        for intercept in (-31, 0, 19):
            for z in range(1, 1 << n):
                upper = 3 ** (2 * n) * z + intercept
                high, low = decode(upper, z, 2 * n, n)
                check.check(
                    f'block {n} {z} {intercept}', high == upper % (1 << n) and low == z
                )
                count += 1
    check.check('all lower residues except zero', count == 3 * ((2 << top) - 2 - top))
    print('Last length, decodes', top, count)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
