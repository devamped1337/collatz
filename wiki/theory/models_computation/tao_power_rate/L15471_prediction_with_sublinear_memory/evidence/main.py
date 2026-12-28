"""Check binary appending and the finite subtraction inequality.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15471_prediction_with_sublinear_memory/evidence/main.py
Both modes use integers and fractions and take a few seconds or less.
Quick mode uses shorter words. These tests concern the exact finite
identities and independent inputs only. They give no asymptotic rate.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, prod

from tools import Checker, evidence_parser


def orbit(x, length):
    word = []
    for _ in range(length):
        bit = x % 2
        word.append(bit)
        x = (3 * x + 1) // 2 if bit else x // 2
    return tuple(word), x


def representatives(d):
    return {orbit(x, d)[0]: x for x in range(2**d)}


def appended(length, tables):
    cases = 0
    for x in range(2**length):
        word, _ = orbit(x, length)
        for j in range(1, length):
            d = length - j
            prefix, y = orbit(x % 2**j, j)
            k = sum(prefix)
            numerator = sum(
                2**i * 3 ** sum(prefix[i + 1 :]) for i in range(j) if prefix[i]
            )
            if prefix != word[:j] or 2**j * y != 3**k * (x % 2**j) + numerator:
                return False
            z = tables[d][word[j:]]
            u = (z - y) * pow(3**k, -1, 2**d) % 2**d
            for m in range(j + 1):
                upper = (x % 2**j) >> m
                if (x >> m) != upper + 2 ** (j - m) * u:
                    return False
                cases += 1
    return cases == 2**length * sum(j + 1 for j in range(1, length))


def weight(word, state):
    """Return the numerator of the probability with denominator 8^d."""
    value = 1
    for i, bit in enumerate(word):
        value *= 5 if bit == (i + state) % 2 else 3
        state ^= bit
    return value


def compare(words, integers, state, table, coefficient):
    """Exponentiate (6) after clearing the uniform pair denominator."""
    d = len(words[0])
    m, n = len(words), len(integers)
    pairs = m * n
    counts = Counter((table[word] - u) % 2**d for word in words for u in integers)
    output = Q(2**d, pairs) ** pairs * prod(v**v for v in counts.values())
    loss = Q(8**d, m) ** pairs / prod(weight(word, state) for word in words) ** n
    source = Q(2**d, n) ** pairs
    return output**3 <= loss**3 * source**coefficient


def subtraction(d, table):
    grid = [range(1), range(1, 2**d // 3 + 2), range(2**d)]
    cases = 0
    for state in (0, 1):
        if sum(weight(w, state) for w in table) != 8**d:
            return False
        for k in range(d + 1):
            words = [w for w in table if sum(w) == k]
            if len(words) != comb(d, k):
                return False
            for integers in grid:
                if not compare(words, integers, state, table, 1):
                    return False
                cases += 1
    return cases == 6 * (d + 1)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    length, depth = (6, 3) if args.quick else (10, 6)
    tables = {d: representatives(d) for d in range(1, length)}
    check.check(
        'all parity words have unique representatives',
        all(set(tables[d]) == set(product((0, 1), repeat=d)) for d in tables),
    )
    for size in range(2, length + 1):
        check.check(f'append at all cuts, length {size}', appended(size, tables))
    check.check('the predictor fits at a = 1/3', 5**3 <= 2 * 4**3)
    for d in range(1, depth + 1):
        check.check(
            f'subtraction with a two-state predictor, length {d}',
            subtraction(d, tables[d]),
        )
    check.check(
        'dropping the source deficit fails on a deterministic bit',
        not compare([(0,)], range(1), 0, tables[1], 0),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
