"""Check logarithmic margins, zero propagation, and cube counts of L16083.

From the repository root run
uv run --no-sync python -O wiki/theory/g0_cycles/L16083_denominators_below_odd_spread_three/evidence/main.py
Both modes check all seven rows with rational arithmetic. Full tests
rotations through denominator 31 and the four-dimensional cube, --quick
through 13 and dimension three. With tools and the standard library allow
a few seconds. No test reaches the eventual period range or L14700.
"""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import product
from math import comb, gcd

from tools import Checker, evidence_parser


def log_bounds(value: Q) -> tuple[Q, Q]:
    """Enclose a binary logarithm after exact range reduction."""

    def series(y: Q) -> tuple[Q, Q]:
        if not 1 <= y <= 2:
            raise ValueError(y)
        u = (y - 1) / (y + 1)
        low = sum(2 * u**j / j for j in range(1, 25, 2))
        return low, low + 2 * u**25 / (25 * (1 - u * u))

    exponent = value.numerator.bit_length() - value.denominator.bit_length()
    if value < Q(2) ** exponent:
        exponent -= 1
    a, b = series(value / Q(2) ** exponent)
    c, d = series(Q(2))
    return exponent + a / d, exponent + b / c


def comparisons(check: Checker) -> None:
    """Bound both alternatives from above at all interval endpoints."""
    beta, height, target = Q(1, 20000), Q(98, 19), Q(8, 5)
    lo, hi = log_bounds(Q(3))
    lower = (
        4 * lo / log_bounds(Q(15))[1],
        log_bounds(Q(19, 6))[0],
        lo / (log_bounds(Q(7, 2))[1] - 1),
    )
    check.check('first counts', (1 - beta) * min(lower) > Q('1.62'))
    minimum = (1 - beta) * lo / (hi - 1) - target
    check.check('log error', minimum > 1 + beta)
    left = Q('.215')
    check.check('initial rank exponent', minimum > height * left)
    for end, distance, layer in (
        (220, 392, 120),
        (239, 388, 128),
        (276, 380, 147),
        (320, 370, 173),
        (405, 360, 202),
        (560, 340, 264),
        (1000, 320, 340),
    ):
        right, delta, tau = Q(end, 1000), Q(distance, 1000), Q(layer, 10000)
        check.check(
            f'parameters at {right}',
            left < right
            and 0 < delta < Q(1, 2)
            and 0 < tau < Q(1, 2)
            and (Q(1, 2) - delta) ** 2 < tau * (1 - tau),
        )
        entropy = sum(x * log_bounds(1 / x)[1] for x in (tau, 1 - tau))
        first = 2 - lo + entropy + (hi - Q(3, 2)) * delta + log_bounds(Q(5, 4))[1] / 4
        second = 3 - lo + (hi - 1) * delta
        for q in (left, right):
            ceiling = (hi - 1) / lo * (target + height * q)
            gaps = (
                2 * q + (1 - q) / 4 - 2 * beta - first * ceiling,
                1 + 3 * q - 4 * beta - second * ceiling,
            )
            check.check(f'margins {q}, {delta}', min(gaps) > Q(1, 10000))
        left = right
    check.check('range through one', left == 1)


def visits(check: Checker, limit: int) -> None:
    """Generate runs from rotation residues and test each local recurrence."""
    patterns = set()
    for q in range(2, limit + 1):
        for p in range(q // 2 + 1, q):
            r = q - p
            if p >= 2 * r or gcd(q, p) != 1:
                continue
            for cut in range(r + 1, p):
                for z in range(cut):
                    first = (z - p) % q >= cut
                    check.check(
                        f'first date {p}, {q}, {cut}, {z}', first == (z >= cut - r)
                    )
                    if not first:
                        continue
                    phase = z
                    steps = []
                    while True:
                        quotient, nxt = divmod(phase + p, q)
                        steps.append(1 + quotient)
                        if phase >= cut:
                            break
                        phase = nxt
                    patterns.add(tuple(steps))
    check.check('both patterns', patterns == {(1, 2), (2, 1, 2)})
    for steps in patterns:
        for marks in product(range(-4, 5), repeat=len(steps) - 1):
            for offset in (-5, -1, 1, 5):
                value = 0
                for gap, mark in zip(steps, (*marks, 0), strict=True):
                    value, residue = divmod(3 * value + offset * mark, 2**gap)
                    if residue:
                        break
                else:
                    check.check(
                        f'propagation {steps}, {marks}, {offset}',
                        value == 0
                        and marks[0] % 4 == 0
                        and (marks[0] != 0 or not any(marks)),
                    )


def cube(check: Checker, n: int) -> None:
    """Enumerate equal and unit entries of differences of sums."""
    counts = [0] * (n + 1)
    words = list(product(range(2), repeat=n))
    for a, b, c, d in product(words, repeat=4):
        entries = [abs(x + y - z - w) for x, y, z, w in zip(a, b, c, d, strict=True)]
        if 2 not in entries:
            counts[sum(entries)] += 1
    for size, count in enumerate(counts):
        check.check(f'layer {size}', count == comb(n, size) * 6 ** (n - size) * 8**size)

    # Clear the denominator of k for delta=2/5 and P=1+sum of singletons.
    kernel = [(2 * n - 5 * j) * (1 + n - 2 * j) ** 2 for j in range(n + 1)]
    check.check('both signs', min(kernel) < 0 < max(kernel))
    for t in range(2**n):
        coefficient = sum(
            (-1) ** (s & t).bit_count() * kernel[s.bit_count()] for s in range(2**n)
        )
        check.check(f'character {t}', coefficient >= 0)


def main() -> int:
    """Keep all numerical margins in both modes."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    comparisons(check)
    visits(check, 13 if args.quick else 31)
    cube(check, 3 if args.quick else 4)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
