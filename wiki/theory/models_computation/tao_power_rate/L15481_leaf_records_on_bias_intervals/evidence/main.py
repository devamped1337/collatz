"""Check ordinary clocks and ordered records against integer inverse paths.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15481_leaf_records_on_bias_intervals/evidence/main.py
Both modes take about a second with the repository tools. Exact integer
and rational checks cover finite tables, not any asymptotic assertion.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import product

from tools import Checker, evidence_parser


def layers(root, depth, *, ordinary=False):
    rows = [[(root, 0)]]
    for _ in range(depth):
        paths = rows[-1]
        following = [(2 * e, j) for e, j in paths]
        if ordinary:
            following.extend(((e - 1) // 3, j + 1) for e, j in paths if e % 6 == 4)
        else:
            following.extend(((2 * e - 1) // 3, j + 1) for e, j in paths if e % 3 == 2)
        rows.append(following)
    return rows


def clocks(root, depth):
    ordinary = layers(root, depth, ordinary=True)
    even = int(root % 2 == 0)
    shortcut = layers(root // 2 if even else root, depth + even)
    for n in range(1, depth + 1):
        k = n + even
        pairs = Counter(
            (e, j)
            for h in range((k + 1) // 2, k + 1)
            for e, j in shortcut[h]
            if h + j == k
        )
        if pairs != Counter(ordinary[n]):
            raise ArithmeticError(('ordinary leaves and odd counts', root, n))


def word(e, length):
    bits = []
    for _ in range(length):
        bits.append(e % 2)
        e = (3 * e + 1) // 2 if e % 2 else e // 2
    return tuple(bits)


def direct(paths, length, b, prune):
    counts = Counter()
    for e, j in paths:
        if prune and e % 3 == 0:
            continue
        key = word(e, length), e % 3**b, j
        counts[key] += (Q(3, 2) if prune else 1) * 3**j
    return counts


def predicted(prefixes, length, b, prune):
    """Remove the common p^j q^(H-j) from the record mass formula."""
    counts = Counter()
    depth = max(b, int(prune))
    residues = [u for u in range(3**depth) if not prune or u % 3]
    for bits in product((0, 1), repeat=length):
        r = sum(bits)
        modulus = 3 ** (r + depth)
        inv = pow(2, -1, modulus)
        for u in residues:
            v = u
            for bit in bits:
                v = ((3 * v + 1) if bit else v) * inv % modulus
            for endpoint, i in prefixes:
                if endpoint % modulus == v:
                    key = bits, u % 3**b, i + r
                    counts[key] += Q(modulus * 3**i, len(residues))
    return counts


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    roots, depth, length, digits = (9, 5, 2, 1) if args.quick else (27, 9, 3, 2)
    tables = 0
    for root in range(1, roots + 1):
        clocks(root, depth)
        rows = layers(root, depth)
        for h, paths in enumerate(rows):
            for ell in range(min(h, length) + 1):
                for b in range(digits + 1):
                    for prune in (False, True):
                        actual = direct(paths, ell, b, prune)
                        expected = predicted(rows[h - ell], ell, b, prune)
                        if actual != expected:
                            raise ArithmeticError((root, h, ell, b, prune))
                        tables += 1
    check.check(
        'ordinary inverse paths with the extra halving at even roots',
        sorted(layers(4, 1, ordinary=True)[1]) == [(1, 1), (8, 0)],
    )
    check.check(
        'ordered record tables including both pruned lifts',
        tables == (540 if args.quick else 5508),
        str(tables),
    )
    check.check(
        'one returns in two shortcuts with first letter odd',
        direct(layers(1, 2)[2], 2, 1, True)
        == {((0, 0), 1, 0): Q(3, 2), ((1, 0), 1, 1): Q(9, 2)},
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
