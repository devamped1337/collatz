"""Check the quadratic band, endpoint residues, and a compatible word.

Run from the repository root with
uv run --no-sync python wiki/theory/g2_divergence/L16102_odd_visits_to_polynomial_bands/evidence/main.py
Allow a few seconds with Python integers and fractions and the repository
tools. Use --quick for starts below 1024 and 32 test digits instead of
8192 and 256. No check verifies the asymptotic occupancy bound or an escape.
"""

from __future__ import annotations

from fractions import Fraction as Q
from math import comb

from tools import Checker, evidence_parser


def quadratic(check: Checker) -> None:
    """Certify the three bounds for binary logarithms and the resulting rate."""
    check.check('rotation', 3**125 > 2**198 and 3**200 < 2**317)
    check.check('band width', 19**500 < 2**463 * 10**500)
    p, d, u = Q('.585'), Q('.926'), Q(1, 2000)
    check.check(
        'entropy comparison',
        2000 < 2**11 and p * (1 + d - p) + Q('14.5') * u < Q('.792'),
    )
    check.check('outside fraction', u / (1 + 2 * u) == Q(1, 2002))


def endpoints(limit: int) -> bool:
    """Test the small-endpoint decoder and the necessity of a size restriction."""
    large = {}
    collision = small = False
    for start in range(1, limit, 2):
        y = start
        power = 1
        correction = 0
        word = []
        for n in range(1, 10):
            z = 3 * y + 1
            q = z & -z
            word.append(q)
            y = z // q
            correction = 3 * correction + power
            power *= q
            residue = correction * pow(power, -1, 3**n) % 3**n
            if residue != y % 3**n:
                return False
            if y < 3**n:
                small |= y > 1 and residue == y
            elif large.setdefault(tuple(word), y) != y:
                collision = True
    return small and collision


def prescribed_prefix(length: int) -> bool:
    """Compute floors without logs and test nested lifts by forward iteration."""
    powers = [(100 * 3**j // (10 + j) ** 2).bit_length() - 1 for j in range(length + 1)]
    carry = start = 0
    for n in range(1, length + 1):
        carry = 3 * carry + 2 ** powers[n - 1]
        modulus = 2 ** (powers[n] + 1)
        previous = start
        start = (2 ** powers[n] - carry) * pow(3, -n, modulus) % modulus
        if n > 1 and start % (2 ** (powers[n - 1] + 1)) != previous:
            return False
    for y in (start, start + modulus):
        if y % 2 == 0:
            return False
        for j in range(length):
            e = powers[j + 1] - powers[j]
            if e not in (1, 2):
                return False
            y, rem = divmod(3 * y + 1, 2**e)
            if rem or y % 2 == 0:
                return False
    return True


def main() -> int:
    """Test exact constants, composition counts, and trajectory formulas."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    quadratic(check)
    length = 32 if args.quick else 256
    check.check(
        'run counts', all(comb(2 * j + 2, j) <= 4**j for j in range(1, length + 1))
    )
    check.check(
        'endpoint residues and larger collisions',
        endpoints(1024 if args.quick else 8192),
    )
    check.check(f'{length} prescribed returns', prescribed_prefix(length))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
