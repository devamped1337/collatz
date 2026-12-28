"""Compare octave sums with reverse strict arrivals using exact arithmetic.

Run from the root with uv run --no-sync python and this file.
The full check takes a few seconds or less. The quick check shortens
the paths and periods. Neither verifies an asymptotic or a density.
"""

from collections import Counter
from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def trajectory(x, n):
    sites = [x]
    for _ in range(n):
        y = sites[-1]
        sites.append((3 * y + 1) // 2 if y % 2 else y // 2)
    return sites


def direct(x, n):
    sites = trajectory(x, n)
    g = min(range(n + 1), key=lambda i: sites[i] ** 16 << i)
    return g, sites[g], sites[-1], sum(v % 2 for v in sites[:-1])


def strict(v, n):
    """Yield (duration, start, count, 2^duration times offset)."""
    states = [(v, 0, 0)]
    for g in range(n + 1):
        next_row = []
        for y, k, offset in states:
            yield g, y, k, offset
            if g == n:
                continue
            next_row.append((2 * y, k, 2 * offset))
            if y % 3 == 2:
                x = (2 * y - 1) // 3
                if x**16 > v**16 << (g + 1):
                    next_row.append((x, k + 1, 2 * offset + 3**k))
        states = next_row


def reconstructed(n, limit):
    for v in range(1, limit + 1):
        sites = trajectory(v, n)
        stop = next((i for i, y in enumerate(sites) if y**16 << i < v**16), n + 1)
        for g, x, k, offset in strict(v, n):
            t = n - g
            if t < stop and x <= limit:
                j = sum(y % 2 for y in sites[:t])
                yield x, (g, v, sites[t], k + j), k, 2**g * v - offset


def octave_sums(n, check):
    limit = 2 ** (n + 1) - 1
    forward = {x: direct(x, n) for x in range(1, limit + 1)}
    reverse = list(reconstructed(n, limit))
    check.check(
        'one cut per start, with the same time, site, endpoint and count',
        len(reverse) == limit and {x: path for x, path, _, _ in reverse} == forward,
    )
    check.check('offset recovery', all(3**k * x == num for x, _, k, num in reverse))
    for bias in (Fraction(2, 3), Fraction(1), Fraction(3, 2)):
        p = bias**2 / (1 + bias**2)
        cosh = (bias + 1 / bias) / 2
        totals, arrivals = Counter(), Counter()
        for x, (_, _, y, j) in forward.items():
            totals[x.bit_length() - 1, y] += bias ** (2 * j - n) / x
        for x, (g, _, y, j), k, num in reverse:
            row = (3 * p) ** k * (1 - p) ** (g - k) * cosh**g
            tail = bias ** (2 * (j - k) - (n - g))
            arrivals[x.bit_length() - 1, y] += row * tail * 2**g / num
        check.check(
            f'endpoint weights in every octave at exp(z)={bias}', totals == arrivals
        )


def walk_counts(n):
    positive = negative = 0
    for bits in product([0, 1], repeat=n):
        k = 0
        signs = []
        for i, bit in enumerate(bits, start=1):
            k += bit
            signs.append(2 ** (15 * i) - 3 ** (16 * k))
        positive += all(value > 0 for value in signs)
        negative += all(value < 0 for value in signs)
    return positive, negative


def periods(n, b, t, check):
    walks = [walk_counts(j) for j in range(n + 1)]
    check.check(
        'mass at the unique maximum through every finite horizon',
        all(
            sum(walks[i][0] * walks[j - i][1] for i in range(j + 1)) == 2**j
            for j in range(n + 1)
        ),
    )
    # A whole product period, at heights where the finite tests have stabilized.
    period = 3**b * 2**t
    total = 0
    for v in range(2**16, 2**16 + period):
        path = trajectory(v, t)
        if all(y**16 << i >= v**16 for i, y in enumerate(path)):
            total += sum(3**k for g, _, k, _ in strict(v, b) if g == b)
    check.check(
        'strict row and forward minimum on one product period',
        total == 3**b * walks[b][0] * walks[t][1],
        f'period {period}, numerator {total}',
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    n, b, t = (5, 3, 2) if args.quick else (9, 5, 4)
    octave_sums(n, check)
    periods(n, b, t, check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
