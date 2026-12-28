"""Rational bounds for the frequency of three halvings on an odd cycle.

Run at the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15530_three_halvings_between_odd_sites/evidence/main.py
The default checks all rates and compares short transfers with enumeration.
Use --quick for the rows at spread four and the five-step comparison.
The repository tools are required. Allow about twelve seconds in full and
one second in quick mode. There is no known sequence of cycles on which
to test the asymptotic assertion.
"""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import combinations_with_replacement, product
from math import ceil, isqrt

from tools import Checker, evidence_parser

# Spread, phase cutoff, lower frequency and its r, d, B, then upper
# frequency and its B. For the upper bound use r=1/7 and d=1/4.
ROWS = (
    ('4', '.000001', '.0082', 18, 8, 2, '.174', 2),
    ('4.05', '.018', None, None, None, None, '.1785', 4),
    ('4.1', '.0357', '.0064', 24, 10, 6, '.1804', 4),
    ('4.2', '.0704', '.00485', 32, 14, 6, '.1865', 4),
    ('4.3', '.1044', '.00353', 44, 16, 6, '.1925', 4),
    ('4.4', '.1376', '.00242', 64, 22, 6, '.1984', 4),
    ('4.5', '.17', '.00148', 112, 40, 6, '.2042', 4),
    ('4.6', '.2017', '.00082', 224, 80, 8, '.2085', 4),
    ('4.7', '.2327', '.00026', 768, 256, 8, '.2127', 4),
    ('4.73', '.242', '.00012', 4096, 2048, 10, None, None),
    ('4.74', '.245', '.000074', 16384, 8192, 10, None, None),
    ('4.75', '.24793', '.000047', 32768, 16384, 12, '.2147', 4),
    ('4.76', '.251', '.00002', 32768, 16384, 10, None, None),
    ('4.768', '.2534', '.000002', 65536, 32768, 12, '.2156', 4),
    ('4.77', '.2539894', '.0000001', 2**21, 2**20, 20, '.2157', 4),
)
# Further lower frequencies and the savings for a positive frequency.
SHORTER = {'4.1': ('.0054', '.049'), '4.3': ('.0024', '.0255')}


def require(condition, detail):
    if not condition:
        raise ArithmeticError(str(detail))


def series(x):
    """Enclose half the natural logarithm on [1,2]."""
    require(1 <= x <= 2, x)
    z = (x - 1) / (x + 1)
    total = sum(z**k / k for k in range(1, 48, 2))
    return total, total + z**49 / (49 * (1 - z**2))


LOW, HIGH = series(Q(2))


@cache
def logs(x):
    """Enclose the binary logarithm of a positive rational."""
    x = Q(x)
    k = x.numerator.bit_length() - x.denominator.bit_length()
    if x < Q(2) ** k:
        k -= 1
    a, b = series(x / Q(2) ** k)
    return k + a / HIGH, k + b / LOW


THETA, TOP = logs(3)
ALPHA = THETA - 1


def cells(arc, dates):
    """Use the lower rotation endpoint and bound each width error."""
    cuts = sorted({(x - j * ALPHA) % 1 for j in range(dates) for x in (0, arc)})
    require(len(cuts) == 2 * dates and cuts[0] == 0, (arc, dates))
    error = 2 * dates * (TOP - THETA)
    for left, right in zip(cuts, cuts[1:] + [Q(1)], strict=True):
        require(right - left > error, (arc, left, right))
        start = (left + right) / 2
        phases = [(start + j * ALPHA) % 1 for j in range(dates)]
        extra = [x < arc for x in phases]
        shifts = [1 + int(x + ALPHA >= 1) for x in phases[:-1]]
        yield extra, shifts, right - left, error


def alphabet(extra):
    return (1, 2, 4) if extra else (2, 4)


def signed(marks):
    return sum(marks[:2]) - sum(marks[2:])


def coordinate(marks, t):
    """Relabel the two positive or two negative words, or exchange signs."""
    if len(marks) == 1:
        return marks, t
    a, b = tuple(sorted(marks[:2])), tuple(sorted(marks[2:]))
    return min((a + b, t), (b + a, -t))


@cache
def states(extra, bound):
    letters = alphabet(extra)
    if bound is None:
        return [((x,), 0) for x in letters]
    return sorted(
        {
            coordinate(marks, t)
            for marks in product(letters, repeat=4)
            for t in range(-bound, bound + 1)
            if (t - signed(marks)) % 4 == 0
        }
    )


def diagonals(marks, index):
    return tuple(index[coordinate(a + a, 0)] for a in (marks[:2], marks[2:]))


@cache
def transfer(extra, following, f, d, bound):
    """Sum ordered predecessor contributions for every prescribed endpoint."""
    source = {s: i for i, s in enumerate(states(extra, bound))}
    target = states(following, bound)
    outside = {}
    rows = []
    for end, t in target:
        row = Counter()
        for start in product(alphabet(extra), repeat=len(end)):
            weight = 1
            for x, y in zip(start, end, strict=True):
                z = (1 << f) * y
                if z <= x:
                    break
                require(z <= 8 * x, (x, y, f))
                weight *= d.denominator if z == 8 * x else d.numerator
            else:
                if bound is None:
                    i = source[start, 0]
                else:
                    g = signed(start)
                    prev, rem = divmod((1 << f) * t - g, 3)
                    if rem:
                        continue
                    require((prev - g) % 4 == 0, (start, end, t, f))
                    if abs(prev) <= bound:
                        i = source[coordinate(start, prev)]
                    else:
                        pair = diagonals(start, source)
                        i = outside.setdefault(pair, len(source) + len(outside))
                row[i] += weight
        rows.append(tuple(row.items()))
    caps = []
    if bound is not None:
        index = {s: i for i, s in enumerate(target)}
        caps = [diagonals(end, index) for end, _ in target]
    return rows, tuple(outside), caps


def mean(a, b, up):
    v = a * b
    root = isqrt(v)
    return root + int(up and root * root != v)


def apply(vector, step, up):
    rows, outside, caps = step
    extended = vector + [mean(vector[i], vector[j], up) for i, j in outside]
    raw = [sum(extended[i] * w for i, w in row) for row in rows]
    if not caps:
        return raw
    return [
        min(a, mean(raw[i], raw[j], up)) for a, (i, j) in zip(raw, caps, strict=True)
    ]


def upper(x, scale):
    return Q(ceil(scale * x), scale)


@cache
def rate(d, arc, bound, length):
    """Bound log growth by comparing N+1 transitions with their last N."""
    total = 0
    scale = 2**36
    factor = d.numerator ** (1 if bound is None else 4)
    for extra, shifts, width, error in cells(arc, length + 2):
        high = [scale] * len(states(extra[0], bound))
        low = [scale] * len(states(extra[1], bound))
        for j, f in enumerate(shifts):
            step = transfer(extra[j], extra[j + 1], f, d, bound)
            high = apply(high, step, True)
            if j:
                low = apply(low, step, False)
        require(
            all(b or not a for a, b in zip(high, low, strict=True)), (arc, d, bound)
        )
        ratio = max(Q(a, b * factor) for a, b in zip(high, low, strict=True) if b)
        value = upper(logs(upper(ratio, scale))[1], scale)
        total += width * value + error * abs(value)
    return total


def certify(check, spread, arc, endpoint, loss, r, d, bound):
    """Recompute the two rates, then verify the scalar inequalities."""
    p = Q(endpoint)
    require(r > 1 and d > 1 or 0 < r < 1 and 0 < d < 1, (r, d))
    length = 28 if bound == 20 else 20
    scale = 10**7
    c = upper(rate(r, arc, None, length) + p * logs(r)[1], scale)
    moment = upper(rate(d, arc, bound, length) + 4 * p * logs(d)[1], scale)
    base = THETA / 3
    rho = (1 - loss) * base

    def margin(u):
        return base * (1 / u - Q(1, 2) - loss) - (1 - u) * moment

    # Bisection only selects the test point. Check it directly.
    left, right = Q(2, 3), Q(3, 4)
    for _ in range(32):
        u = (left + right) / 2
        if margin(u) > 0:
            right = u
        else:
            left = u
    u = upper(right, scale) + Q(1, scale)
    nu = 3 - 2 / u
    x = 3 * u / 2 - 1
    b = moment * u / 2 - 2 * rho
    a = c * (1 - u / 2) + b
    w = 3 * c - moment
    g = rho + b - (moment - 2 * c) * x
    direction = 'lower' if r > 1 else 'upper'
    label = f'{spread} {direction} {endpoint} chi={loss}'
    check.check(
        label,
        Q(2, 3) < u < Q(3, 4)
        and 0 < 2 * nu < 1 - loss
        and margin(u) > 0
        and 0 < a < w * x
        and g > 0
        and g**2 > 4 * w * a * x,
        str((c, moment, u)),
    )
    print('    10^7 times c, L, u', *(int(z * scale) for z in (c, moment, u)))


def compare(check, length, arc, weights, bounds):
    """Build residues from whole words and convolve pairs directly."""
    modulus = 3**length
    tested = 0
    for extra, shifts, _, _ in cells(arc, length + 1):
        letters = [alphabet(flag) for flag in extra]
        coeff = [3 ** (length - j - 1) << sum(shifts[:j]) for j in range(length)]
        divide = pow(2 ** sum(shifts), -1, modulus)
        for d in weights:
            paths = {x: Counter() for x in letters[-1]}
            for word in product(*letters):
                gaps = [
                    f + y.bit_length() - x.bit_length()
                    for x, y, f in zip(word[:-1], word[1:], shifts, strict=True)
                ]
                if min(gaps) < 1:
                    continue
                require(max(gaps) <= 3, (word, gaps))
                k = gaps.count(3)
                value = d.denominator**k * d.numerator ** (length - k)
                carry = sum(a * x for a, x in zip(coeff, word[:-1], strict=True))
                paths[word[-1]][carry * divide % modulus] += value
            pairs = {}
            for a, b in combinations_with_replacement(letters[-1], 2):
                counts = Counter()
                for x, wx in paths[a].items():
                    for y, wy in paths[b].items():
                        counts[(x + y) % modulus] += wx * wy
                pairs[a, b] = counts
            for bound in (None, *bounds):
                vec = [1] * len(states(extra[0], bound))
                for j, f in enumerate(shifts):
                    step = transfer(extra[j], extra[j + 1], f, d, bound)
                    vec = apply(vec, step, True)
                for (end, t), cap in zip(states(extra[-1], bound), vec, strict=True):
                    if bound is None:
                        require(cap == sum(paths[end[0]].values()), (end, d))
                    else:
                        a, b = pairs[end[:2]], pairs[end[2:]]
                        actual = sum(wx * b[(x - t) % modulus] for x, wx in a.items())
                        require(cap >= actual, (end, d, t, cap, actual))
                    tested += 1
    expected = {5: 1816, 7: 3032}
    check.check(
        f'{length} transitions, {tested} terminal comparisons',
        tested == expected[length],
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    compare(check, 5, Q('.24793'), (8, Q(1, 4)), (2, 12))
    if not args.quick:
        compare(check, 7, Q('.2539894'), (2**20, Q(1, 4)), (20,))
    count = 0
    rows = ROWS[:1] if args.quick else ROWS
    for spread, arc, lower, r, d, bound, higher, high_bound in rows:
        arc = Q(arc)
        require(logs(Q(spread) / 4)[1] < arc < Q('.26'), spread)
        if lower is not None:
            certify(check, spread, arc, lower, Q('.000001'), r, d, bound)
            count += 1
        if higher is not None:
            certify(
                check, spread, arc, higher, Q('.0001'), Q(1, 7), Q(1, 4), high_bound
            )
            count += 1
        if spread in SHORTER:
            threshold, loss = SHORTER[spread]
            certify(check, spread, arc, threshold, Q('.0001'), r, d, bound)
            certify(check, spread, arc, '0', Q(loss), 65536, 65536, 4)
            count += 2
    check.check('all specified endpoints', count == (2 if args.quick else 30))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
