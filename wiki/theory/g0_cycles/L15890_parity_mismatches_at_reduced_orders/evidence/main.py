"""Check the reduced-order rates, mark counts, and unwrapping in L15890.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15890_parity_mismatches_at_reduced_orders/evidence/main.py
Both modes use exact integers and rationals and take a few seconds or less.
Use --quick for one synthetic clock instead of three. These examples test
the mark identities on repeated phases, not instances of long cycles.
"""

from fractions import Fraction as Q

from tools import Checker, evidence_parser


def log_bounds(x):
    """Enclose the binary log using the positive odd series for half the log."""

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


def sphere(check, q, x, cost, rate, target):
    """Use lower entropy and upper alphabet size in the sphere deficit."""
    entropy = x * log_bounds(1 / x)[0] + (1 - x) * log_bounds(1 / (1 - x))[0]
    deficit = 1 - (entropy + x * log_bounds(q - 1)[0]) / log_bounds(q)[1]
    check.check(f'deficit {q}, {x}', cost * deficit < rate)
    distance = 2 * x - Q(q, q - 1) * x**2
    check.check(f'multiplicity {q}, {x}', 2 - cost * (1 + distance) / rate > target)


def comparisons(check):
    theta, upper = log_bounds(3)
    nu = Q('.192')
    check.check('local length', nu < Q(6, 31) and nu * Q(98, 19) < 1)
    rate = 19 * theta / 98
    cost = Q('.354')
    radius = Q('.05')
    for q in (2, 3, 5, 8):
        sphere(check, q, radius, cost, rate, Q(2, 3))
    check.check('coarse multiplicity', cost * (1 + 2 * radius) < 4 * rate / 3)
    check.check('crude pairing', 3 * upper / 2 - 2 < 2 - upper)
    paired = Q('.707')
    check.check('two levels', upper / 2 - (2 - upper) ** 2 / 2 < paired)
    fraction = Q(1998, 1000) * nu * theta / paired
    total = Q('.831')
    check.check('all marks', fraction * paired + (1 - fraction) * upper < total)
    check.check('height', theta / total > Q('1.90'))
    check.check(
        'changed pivot',
        total - nu * theta / 2 < Q('.679') < min(theta - total, theta / Q('2.3')),
    )
    check.check('small pivot scale', Q('1.90') * (1 - 1 / Q('2.3')) > 1)
    check.check(
        'small pivot cost',
        Q(1000, 1998) * paired < cost < min(Q(3, 13) * theta, theta / 3),
    )
    r, s = 2 - theta, 2 * upper - 3
    extra = 5 * upper / 6 - 1
    check.check('order three width', s < 5 * theta / 6 - 1 < extra < 2 - upper)
    full = r * upper + s + r * s + (extra - (2 * theta - 3)) * log_bounds(Q(5, 3))[1]
    check.check('no raised level', full < Q('1.010') < 3 * Q('.337'))
    check.check('raised zero', Q(1002, 3000) * paired < Q('.337'))
    check.check('raised positive', 3 * upper / 16 < Q('.298'))
    check.check('fixed orders', Q('.337') < min(theta - Q('1.010'), theta / 3))
    half = Q('1.049')
    check.check(
        'order two rates', theta - half > half / 2 and 2 * theta / half > Q('3.02')
    )


def order_two(check):
    """Partition v=2^u by all clock and mark changes over 32 dates."""
    cuts = {Q(1), Q(2), Q(3, 2)}
    for j in range(1, 32):
        power = 3**j
        cuts.add(Q(2 ** power.bit_length(), power))
    edges = sorted(cuts)
    check.check('phase cells', len(edges) == 34 and edges[0] == 1 and edges[-1] == 2)
    totals = []
    for left, right in zip(edges[:-1], edges[1:], strict=True):
        v = (left + right) / 2
        counts = [int(v < Q(3, 2)), 1, 1]
        for _ in range(31):
            clock = 1 if 3 * v < 4 else 2
            v *= Q(3, 2**clock)
            counts = [
                sum(counts[: j + clock]) if j or v < Q(3, 2) else 0 for j in range(3)
            ]
        totals.append(sum(counts))
    check.check('largest count', max(totals) == 12546934905)
    check.check('32-date cost', max(totals) ** 125 < 2**4196)


def mark_shifts(check, a, k, g):
    """Compare both unwrappings on a periodic synthetic odd departure list."""
    period = g * k

    def time(i):
        clock = (i + 1) * a // k - i * a // k
        return i * a // k + int(clock == 2 and (i // k) % g == 1)

    def mark(i):
        return 8 * Q(2) ** (time(i) - i * a // k)

    check.check(
        f'positive gaps {a}/{k}, {g}', all(time(i + 1) > time(i) for i in range(period))
    )
    for z in (-2, -1, 1, 2):
        correct = 0
        for i in range(period):
            earlier = i - z
            pivot = k + 1
            lag = time(i + pivot) - time(earlier)
            h = pivot * a - lag * k
            rank = (i * a) % k
            target = Q(2) ** ((rank + h) // k) * mark(i + pivot)
            shift, remainder = divmod(rank - (earlier * a) % k - z * a, k)
            correct += remainder == 0 and target == Q(2) ** shift * mark(earlier)
        check.check(f'shift {z}, {a}/{k}, {g}', correct == period)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    comparisons(check)
    order_two(check)
    for a, k, g in (
        [(84, 53, 2)] if args.quick else [(84, 53, 2), (65, 41, 4), (19, 12, 3)]
    ):
        mark_shifts(check, a, k, g)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
