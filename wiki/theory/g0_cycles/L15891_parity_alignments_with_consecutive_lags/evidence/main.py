"""Check the interval covers, rate comparisons, and mark identity in L15891.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15891_parity_alignments_with_consecutive_lags/evidence/main.py
Both modes use integers and rationals and take a few seconds or less.
Use --quick for one synthetic clock instead of three. The finite lists
test variable lags without assuming any long cycle exists.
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
    theta = log_bounds(3)[0]
    limit = Q('.405')
    for ceiling, radius, target in [
        (Q('4.5'), Q('.05'), Q(2, 3)),
        (Q('5.05'), Q('.088'), Q('.485')),
        (Q(98, 19), Q('.097'), Q('.416')),
    ]:
        for q in (2, 3, 8):
            sphere(check, q, radius, limit, theta / ceiling, target)
    check.check('intermediate gaps', min(theta * Q(7, 27), theta / 3) > limit)
    check.check('height floor', theta / Q('.893') > Q('1.35'))
    check.check(
        'positive displacement', min(theta / Q('2.35'), theta - Q('.893')) > Q('.673')
    )
    check.check('new pivot', (Q('.893') + Q('.452')) / 2 < Q('.673'))
    check.check('local cost', Q('.607') / 2 < Q('.304') < Q('.192') * theta)


def cover(check, count, spread, width, expected):
    """Bound all types throughout every interval, including its endpoints."""
    lo, hi = Q('1.58496'), Q('1.58497')
    theta, upper = log_bounds(3)
    check.check('clock bounds', lo < theta <= upper < hi)
    actual = 1 + log_bounds(spread / 4)[1]
    check.check(f'width for {count} lags', actual + 4 * (hi - lo) < width < 2 * lo - 2)

    def cost(f):
        if f <= 0:
            return Q(0)
        if f <= 1:
            return f - (2 - hi) * max(0, f - hi + 1)
        return 1 - (2 - hi) ** 2 + (2 - lo) * (f - 1)

    check.check(f'full cost for {count} lags', cost(width) < Q('.893'))
    for pivot in range(count):
        others = sorted(
            (
                cost(width - abs(z * lo - b + pivot))
                for z in range(-4, 5)
                for b in range(count)
                if z or b != pivot
            ),
            reverse=True,
        )
        check.check(
            f'zero displacement, {count} lags, pivot {pivot}',
            others[0] < Q('.607') and others[1] < Q('.452'),
        )

    limit = Q('.405')
    pending = [(Q(0), hi, 0)]
    leaves = []
    while pending:
        left, right, depth = pending.pop()
        total = Q(0)
        for offset in range(-2, 3):
            for b in range(count):
                center = b - offset * lo
                distance = max(0, left - center, center - right)
                rate = cost(width - distance)
                if rate > limit:
                    total += 1 - limit / rate
        if total <= 1:
            leaves.append((left, right))
            continue
        if depth >= 12:
            check.check(
                f'unresolved interval for {count} lags', False, f'{left}, {right}'
            )
            return
        mid = (left + right) / 2
        pending.extend([(mid, right, depth + 1), (left, mid, depth + 1)])
    check.check(f'leaf count for {count} lags', len(leaves) == expected)
    check.check(
        f'complete cover for {count} lags',
        leaves[0][0] == 0
        and leaves[-1][1] == hi
        and all(a[1] == b[0] for a, b in zip(leaves[:-1], leaves[1:], strict=True)),
    )


def shifts(check, k, a, expected):
    """Use matching departure times to test (1) against direct unwrapping."""
    exponents = [2]
    for i in range(1, k):
        clock = i * a // k - (i - 1) * a // k
        exponents.append(max((i + 1) ** 2 % 3, exponents[-1] + 1 - clock))

    def time(i):
        return i * a // k + exponents[i % k] - exponents[0]

    check.check(f'positive gaps {a}/{k}', all(time(i + 1) > time(i) for i in range(k)))
    matches = correct = 0
    for c in range(1, a - 2):
        base = (c * k + a - 1) // a
        for j in range(k):
            b = j // 4 % 3
            for z in range(-2, 3):
                if time(j + base + z) - time(j) != c + b:
                    continue
                i = j + z
                phase = (i * a) % k
                for pivot in range(3):
                    h = base * a - (c + pivot) * k
                    lifted = exponents[(i + base) % k] + (phase + h) // k
                    shift, remainder = divmod(phase - (j * a) % k - z * a, k)
                    matches += 1
                    correct += (
                        remainder == 0 and lifted == exponents[j] + b - pivot + shift
                    )
    check.check(f'variable lag matches {a}/{k}', correct == matches == expected)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    comparisons(check)
    cover(check, 2, Q('4.45'), Q('1.154'), 6)
    cover(check, 3, Q('4.10'), Q('1.036'), 41)
    shifts(check, 12, 19, 360)
    if not args.quick:
        shifts(check, 41, 65, 4806)
        shifts(check, 53, 84, 8121)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
