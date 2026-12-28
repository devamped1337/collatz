"""Check the rate comparisons and finite clock examples for L15651.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15651_hamming_separation_of_shortcut_cycles/evidence/main.py
Both modes use integers and rationals and take a few seconds or less.
Use --quick to test one rational clock instead of two. The finite
examples test the conversion of marks to letters on synthetic data.
"""

from fractions import Fraction as Q
from itertools import product

from tools import Checker, evidence_parser


def log_bounds(x):
    """Enclose log2 of a positive rational using a geometric tail bound."""

    def series(y):
        if not 1 <= y <= 2:
            raise ValueError(y)
        z = (y - 1) / (y + 1)
        low = sum(z**k / k for k in range(1, 48, 2))
        return low, low + z**49 / (49 * (1 - z**2))

    x = Q(x)
    exponent = x.numerator.bit_length() - x.denominator.bit_length()
    if x < Q(2) ** exponent:
        exponent -= 1
    a, b = series(x / Q(2) ** exponent)
    c, d = series(Q(2))
    return exponent + a / d, exponent + b / c


def comparisons(check):
    theta, upper = log_bounds(3)
    nu = Q('.192')
    check.check('block size', nu < Q(6, 31) and nu * theta > Q('.304'))
    check.check('diverging order', 16 * (upper - 1) / 31 < nu * theta)
    check.check('two levels', 3 * (upper - 1) ** 2 / (4 * theta) < Q('.163'))
    check.check('one level, order at least four', upper - 1 + upper / 4 < 1)
    r, s = 2 - theta, 2 * upper - 3
    ordinary = r * upper + s
    check.check(
        'order three width', 0 < 4 * theta / 3 - 2 < 4 * upper / 3 - 2 < 2 * theta - 3
    )
    check.check(
        'order three cost', (ordinary + r * (4 * upper / 3 - 2)) / 3 < Q('.292')
    )
    d = 3 * upper / 2 - 2
    check.check('order two width', s < 3 * theta / 2 - 2 < d < 2 - upper)
    half = ordinary + r * s + (d - (2 * theta - 3)) * log_bounds(Q(5, 3))[1]
    check.check('half-turn cost', half < Q('1.05121') and theta - half > half / 2)
    check.check('half-turn minimum', 2 * theta / half > Q('3.015'))
    rows = [
        ('.669039', Q(2, 3)),
        ('.396647', '.380'),
        ('.304166', '.298'),
        ('.280929', '.270'),
        ('.266965', '.260'),
        ('.257639', '.255'),
        ('.252983', '.250'),
        ('.248307', '.247'),
        ('.253277', '.247'),
        ('.248666', '.247'),
        ('.245027', '.244'),
    ]
    for lower, ceiling in rows:
        check.check(f'strict comparison {lower} > {ceiling}', Q(lower) > Q(ceiling))


def check_mark_shift(check, k, a):
    """Compare the shifted mark of (4) with direct dyadic lifting."""

    def mark(rank):
        level, phase = divmod(rank, k)
        return Q(2) ** (level + phase % 4)

    correct = 0
    for j, h, z in product(range(k), (-a // 2, -1, 1, a // 2), (-2, -1, 1, 2)):
        earlier = (j - z * a) % k
        # The mark at the matched earlier date is the lifted target mark.
        matched = mark(earlier + h + z * a)
        exponent, remainder = divmod(j - earlier - z * a, k)
        correct += remainder == 0 and Q(2) ** exponent * matched == mark(j + h)
    check.check(f'mark shifts, clock {a}/{k}', correct == 16 * k)


def block(k, a, start, length, d):
    """Compare the original forcing sum with each possible scalar letter."""
    h = a // 2
    phase = [(start + i * a) % k for i in range(length)]
    source = [(start + h + i * a) % k for i in range(-1, length + 1)]
    clocks = [(j + a) // k for j in source[:-1]]
    weights = [3 ** (length - i) * 2 ** sum(clocks[:i]) for i in range(length + 1)]
    labels = {2: (3, 2), 3: (9, 12, 8), 5: (81, 108, 72, 96, 64)}[length]
    choices = [(1, 2, 4) if u < d else (2, 4) for u in phase]
    ratios = set()
    letters = set()
    for marks in product(*choices):
        if any(
            x > y * 2 ** ((u + a) // k - 1)
            for x, y, u in zip(marks[:-1], marks[1:], phase[:-1], strict=True)
        ):
            continue
        # Zero endpoints isolate the interior contribution by linearity.
        lifted = (
            [0]
            + [
                2 ** (1 + (j - h) // k) * x
                for j, x in zip(source[1:-1], marks, strict=True)
            ]
            + [0]
        )
        total = sum(
            w * (2**f * y - x)
            for w, f, x, y in zip(weights, clocks, lifted[:-1], lifted[1:], strict=True)
        )
        letter = sum(x * w for x, w in zip(marks, labels, strict=True))
        letters.add(letter)
        ratios.add(Q(total, letter))
    if (
        len(ratios) != 1
        or min(ratios) <= 0
        or len(letters) != {2: 3, 3: 8, 5: 30}[length]
    ):
        raise ValueError((k, a, start, length, d, letters, ratios))
    return phase


def partition(check, k, a, cap):
    lo, hi = log_bounds(cap / 4)
    theta, upper = log_bounds(3)
    check.check(
        f'phase bounds {cap}',
        2 * upper - 3
        < lo - upper / 2
        < hi - theta / 2
        < 2 * (2 * theta - 3)
        < 2 - upper,
    )
    r, s = 2 * k - a, 2 * a - 3 * k
    d = -((a // 2 - k * lo) // 1)
    if not (d - 1 < k * lo - a // 2 <= k * hi - a // 2 < d and s < d < 2 * s < r):
        raise ValueError((k, a, d))
    starts = {2: range(d, r), 3: range(r + d - s, r + s), 5: range(r, r + d - s)}
    phases = []
    for length, values in starts.items():
        for start in values:
            phases.extend(block(k, a, start, length, d))
    check.check(
        f'partition and block sums, clock {a}/{k}, cap {cap}',
        sorted(phases) == list(range(k)),
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    comparisons(check)
    for k, a in [(53, 84)] if args.quick else [(53, 84), (665, 1054)]:
        check_mark_shift(check, k, a)
        for cap in (Q('8.08'), Q('8.16')):
            partition(check, k, a, cap)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
