"""Check overlapping windows, sparse sums and finite parity realizations.

Run uv run --no-sync python wiki/theory/g1_tower/L15937_sparse_relations_on_finite_plateaus/evidence/main.py
from the repository root with Python and the shared tools.
Use --quick to shorten the exhaustive plateau. Both runs take a few seconds.
Exact integers test finite cases only, without proving the general count.
"""

from __future__ import annotations

from itertools import combinations, product
from math import comb

from tools import Checker, evidence_parser


def block(d: int, bit: int) -> str:
    """Compute departure bits without a logarithm approximation."""
    gap = (3**d).bit_length() - 1 - d - 2
    return '1' * d + '0' * (gap + bit)


def follow(seed: int, word: str) -> list[int]:
    """Follow the actual shortcut and check every departure."""
    path = [seed]
    for bit in word:
        x = path[-1]
        if x % 2 != int(bit):
            raise ArithmeticError('wrong departure')
        path.append((3 * x + 1) // 2 if x % 2 else x // 2)
    return path


def residue(word: str) -> int:
    """Set one new seed bit whenever the next departure disagrees."""
    x = seed = 0
    slope = 1
    for j, bit in enumerate(word):
        if x % 2 != int(bit):
            seed += 1 << j
            x += slope
        if x % 2:
            slope *= 3
            x = (3 * x + 1) // 2
        else:
            x //= 2
    return seed


def heads(d: int, bits: tuple[int, ...], prefix: str = '') -> list[int]:
    """Return actual heads and check the terminal run."""
    word = prefix
    cuts = [len(word)]
    for bit in bits:
        word += block(d, bit)
        cuts.append(len(word))
    word += '1' * (d + 1) + '0'
    path = follow(residue(word), word)
    return [path[i] for i in cuts]


def exhaustive(d: int) -> tuple[int, int]:
    """Enumerate every pair, including overlapping and adjacent windows."""
    m = 2 ** (d - 6)
    base = 3**d
    a = 2 ** len(block(d, 0))
    offsets = base - 2**d
    paths = [(bits, heads(d, bits)) for bits in product((0, 1), repeat=m)]
    pairs = hits = 0
    for k in range(1, m):
        modulus = base**k
        inverse = pow(2, -1, modulus)
        for bits, sites in paths:
            for i in range(k, m + 1):
                total = 0
                for r in range(k):
                    count = sum(bits[i - r - 1 : i])
                    total += base**r * a ** (k - 1 - r) * pow(inverse, count, modulus)
                if (offsets * total - a**k * sites[i]) % modulus:
                    raise ArithmeticError('window residue')
        for i, j in combinations(range(k, m + 1), 2):
            for u, v in product((1, 3, base // 3), (-1, -3, 2, -base // 3)):
                count = sum(
                    (u * sites[i] + v * sites[j]) % modulus == 0 for _, sites in paths
                )
                if count > 2 ** (m - k):
                    raise ArithmeticError('probability bound')
                if v == -u and count != 2 ** (m - k):
                    raise ArithmeticError('equal windows')
                pairs += 1
                hits += count
    return pairs, hits


def large_plateau() -> int:
    """Test every bounded pair for every eligible length on one actual prefix."""
    d = 12
    m = 2 ** (d - 6)
    prefix = ''.join(block(j, 0) * 2 ** (j - 6) for j in range(6, d))
    bits = tuple(i.bit_count() % 2 for i in range(m))
    sites = heads(d, bits, prefix)
    tests = 0
    for k in range(1, m):
        if (k + 1) ** 3 * comb(m - k + 1, 2) * 36 > 2**k:
            continue
        modulus = 3 ** (d * k)
        for x, y in combinations(sites[k:], 2):
            for u, v in product((1, 2, 3), (-3, -2, -1, 1, 2, 3)):
                if (u * x + v * y) % modulus == 0:
                    raise ArithmeticError('sparse cancellation')
                tests += 1
    return tests


def completion(bit: int) -> bool:
    """Lift the exponent a trit at a time, then follow a convergent seed."""
    word = block(6, bit) + '1' * 7 + '0'
    carry = 0
    for j, symbol in enumerate(word):
        if symbol == '1':
            carry = 3 * carry + 2**j
    exponent = 0
    order = 1
    modulus = 1
    for _ in range(word.count('1')):
        modulus *= 3
        for _ in range(3):
            if pow(2, exponent, modulus) == carry % modulus:
                break
            exponent += order
        else:
            raise ArithmeticError('exponent lift')
        order = 2 * (modulus // 3)
    if exponent < len(word) + 2 or 2**exponent <= carry:
        exponent += order
    seed, remainder = divmod(2**exponent - carry, modulus)
    if seed <= 0 or remainder:
        raise ArithmeticError('convergent seed')
    return follow(seed, word)[-1] == 2 ** (exponent - len(word))


def main() -> int:
    """Check both modes with the same nonempty simultaneous test."""
    quick = evidence_parser(__doc__).parse_args().quick
    checker = Checker()
    d = 8 if quick else 9
    pairs, hits = exhaustive(d)
    tests = large_plateau()
    print('depth, pairs, hits, simultaneous tests', d, pairs, hits, tests)
    checker.check('weighted pairs', pairs == (120 if quick else 1008))
    checker.check('vanishing sums', hits == (186 if quick else 16890))
    checker.check('simultaneous pair test', tests == 128520)
    checker.check('short gap completion', completion(0))
    checker.check('long gap completion', completion(1))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
