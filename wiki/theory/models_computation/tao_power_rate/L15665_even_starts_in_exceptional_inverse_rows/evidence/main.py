"""Compare inverse rows at all lifts with the reflected first visit sum.

Run at the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15665_even_starts_in_exceptional_inverse_rows/evidence/main.py
Add --quick for smaller examples. Both modes take a few seconds or less.
All calculations use integers. The repository tools are required.
"""

from collections import Counter
from itertools import combinations
from math import comb

from tools import Checker, evidence_parser


def inverse_counts(y, r):
    """Enumerate positive inverses by single steps, pruning infeasible counts."""
    total = even = 0
    stack = [(y, 2 * r, r)]
    while stack:
        z, steps, odds = stack.pop()
        if not steps:
            total += 1
            even += z % 2 == 0
            continue
        if odds < steps:
            stack.append((2 * z, steps - 1, odds))
        if odds and z % 3 == 2:
            stack.append(((2 * z - 1) // 3, steps - 1, odds - 1))
    return total, even


def reflected_rows(r, ell):
    """Run the reflected map up to the budgets, stopping at the first one."""
    rows = [[] for _ in range(r + 1)]
    for a in range(1, 2**r + 1, 2):
        z = a
        h = odd = 0
        while z != 1 and h <= r and odd <= ell:
            if z % 2:
                odd += 1
                z = (3 * z - 1) // 2
            else:
                h += 1
                z //= 2
        if z == 1 and h <= r and odd <= ell:
            rows[h].append(a)
    return rows


def prefix_counts(length, q):
    """Count all prefixes at all possible residues using the affine correction."""
    result = Counter()
    if length < q:
        return result
    modulus = 3**q
    factor = pow(2**length, -1, modulus)
    for ones in combinations(range(length), q):
        c = 0
        for i in ones:
            c = 3 * c + 2**i
        result[factor * c % modulus] += 1
    return result


def check_lifts(check, r, ell):
    q = r - ell
    n = 2 * r - ell
    modulus = 3**q
    rows = reflected_rows(r, ell)
    tables = {length: prefix_counts(length, q) for length in range(q - 1, n + 1)}
    scale = 3**ell * pow(2**ell, -1, 3**r)
    observed = [inverse_counts((scale * v - 1) % 3**r, r) for v in range(modulus)]
    for i in (0, 1):
        expected = [
            sum(
                tables[n - h - i][((v << h) - a) % modulus]
                for h, row in enumerate(rows)
                for a in row
            )
            for v in range(modulus)
        ]
        actual = [counts[i] for counts in observed]
        label = 'even' if i else 'full'
        check.check(f'{label} row at every lift, r={r}, l={ell}', expected == actual)
        mass = sum(len(row) * comb(n - h - i, q) for h, row in enumerate(rows))
        check.check(f'{label} binomial sum, r={r}, l={ell}', sum(actual) == mass)
    print(
        f'r={r}, l={ell}, lifts, total, even',
        modulus,
        *map(sum, zip(*observed, strict=True)),
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    cases = [(4, 1), (6, 2)] if args.quick else [(4, 1), (6, 2), (7, 3), (9, 4)]
    for r, ell in cases:
        check_lifts(check, r, ell)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
