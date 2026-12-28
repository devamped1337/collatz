"""Check the bit cost, the order condition, and class weighting.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15501_power_sums_under_prefix_restrictions/evidence/main.py
The tests use integers and fractions in the repository environment.
Both modes take a few seconds or less. Quick mode uses a coarser grid
and shorter words. Neither mode tests an asymptotic error term.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import lcm, prod

from tools import Checker, evidence_parser


def divergence(i, m, p=Q(1, 2)):
    """Return two raised to m times the divergence of bias i/m from p."""
    return (Q(i, m) / p) ** i * (Q(m - i, m) / (1 - p)) ** (m - i)


def bit_grid(p, q, m, cost):
    """Check (3) with coefficient q(2p-1)^2 on the independent input."""
    coefficient = q * (2 * p - 1) ** 2
    scale = lcm(coefficient.denominator, cost.denominator)
    for i, j in product(range(m + 1), repeat=2):
        odd = i * (m - j) + (m - i) * j
        left = divergence(odd, m**2) ** scale
        right = divergence(j, m, p) ** int(m * scale * cost)
        right *= divergence(i, m) ** int(m * scale * coefficient)
        if left > right:
            return False
    return True


def classes(n):
    """Use discrepancy at most one from 4/7 and total nearest to 4n/7."""
    k = (4 * n + 3) // 7
    residues = []
    for ones in combinations(range(n), k):
        if any(abs(7 * sum(i < j for i in ones) - 4 * j) > 7 for j in range(n + 1)):
            continue
        value = sum(2**i * 3 ** (k - h) for h, i in enumerate(ones, 1))
        residues.append(value % 3**k)
    return residues


def entropy(weights):
    """Return two raised to total weight times Shannon entropy."""
    total = sum(weights)
    return Q(total**total, prod(w**w for w in weights))


def weighted(residues, q):
    counts = Counter(residues)
    z = sum(m**q for m in counts.values())
    words = [counts[v] ** (q - 1) for v in residues]
    records = Counter()
    for v, w in zip(residues, words, strict=True):
        records[v] += w
    return (
        sum(words) == z
        and records == {v: m**q for v, m in counts.items()}
        and entropy(words) ** q == z**z * entropy(records.values()) ** (q - 1)
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    m, n = (4, 9) if args.quick else (8, 14)
    upper = Q(158497, 100000)
    check.check('logarithm upper bound', 3**upper.denominator < 2**upper.numerator)
    for q, end in [(2, Q(59002, 100000)), (3, Q(58111, 100000))]:
        for p in [Q(3, 8), Q(1, 2), Q(4, 7), end]:
            check.check(f'order {q} at {p}', q * (2 * p - 1) ** 2 <= 1 - upper * p)
            if p != end:
                check.check(
                    f'bit comparison at p={p}, q={q}, grid denominator {m}',
                    bit_grid(p, q, m, Q(q, q - 1)),
                )
    check.check(
        'coefficient one on divergence fails at p=4/7 and q=2',
        4**7 * 3**4 > 7**7 and not bit_grid(Q(4, 7), 2, m, Q(1)),
    )
    residues = classes(n)
    counts = Counter(residues)
    check.check(
        f'count words and occupied classes at length {n}',
        (len(residues), len(counts), max(counts.values()))
        == ((63, 49, 3) if args.quick else (649, 505, 3)),
    )
    for q in (2, 3):
        check.check(
            f'word and record entropy identity at order {q}', weighted(residues, q)
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
