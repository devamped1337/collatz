"""Check the boundary counts by two recurrences and by strict records.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15420_the_law_of_the_balancing_field/evidence/main.py
The full run takes a few seconds with integer arithmetic and the repository
tools. The quick run reduces both length cutoffs. These tests do not check
the local limit or distributional convergence.
"""

from collections import Counter
from itertools import product
from math import comb

from tools import Checker, evidence_parser


def ballot(limit, check):
    """Compare a last-bit recurrence with the length derivative of the series."""
    counts = Counter({(0, 0): 1})
    for n in range(1, limit + 1):
        for k in range(n + 1):
            if 3**k > 2**n:
                counts[n, k] = counts[n - 1, k] + counts[n - 1, k - 1]
            rhs = sum(
                comb(m, j) * counts[n - m, k - j]
                for m in range(1, n + 1)
                for j in range(1, min(k, m) + 1)
                if 3**j > 2**m
            )
            if n * counts[n, k] != rhs:
                check.check(f'differentiated identity at length {n}, weight {k}', False)
                return counts
    check.check(f'differentiated identity through length {limit}', True)
    return counts


def records(limit, counts, check):
    """Count all strict records by length and weight without testing prefixes."""
    hits = Counter({(0, 0): 2**limit})
    for word in product((0, 1), repeat=limit):
        n_max = k_max = k = 0
        for n, bit in enumerate(word, 1):
            k += bit
            if 3 ** (k - k_max) > 2 ** (n - n_max):
                hits[n, k] += 1
                n_max, k_max = n, k
    check.check(
        f'strict record counts through length {limit}, including the empty word',
        hits
        == Counter(
            {(n, k): c * 2 ** (limit - n) for (n, k), c in counts.items() if n <= limit}
        ),
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    counts = ballot(24 if args.quick else 48, check)
    records(10 if args.quick else 16, counts, check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
