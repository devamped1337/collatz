"""Check the first-step defect, exact crossings and the entrance sum.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15865_one_binary_level_at_binomial_scale/evidence/main.py
Use --quick for dates and exponents through 5 instead of 9.
Both modes take a few seconds or less and use tools and exact
rational arithmetic. The checks do not establish any limit.
"""

from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from math import comb, floor

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


@cache
def stop(x):
    """Find the earliest tilted minimum, comparing 128th powers."""
    time = best = 0
    score = x**128
    while (1 << time) < score:
        current = x**128 << time
        if current < score:
            best, score = time, current
        x = step(x)
        time += 1
    return best


@cache
def path(x, n):
    """Return the site, count and corrected height at date n."""
    j = 0
    for _ in range(n):
        j += x % 2
        x = step(x)
    return x, j, Q(x << n, 3**j)


def starts(bound):
    return range(1, floor(bound) + 1)


def remainder(n, bound):
    early = sum(stop(x) > n and path(x, n)[2] <= bound for x in starts(bound))
    fair = sum(comb(n, j) for j in range(n + 1) if (1 << n) <= bound * 3**j)
    return early / bound - Q(fair, 1 << n)


def defect(n, bound):
    """Sum the trit mask with the exact odd predecessor exception."""
    upper = 3 * bound / 2
    total = 0
    for x in starts(upper):
        if stop(x) <= n or path(x, n)[2] > upper:
            continue
        total -= 1
        if x % 3 == 2:
            z = path(x, stop(x))[0]
            parent = (2 * x - 1) // 3
            if (z**128 << (stop(x) + 1)) < parent**128:
                total += 3
    return total / (2 * upper)


def entrance(n, bound):
    """Group before testing the final height, keeping the odd count."""
    weights = defaultdict(Q)
    for x in starts(bound):
        t = stop(x)
        if t <= n:
            z, j, height = path(x, t)
            weights[t, j, z] += 1 / height
    total = Q(0)
    for (t, j, z), weight in weights.items():
        tail = path(z, n - t)[2]
        factor = (1 << t) * tail / (bound * 3**j)
        if factor <= 1:
            total += weight * (z / tail) * factor
    return total


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    last = 5 if args.quick else 9
    for k in range(last + 1):
        for phase in (Q(1), Q(4, 3), Q(3, 2), Q(5, 3)):
            bound = (1 << k) * phase
            crossed = 0
            for n in range(last + 1):
                label = f'date {n}, threshold {bound}'
                if n:
                    crossed += sum(
                        path(x, n - 1)[2] <= bound < path(x, n)[2]
                        for x in starts(bound)
                    )
                below = [x for x in starts(bound) if path(x, n)[2] <= bound]
                check.check(f'crossings at {label}', len(below) + crossed == floor(bound))
                stopped = sum(stop(x) <= n for x in below)
                check.check(f'entrance at {label}', stopped / bound == entrance(n, bound))
                average = (remainder(n, bound / 2) + remainder(n, 3 * bound / 2)) / 2
                check.check(
                    f'defect at {label}',
                    remainder(n + 1, bound) - average == defect(n, bound),
                )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
