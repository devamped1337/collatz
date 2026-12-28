"""Check the bit comparison, the slope bracket, and finite word identities.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15468_entropy_in_every_ternary_class/evidence/main.py
Both modes use exact arithmetic and take a few seconds or less. The quick
mode uses a coarser probability grid and shorter words. Neither verifies
asymptotic separation, entropy rates, or dimensions.
"""

from fractions import Fraction as Q
from itertools import product

from tools import Checker, evidence_parser


def divergence(j, q, p=Q(1, 2)):
    """Return two to the power q times the divergence from bias p."""
    return (Q(j, q) / p) ** j * (Q(q - j, q) / (1 - p)) ** (q - j)


def compare(i, j, q, p, r, s):
    """Use coefficient 1-r/s and spread the product law over q^2 points."""
    odd = i * (q - j) + (q - i) * j
    left = divergence(odd, q**2) ** s
    right = divergence(j, q, p) ** (s * q) * divergence(i, q) ** ((s - r) * q)
    return left <= right


def admitted(word, y):
    for bit in reversed(word):
        y *= 2
        if bit:
            y, remainder = divmod(y - 1, 3)
            if remainder:
                return False
    return True


def words(d):
    """Check all words, all root classes, and all replacement integers."""
    cases = 0
    for word in product((0, 1), repeat=d):
        m = sum(word)
        modulus = 3**m
        powers = [i for i, bit in enumerate(word) if bit]
        value = sum(2**i * 3 ** (m - j) for j, i in enumerate(powers, 1))
        root = value * pow(2**d, -1, modulus) % modulus
        if [y for y in range(modulus) if admitted(word, y)] != [root]:
            return False

        # Keep the contribution known before each next bit.
        prefix = 0
        remaining = m
        known = []
        for i, bit in enumerate(word):
            known.append(3**remaining * prefix)
            if bit:
                prefix = 3 * prefix + 2**i
                remaining -= 1
        quotient, low = divmod(value, 2**d)
        for u in range(2**d):
            v = (u - value) % 2**d
            if u - value != v - 2**d * (quotient + (u < low)):
                return False
            for i, bit in enumerate(word):
                before = (u - known[i]) >> i
                if ((v >> i) & 1) != ((before & 1) ^ bit):
                    return False
            cases += 1
    return cases == 4**d


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    q, depth = (8, 5) if args.quick else (16, 8)
    check.check(
        'bracket the positive solution of p 3^p = 1',
        5478**10000 * 3**5478 < 10000**10000 < 5479**10000 * 3**5479,
    )
    for p, r, s in [(Q(1, 3), 4, 7), (Q(1, 2), 1, 1), (Q(8, 15), 7, 8)]:
        check.check(
            f'mark probability {r}/{s} lies in the permitted range at p={p}',
            3 ** (p.numerator * s) <= 2 ** (p.denominator * r)
            and 2**r * max(p, 1 - p) ** s <= 1,
        )
        check.check(
            f'bit inequality at p={p} on the grid of denominator {q}',
            all(compare(i, j, q, p, r, s) for i, j in product(range(q + 1), repeat=2)),
        )
    check.check(
        'a deterministic majority bit precludes marking with probability one',
        not compare(0, q, q, Q(8, 15), 1, 1),
    )
    for d in range(1, depth + 1):
        check.check(f'root, borrow, and next bit at length {d}', words(d))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
