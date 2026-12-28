"""Check the earlier inverse cut, grouped paths and extra-digit margins.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15589_more_ternary_digits_at_first_visit/evidence/main.py
from the repository root. Only Python and the repository tools are needed.
The exact integer and rational checks for Sections 1 to 4 take under a second.
They use the row nine totals of L13795 and do not verify the inherited tree
or analytic bounds. Quick mode shortens the small unit path examples from
depth nine to five, retaining every constant check.
"""

from __future__ import annotations

from fractions import Fraction as Q
from math import ceil, floor

from tools import Checker, evidence_parser


def log_bounds(value: Q) -> tuple[Q, Q]:
    """Enclose ln(value) by a finite series and its geometric tail."""
    shift = value.numerator.bit_length() - value.denominator.bit_length()
    x = value / 2**shift
    if x < 1:
        shift -= 1
        x *= 2

    def part(y: Q) -> Q:
        t = (y - 1) / (y + 1)
        return 2 * sum(t**i / i for i in range(1, 50, 2))

    lower = shift * part(Q(2)) + part(x)
    error = Q(2 * (shift + 1), 51 * 3**51) * Q(9, 8)
    return lower, lower + error


def digits(checker: Checker) -> None:
    """Check the uniform margins starting from the minimum length."""
    million = 10**6
    d = 31970000
    checker.check(
        'entropy extension from a million digits',
        2 * Q('.796') - Q('1.585') - Q(2, million) > Q('.00699')
        and Q('.00699') ** 2 * million / Q('3.2') > log_bounds(Q(million))[1] > 1,
    )
    checker.check(
        'two contractions followed by a common gap count',
        floor(Q('.0352') * d) >= million
        and Q('.204') * (Q('.0352') - Q(1, d)) > Q('.00717')
        and Q('.016') * (Q('.204') * (Q('.188') - Q(1, d)) - Q('.0352')) > Q('.00005'),
    )
    checker.check(
        'three logarithmic factors',
        all(
            Q('.75') * log_bounds(Q(a) * d)[1] + Q('14.5') < bound
            for a, bound in [('1.01', 28), ('.188', 27), ('.0352', 25)]
        ),
    )
    checker.check(
        'positive-part comparison from exp(3/2) > 4',
        1 + Q(3, 2) + Q(3, 2) ** 2 / 2 + Q(3, 2) ** 3 / 6 > 4,
    )
    p = 250000000
    checker.check(
        'overlapping prefix ranges and lower cutoffs',
        Q('1.128') * Q('1.111115') < Q('1.2539')
        and Q('1.2539') * Q('.416') * p < 2**27
        and Q('.2') ** 2 < Q('.0001') ** 2 * p
        and Q('.1279') * p >= d,
    )
    checker.check(
        'packing and extra-digit range',
        Q('1.2539') * (1 + Q('.416') / 512) < Q('1.255')
        and Q('.416') * Q('1.128') / (512 * Q('.1279')) < Q('.00717'),
    )
    loss = Q('.376') * 15812 * Q(2, 3) * 2 * 28 * 27 * 25 / (Q('.00005') * d**2)
    checker.check(
        'weight per length and final count',
        15812**2 * Q('.1279') > d
        and loss < Q('.00294')
        and Q('.0065') / 2 - Q('.00294') > Q('.0003')
        and Q('.19') * Q('.0003') / 2 > Q(1, 2**16),
    )


def route(checker: Checker) -> None:
    """Start at row nine, check the cut and recover the published last row."""
    b, cost, a = 4170808, 2844735657, 45960560413842
    scale = 10**8
    for i in range(1, 85):
        if not Q('.110') * b <= Q(a, scale) < Q('.177') * b:
            raise ValueError(f'wrong row at block {i}')
        cells = ceil((Q('1.585') * b + 20) / 18)
        k = 2 + ceil(Q(cells, 15))
        r = k + 4 + ceil(Q(1585 * k, 34415))
        b += r
        cost += 18 * cells + 4441 + 4 * r
        gain = floor(Q('.42842') * (a - 10000))
        a += max((gain - 39 * scale) // 36, (gain - 2100) // 51)
        if i == 82:
            checker.check(
                'cut two blocks early',
                (b, cost, a) == (6891034, 3557954785, 121236758248397)
                and a > scale * 1212367,
            )
            heights(checker, b, cost)
    checker.check(
        'full row ten for comparison',
        (b, cost, a) == (6975940, 3580214997, 124139279786477),
    )


def heights(checker: Checker, b: int, cost: int) -> None:
    """Compare the successful group size to the worst possible failures."""
    low2, high2 = log_bounds(Q(2))
    low3, high3 = log_bounds(Q(3))
    m = floor((b - 1) * low3 / high2)
    length = m - 1088
    steps = 9 * m
    checker.check(
        'crossing parameters',
        m == floor((b - 1) * high3 / low2) == 10922028
        and steps < 2**27
        and 20 * steps * (1 + steps) < 2**60
        and Q('.1') * (m - 4) - Q('.012') * steps < -11,
    )
    checker.check(
        'group exceeds the failure count by a factor above two',
        Q('.998') * 148050 * 2**39 > 42 * steps * 10**7
        and Q('.84') * length - 39 > 9173550
        and (b - 1) * high3 - 1212367 < 6358207 < 9173549 * low2,
    )
    gaps = b - 300001
    s = 2 + steps + gaps + 1
    f = 3558442364
    checker.check(
        'heights above the clock margin and below the class cutoff',
        s == 104889288
        and cost > 12 * s
        and low3 > Q('1.5849625') * high2
        and 37 + length + 20 + cost - Q('1.5849625') * gaps + 13122 < f,
    )
    checker.check(
        'final exponents and simplified range',
        f + 16 - 9173549 == 3549268831
        and f + 2**27 <= 2**32
        and 3000 * (2**32 - f) > 512 * 2**32,
    )


def examples(checker: Checker, depth: int) -> None:
    """Group short inverse paths, append two gaps and recover each endpoint."""
    total = 0
    largest = 0
    for root in (1, 5, 7, 11):
        paths = [(root, 0)]
        for _ in range(depth):
            paths = [
                ((2**g * v - 1) // 3, weight + g)
                for v, weight in paths
                for g in range(1, 8)
                if 2**g * v % 9 in (4, 7)
            ]
        groups: dict[tuple[int, int], set[int]] = {}
        for v, weight in paths:
            group = groups.setdefault((weight, v % 3), set())
            t = v
            for _ in range(2):
                a = next(g for g in range(1, 7) if 2**g * t % 9 in (4, 7))
                t = (2**a * t - 1) // 3
            if t in group:
                raise ValueError('duplicate grouped continuation')
            group.add(t)
            for _ in range(2):
                t = 3 * t + 1
                t //= t & -t
            if t != v:
                raise ValueError('failed to recover the grouped endpoint')
        total += len(paths)
        largest = max(largest, max(map(len, groups.values())))
    checker.check(f'{total} grouped continuations at depth {depth}', largest > 1)


def main() -> int:
    """Run the numerical proof checks and small path examples."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    digits(checker)
    route(checker)
    examples(checker, 5 if args.quick else 9)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
