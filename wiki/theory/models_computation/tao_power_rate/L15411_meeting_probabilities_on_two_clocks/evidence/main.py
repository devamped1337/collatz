"""Check the clock tests on neighbors and divisor inversion on a cycle mixture.

Use uv run --no-sync python and this file from the repository root. Both
modes use exact arithmetic and take a few seconds or less. Add --quick for
128 rather than 2048 neighboring pairs. The mixture uses stipulated weights
on two 3x+7 cycles. These checks do not test the conditional limit law.
"""

from collections import Counter
from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def trajectory(x, shortcut):
    path = [x]
    for _ in range(406 if shortcut else 806):
        if x % 2:
            x = 3 * x + 1
            if shortcut:
                x //= 2
        else:
            x //= 2
        path.append(x)
    return path


def readings(path):
    t = path.index(1)
    odd = sum(x % 2 for x in path[:t])
    return t % 2, (t + odd) % 3


def check_neighbors(limit, check):
    counts = Counter()
    failures = []
    for x in range(1, limit + 1):
        a, b = trajectory(x, True), trajectory(x + 1, True)
        c, d = trajectory(x, False), trajectory(x + 1, False)
        t, u = readings(a)
        s, v = readings(b)
        actual = a[400] == b[400], c[800] == d[800]
        # Once both paths cycle, the count difference is constant on
        # equal sites. Both shortcut paths have reached 1 by this date.
        counted = actual[0] and sum(z % 2 for z in a[:400]) == sum(
            z % 2 for z in b[:400]
        )
        counts[(*actual, counted)] += 1
        if x == 90:
            check.check(
                '90 and 91 meet on both clocks with unequal counts',
                all(actual) and not counted,
            )
        for lag in range(7):
            if (a[400] == b[400 + lag]) != ((s - t - lag) % 2 == 0) or (
                c[800] == d[800 + lag]
            ) != ((v - u - lag) % 3 == 0):
                failures.append((x, lag))
    check.check(
        'two readings agree with direct lag tests', not failures, str(failures[:1])
    )
    expected = (43, 7, 49, 12, 17) if limit == 128 else (777, 115, 562, 202, 392)
    check.check(
        'all four meeting outcomes occur on permanent disagreement',
        counts
        == {
            (True, True, True): expected[0],
            (True, True, False): expected[1],
            (True, False, False): expected[2],
            (False, True, False): expected[3],
            (False, False, False): expected[4],
        },
        str(counts),
    )


def cycle(x, shortcut):
    path = []
    while x not in path:
        path.append(x)
        if x % 2:
            x = 3 * x + 7
            if shortcut:
                x //= 2
        else:
            x //= 2
    return path


def check_mixture(check):
    mass = {}
    for start, weight in [(7, Fraction(1, 3)), (5, Fraction(2, 3))]:
        short, ordinary = cycle(start, True), cycle(start, False)
        p, q = len(short), len(ordinary)
        # Uniform relative travel-time and odd-count coordinates.
        pairs = Counter(
            (short[-t % p], ordinary[(-t - j) % q])
            for t, j in product(range(12), repeat=2)
        )
        check.check(
            f'all phase pairs uniform at {start}',
            len(pairs) == p * q and set(pairs.values()) == {144 // (p * q)},
        )
        for a, b in product(range(1, 7), repeat=2):
            if short[a % p] == ordinary[b % q] == start:
                joint = Fraction(pairs[start, start], 144)
                mass[a, b] = mass.get((a, b), 0) + weight**2 * joint

    mu = [0, 1, -1, -1, 0, -1, 1]
    recovered = {}
    for p, q in product(range(1, 7), repeat=2):
        value = sum(
            p * q * mu[p // a] * mu[q // b] * prob
            for (a, b), prob in mass.items()
            if p % a == q % b == 0
        )
        if value:
            recovered[p, q] = value
    check.check(
        'divisor inversion separates overlapping periods',
        recovered == {(2, 3): Fraction(1, 9), (4, 6): Fraction(4, 9)},
        str(recovered),
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    check_neighbors(128 if args.quick else 2048, check)
    check_mixture(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
