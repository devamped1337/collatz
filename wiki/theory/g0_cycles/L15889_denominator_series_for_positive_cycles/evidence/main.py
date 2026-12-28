"""Check the boundary tests and the series factorization in L15889.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15889_denominator_series_for_positive_cycles/evidence/main.py
Use integers in the repository environment for every word through length 12,
or 8 with --quick. Allow a few seconds. The tests cover the lower cutoff 1/3,
the upper range [3/5, 5/8], and strict records at slope 3/5. They do not
establish the asymptotic estimates or convergence of the series.
"""

from collections import Counter
from itertools import accumulate, product
from math import lcm

from tools import Checker, evidence_parser


def boundaries(word, low):
    """List each completed block with its length and weight up to that point."""
    last = 0
    for i, j in enumerate(accumulate(word), 1):
        level = 5 * j - 3 * i
        if not low or level < last:
            yield i, j
            last = level


def deficit(i, j, low):
    return i - 3 * j if low else 5 * j - 3 * i


def cut(word, low, check):
    """Choose the cut using the actual density, then test two laps at the cutoff."""
    n = len(word)
    k = sum(word)
    score = [n * sum(word[:i]) - k * i for i in range(n)]
    if low:
        records = [
            i
            for i in range(n)
            if all(
                5 * sum((word * 2)[n + i - r : n + i]) < 3 * r for r in range(1, n + 1)
            )
        ]
        origin = max(records, key=score.__getitem__)
    else:
        origin = score.index(min(score))
    bits = (word[origin:] + word[:origin]) * 2
    scale, bound = (5, 3) if low else (8, 5)
    past = list(accumulate(reversed(bits)))
    check.check(
        'past at the chosen cut',
        all(scale * j <= bound * r for r, j in enumerate(past, 1)),
    )
    complete = dict(boundaries(bits, low))
    if low:
        expected = {i for i in range(1, 2 * n + 1) if (origin + i) % n in records}
        check.check('renewals equal strict past records', complete.keys() == expected)

    partial = ties = u = weight = 0
    for i, j in enumerate(accumulate(bits), 1):
        if i in complete:
            u, weight = i, j
            check.check('test at each boundary', deficit(i, j, low) >= 0)
        else:
            length = i - u
            check.check('partial block weight', 5 * (j - weight) >= 3 * length)
            check.check(
                'deficit before the partial block',
                5 * (u - 3 * weight) >= 4 * length - 5,
            )
            partial += 1
            ties += 5 * (j - weight) == 3 * length
    return partial, ties


def series(maximum, low, check):
    """Compare direct list counts with the logarithm projected by final deficit."""
    scale = lcm(*range(1, maximum + 1))
    q = Counter({(0, 0): 1})
    log_q = Counter()
    cuts = partial = ties = rejected = 0
    for n in range(1, maximum + 1):
        for word in product((0, 1), repeat=n):
            k = sum(word)
            eligible = 0 < 3 * k <= n if low else 3 * n <= 5 * k and 8 * k <= 5 * n
            if eligible:
                p, t = cut(word, low, check)
                partial += p
                ties += t
                cuts += 1

            blocks = list(boundaries(word, low))
            if not blocks or blocks[-1][0] != n or deficit(n, k, low) < 0:
                continue
            log_q[n, k] += scale // len(blocks)
            if all(deficit(i, j, low) >= 0 for i, j in blocks):
                q[n, k] += 1
            else:
                rejected += 1

        # Differentiate q = exp(log q) in the length variable.
        for k in range(n + 1):
            coefficient = sum(
                i * mass * q[n - i, k - j] for (i, j), mass in log_q.items()
            )
            check.check(
                f'series coefficient at {n}, {k}', coefficient == n * scale * q[n, k]
            )
    return cuts, partial, ties, rejected


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    maximum = 8 if args.quick else 12
    totals = [series(maximum, low, check) for low in (True, False)]
    print('Cuts, partial blocks, tied levels, earlier failed tests by range', totals)
    expected = [(97, 364, 0, 27), (66, 0, 0, 103)]
    if not args.quick:
        expected = [(1425, 10842, 456, 500), (276, 0, 0, 1345)]
    check.check('both grids and incomplete boundary tests', totals == expected)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
