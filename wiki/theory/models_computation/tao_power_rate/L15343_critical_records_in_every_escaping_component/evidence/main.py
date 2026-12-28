"""Compare two finite inverse tests on positive units using exact arithmetic.

Run from the repository root with uv run --no-sync python and this file.
The full run takes a few seconds. The quick run uses a smaller band and
fewer odd returns. Neither run verifies a limit or the existence of escape.
"""

from functools import cache
from fractions import Fraction

from tools import Checker, evidence_parser


def step(x):
    q = 3 * x + 1
    g = (q & -q).bit_length() - 1
    return q >> g, g


def units(limit):
    return (x for x in range(1, limit + 1, 2) if x % 3)


@cache
def shortest(residue, depth):
    """Compute duration using the last gap, losing one trit per edge."""
    if depth == 0:
        return 0
    parent_modulus = 3**depth
    # A shortest path costs at most 4d. Allow at least d-1 for the other gaps.
    return min(
        g + shortest((number // 3) % parent_modulus, depth - 1)
        for g in range(1, 3 * depth + 2)
        if (number := (residue << g) - 1) % 3 == 0 and number % 9
    )


def slope_test(y, n, duration):
    lengths = [shortest(y % 3 ** (k + 1), k) for k in range(n + 1)]
    if lengths[n] != duration:
        return False
    return all(1 << duration < 3 ** (n - k) << lengths[k] for k in range(n))


def forward_maxima(limit, n):
    """Enumerate from sources, allowing every arrival up to n."""
    best = {}
    for u in units(limit):
        y = u
        duration = 0
        for k in range(1, n + 1):
            y, g = step(y)
            duration += g
            if y <= limit and 3**k > 1 << duration:
                price = Fraction(3**k, 1 << duration)
                best[y] = max(best.get(y, 1), price)
    return best


def sample(limit, depth, check):
    paths = {x: (x, 0) for x in units(limit)}
    passing = set(paths)
    rising = set(paths)
    counts = []
    witness = None
    least = {u: (u, 0) for u in paths}
    by_value = set(paths)
    value_counts = []
    different = []
    history = {u: [u] for u in paths}
    for n in range(1, depth + 1):
        # Every target y lies below this ceiling. Every challenger with
        # multiplier greater than one has source strictly below y.
        ceiling = ((limit + 1) * 3**n) >> n
        maximum = forward_maxima(ceiling, n)
        via_slope = set()
        via_price = set()
        for u, (x, elapsed) in paths.items():
            y, g = step(x)
            elapsed += g
            paths[u] = y, elapsed
            history[u].append(y)
            least[y] = min(least.get(y, (u, n)), (u, n))
            if slope_test(y, n, elapsed):
                via_slope.add(u)
            price = Fraction(3**n, 1 << elapsed)
            if price <= 1:
                rising.discard(u)
            if price == maximum.get(y, 1):
                via_price.add(u)
            if (
                u in rising
                and u not in via_price
                and u in passing
                and shortest(y % 3 ** (n + 1), n) == elapsed
                and witness is None
            ):
                witness = (u, n, y, elapsed, maximum[y])
        check.check(
            f'depth {n} has complete coverage',
            len(paths) == limit // 3 and max(x for x, _ in paths.values()) <= ceiling,
        )
        check.check(f'depth {n} gives identical sets', via_price == via_slope)
        check.check(
            f'depth {n} respects both inclusions',
            via_price <= passing and via_price <= rising,
        )
        indexed = {u for u, (y, _) in paths.items() if least[y] == (u, n)}
        # Scan by increasing start. Include earlier dates of this same start.
        prior = set()
        ordered = set()
        for u in sorted(paths):
            prior.update(history[u][:-1])
            if history[u][-1] not in prior:
                ordered.add(u)
            prior.add(history[u][-1])
        check.check(f'depth {n} gives identical value tests', indexed == ordered)
        check.check(f'depth {n} preserves value nesting', indexed <= by_value)
        check.check(f'depth {n} removes the fixed unit', 1 not in indexed | via_price)
        by_value = indexed
        value_counts.append(len(indexed))
        different.append((len(by_value - via_price), len(via_price - by_value)))
        passing = via_price
        counts.append(len(passing))
    print('Value counts', value_counts)
    print('Discrepancies', different)
    return counts, witness, value_counts, different


def contenders(y, n, duration):
    """Return all arrivals from units at least as good as the given multiplier."""
    active = [(y, 0)]
    result = set()
    for k in range(n + 1):
        previous = []
        for u, t in active:
            if 1 << duration >= 3 ** (n - k) << t:
                result.add((u, k, t))
            if k < n:
                # Excess t-k never decreases and cannot exceed duration-n at a win.
                for g in range(1, 2 + duration - n - (t - k)):
                    z = (u << g) - 1
                    if z % 3 == 0 and z % 9:
                        previous.append((z // 3, t + g))
        active = previous
    return result


def main():
    """Compare all units below the cutoff at all specified depths."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    limit, depth = (384, 6) if args.quick else (3072, 8)
    counts, witness, values, different = sample(limit, depth, check)
    expected = (
        [64, 48, 32, 24, 18, 14]
        if args.quick
        else [512, 384, 256, 192, 136, 104, 87, 72]
    )
    check.check('complete counts by depth', counts == expected, str(counts))
    check.check('value counts by depth', values == expected)
    check.check('equal decisions on the sample', different == [(0, 0)] * depth)
    pair = contenders(170486354603, 22, 34)
    check.check(
        'both units win on multiplier and the larger loses on value',
        pair == {(93334428667, 22, 34), (93334428671, 22, 34)},
        str(sorted(pair)),
    )
    check.check(
        'first loss despite shortest duration and positive prefixes',
        witness == (79, 4, 101, 6, Fraction(27, 16)),
        str(witness),
    )
    check.check(
        'inverse durations for the separating target',
        [shortest(101 % (3 ** (i + 1)), i) for i in range(5)] == [0, 1, 3, 4, 6],
    )
    for source, gaps in [(79, [1, 1, 1, 3]), (59, [1, 2, 1])]:
        z = source
        observed = []
        for _ in gaps:
            z, g = step(z)
            observed.append(g)
        check.check(f'witness path from {source}', (observed, z) == (gaps, 101))
    check.check(
        'odd threshold lies below the reciprocal of log base two of three',
        3**6309 < 2**10000,
    )
    check.check(
        'binary entropy is below nineteen twentieths',
        10000**10000 < 2**9500 * 6309**6309 * 3691**3691,
    )
    check.check('lower entropy comparison', 3**12 > 2**19)
    check.check('rotation loss exponent below nine tenths', 10 * 91 < 9 * 111)
    print('Passing counts', counts)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
