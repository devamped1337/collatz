"""Compare direct iteration with a count after removing the prescribed bits.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15534_merging_after_prescribed_bits/evidence/main.py
The repository tools and integer arithmetic suffice. Allow a few seconds.
The quick run shortens the grid but keeps the two merger examples.
No finite grid checks the asymptotic estimates.
"""

from collections import Counter
from math import comb

from tools import Checker, evidence_parser


def state(x, steps):
    """Use the same branches also at signed prefix representatives."""
    count = 0
    for _ in range(steps):
        if x % 2:
            x = (3 * x + 1) // 2
            count += 1
        else:
            x //= 2
    return x, count


def sample(j, u, length, r):
    """Enumerate all continuations in a class and compare the two tests."""
    t = j + length
    n = t + length
    tracks = [(a, b) for a in range(u + 1) for b in range(-(1 << u), (1 << u) + 1)]
    prefix = []
    for a, b in tracks:
        site, odds = state(3**a * r + b, j)
        prefix.append((site, odds + a))
    counts = [i for _, i in prefix]
    if r == 0 or j <= u + 1:
        if (min(counts), max(counts)) != (0, j + u):
            return None

    # In the unread variable, use only the first block of fresh bits.
    predicted = Counter()
    for v in range(1 << length):
        pairs = set()
        for site, i in prefix:
            end, extra = state(3**i * v + site, length)
            pairs.add((end, i + extra))
        if len(pairs) == 1:
            _, base = pairs.pop()
            for h in range(length + 1):
                predicted[base + h] += comb(length, h)

    # Iterate the original positive starts on every full lift.
    observed = Counter()
    counts_only = Counter()
    marginal = [Counter() for _ in tracks]
    for v in range(1 << (2 * length)):
        x = r + (v << j) + (1 << (n + 1))
        pairs = set()
        final = set()
        for index, (a, b) in enumerate(tracks):
            z = 3**a * x + b
            site, odds = state(z, t)
            pairs.add((site, a + odds))
            end, odds = state(z, n)
            final.add((end, a + odds))
            marginal[index][a + odds] += 1
        if len(pairs) == 1:
            if len(final) != 1:
                return None
            observed[state(x, n)[1]] += 1
        if len({count for _, count in final}) == 1:
            counts_only[state(x, n)[1]] += 1
    if observed != predicted or not observed <= counts_only:
        return None
    for i, row in zip(counts, marginal, strict=True):
        expected = {i + h: comb(2 * length, h) for h in range(2 * length + 1)}
        if row != expected or not counts_only <= row:
            return None
    return observed, counts_only


def main():
    """Check small grids and nonempty merger classes."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    limit = 2 if args.quick else 3
    cases = [
        (j, u, length, r)
        for j in range(limit + 1)
        for r in range(1 << j)
        for u in range(limit)
        for length in range(1, limit + 2)
    ]
    rows = [sample(*case) for case in cases]
    check.check(
        'prefix counts and binomial marginals',
        all(row is not None for row in rows),
        str([case for case, row in zip(cases, rows, strict=True) if row is None]),
    )
    lifts = sum(1 << (2 * case[2]) for case in cases)
    totals = [sum(sum(row[i].values()) for row in rows if row) for i in (0, 1)]
    expected = (42, 1176, [8, 69]) if args.quick else (180, 15300, [228, 785])
    check.check(
        'classes, lifts, and both counts', (len(rows), lifts, totals) == expected
    )
    row = sample(13, 1, 4, 1996)
    check.check(
        'different tests at final count ten',
        row is not None and (row[0][10], row[1][10]) == (16, 33),
        str(row),
    )
    initial = set()
    for a in (0, 1):
        for b in range(-2, 3):
            site, odds = state(3**a * 1996 + b, 17)
            initial.add((site, odds + a))
    check.check('merger already complete at bit 17', initial == {(101, 8)})
    row = sample(17, 1, 4, 1996)
    expected = Counter({8 + h: comb(8, h) for h in range(9)})
    check.check(
        'full binomial row after agreement', row == (expected, expected), str(row)
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
