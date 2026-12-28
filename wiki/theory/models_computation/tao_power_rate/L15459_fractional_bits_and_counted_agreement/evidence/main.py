"""Check the fractional grid, signed returns, and the fair excess exactly.

Run from the repository root with uv run --no-sync python and this file.
The full run uses k up to five and takes a few seconds. The quick run stops
at three. Neither run tests the uniform limits or a hypothetical miss.
"""

from collections import Counter
from math import comb

from tools import Checker, evidence_parser


def iterate(x, length, denominator=1):
    """Keep the numerator over a fixed odd denominator."""
    count = 0
    for _ in range(length):
        if x % 2:
            x = 3 * x + denominator
            count += 1
        x //= 2
    return x, count


def grid(k, s, paths, check):
    """Compare the complete fractional sample with the signed-grid split."""
    q = 3**k
    n = 2 * k - s
    size = 1 << s
    signed = [iterate(-r, n, q) for r in range(q)]
    residues = [set() for _ in range(q)]
    observed = Counter()
    first = [iterate(v, n) for v in range(4**k)]
    scale = [3**i for i in range(2 * k + 1)]
    for j in range(q):
        for a in range(size):
            t = size * j + a
            v, r = divmod(t << n, q)
            z, before = signed[r]
            mid, count = first[v]
            end, total = paths[v]
            if count != before or q * mid != z + scale[before] * t:
                check.check(f'prefix at {k=}, {s=}, {j=}, {a=}', False)
                return
            residues[r].add(mid % size)
            if (end + scale[total], total) != paths[v + 4**k]:
                check.check(f'period at {k=}, {s=}, {j=}, {a=}', False)
                return
            observed[total] += 1

    label = f'k={k}, s={s}'
    check.check(
        f'{label} has a full suffix at every signed point',
        all(len(row) == size for row in residues),
    )
    predicted = Counter()
    for _, before in signed:
        for i in range(s + 1):
            predicted[before + i] += comb(s, i)
    check.check(
        f'{label} gives the binomial convolution',
        sum(observed.values()) == q * size and observed == predicted,
    )
    mean = sum((i - k) * weight for i, weight in observed.items())
    reduced = sum(2 * iterate((j << n) // q, n)[1] - n for j in range(q))
    check.check(f'{label} gives the unweighted statistic', 2 * mean == reduced * size)
    fair = [comb(2 * k, i) for i in range(2 * k + 1)]
    distance = sum(abs(i - k) * weight for i, weight in observed.items())
    error = 0
    difference = 0
    for i in range(k):
        difference += 4**k * observed[i] - q * size * fair[i]
        error += difference
    check.check(
        f'{label} gives the lower-tail correction',
        4**k * (distance - mean) - q * size * k * fair[k] == 2 * error,
    )
    if s == 2 * k:
        check.check(
            f'{label} restores the full fair law',
            all(observed[i] == q * weight for i, weight in enumerate(fair)),
        )
    if s == 0:
        print('Integer grid', k, 'centered sum', mean, 'size', q)


def inverse(y, h, steps, time):
    """List all signed odd predecessors with the prescribed time."""
    if steps == 0:
        if time == 0:
            yield y
        return
    for g in range(1, time - steps + 2):
        yield from inverse((y << g) - 3**h, h + 1, steps - 1, time - g)


def returns(k, check):
    """Read odd dates directly and by signed return inversion."""
    q = 3**k
    steps = max(1, k // 2)
    cutoff = 2 * k + 2
    forward = Counter()
    for x in range(-q + 2, 2 * q, 2):
        z = x
        left = steps
        for t in range(cutoff + 1):
            if z % 2:
                if left == 0:
                    forward[x, t, z] += 1
                    break
                left -= 1
                z = 3 * z + q
            z //= 2

    backward = Counter()
    bound = (3 * q) >> steps
    for y in range(-bound, bound + 1):
        if y % 2:
            for t in range(steps, cutoff + 1):
                for x in inverse(y, k - steps, steps, t):
                    if -q < x < 2 * q:
                        backward[x, t, y * 3**steps] += 1
    check.check(f'k={k} gives identical return triples', forward == backward)
    check.check(
        f'k={k} omits the path into zero', not any(3 * x == -q for x, _, _ in backward)
    )
    check.check(
        f'k={k} includes every positive input through the cutoff',
        sum(x > 0 for x, _, _ in forward) == q,
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    limit = 3 if args.quick else 5
    for k in range(1, limit + 1):
        paths = [iterate(v, 2 * k) for v in range(2 * 4**k)]
        returns(k, check)
        for s in range(2 * k + 1):
            grid(k, s, paths, check)
            n = 2 * k - s
            excess = sum((j - k) * comb(n, j) for j in range(k + 1, n + 1))
            remainder = sum(
                (n - t) * comb(t - 1, k - 1) * 2 ** (n - t) for t in range(k, n)
            )
            check.check(
                f'k={k}, s={s} fair excess and gap remainder', 2 * excess == remainder
            )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
