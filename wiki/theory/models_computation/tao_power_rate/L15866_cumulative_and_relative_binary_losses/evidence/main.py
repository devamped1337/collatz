"""Check the two rotations and exact phase kernels by rational arithmetic.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15866_cumulative_and_relative_binary_losses/evidence/main.py
Use --quick for dates through 6 and starts through 12 in the ternary
check instead of 10 and 48. Both modes take a few seconds or less.
Uses tools and the standard library. The binary check keeps just
the minimum at site one. No asymptotic or escape test is certified.
"""

from collections import defaultdict
from fractions import Fraction as Q
from functools import cache

from tools import Checker, evidence_parser


@cache
def path(x, n):
    """Iterate to the given date without stopping at one."""
    j = 0
    for _ in range(n):
        if x % 2:
            x = 3 * x + 1
            j += 1
        x //= 2
    return x, j, Q(x << n, 3**j)


def tail(height, phase, base):
    """Sum reciprocals starting at the first threshold at least height."""
    first = phase
    while first / base >= height:
        first /= base
    while first < height:
        first *= base
    return Q(base, base - 1) / first


def mantissa(ratio, base):
    """Normalize a positive ratio into the half-open interval [1,base)."""
    while ratio < 1:
        ratio *= base
    while ratio >= base:
        ratio /= base
    return ratio


@cache
def entrants(t):
    """All starts attaining their tilted minimum at site one and time t."""
    return [
        x for x in range(1, (1 << t) + 1)
        if path(x, t)[0] == 1
        and all((path(x, i)[0] ** 128 << i) > (1 << t) for i in range(t))
    ]


def rows(last):
    """At site one form the entrance weights and the odd branch correction."""
    beta = [defaultdict(Q) for _ in range(last + 2)]
    source = [defaultdict(Q) for _ in range(last + 2)]
    for t in range(last + 2):
        for x in entrants(t):
            _, j, height = path(x, t)
            beta[t][j] += 1 / height
            if t <= last:
                admitted = x % 3 == 2 and (1 << (t + 1)) < ((2 * x - 1) // 3) ** 128
                source[t + 1][j + 1] += (3 * admitted - 1) / (2 * height)
    return beta, source


def pair(row, age, phase):
    height = path(1, age)[2]
    return sum(
        weight * 2 / (height * mantissa(phase * 3**j / height, 2))
        for j, weight in row.items()
    )


def direct(n, phase):
    """Sum binary level tails over starts, without grouping by odd count."""
    return sum(
        tail(path(x, n)[2], phase, 2) for t in range(n + 1) for x in entrants(t)
    )


def ternary(z, age, phase):
    y, _, height = path(z, age)
    return Q(z, 1) / height * Q(3, 2) / mantissa(phase / y, 3)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    last, limit = (6, 12) if args.quick else (10, 48)
    beta, source = rows(last)
    for n in range(last + 1):
        for phase in (Q(1), Q(4, 3), Q(3, 2), Q(5, 3)):
            label = f'date {n}, binary multiplier {phase}'
            total = direct(n, phase)
            grouped = sum(pair(beta[t], n - t, phase) for t in range(n + 1))
            check.check(f'entrance sum at {label}', grouped == total)
            boundary = pair(beta[n + 1], 0, phase) - pair(beta[0], n, phase)
            middle = sum(
                pair(beta[t], n + 1 - t, phase) - pair(beta[t], n - t, phase)
                for t in range(1, n + 1)
            )
            check.check(f'age difference at {label}', middle <= 0)
            correction = sum(pair(source[t + 1], n - t, phase) for t in range(n + 1))
            change = (direct(n, 3 * phase) - total) / 2
            check.check(f'rotation at {label}', change == boundary + middle - correction)
        for z in range(1, limit + 1):
            y, _, height = path(z, n)
            for phase in (Q(1), Q(2), Q(4, 3), Q(y), Q(path(z, n + 1)[0])):
                label = f'site {z}, age {n}, ternary multiplier {phase}'
                actual = z * tail(height, (1 << n) * phase, 3)
                check.check(f'ternary tail at {label}', actual == ternary(z, n, phase))
                check.check(
                    f'reciprocal rotation at {label}',
                    ternary(z, n + 1, phase) <= ternary(z, n, 2 * phase),
                )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
