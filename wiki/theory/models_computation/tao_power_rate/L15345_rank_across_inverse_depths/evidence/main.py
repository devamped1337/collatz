"""Check the rational margins and exact finite inverse paths for L15345.

Run at the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15345_rank_across_inverse_depths/evidence/main.py
The full run takes a few seconds or less in the repository environment.
Quick mode reduces the constant-gap families. No test assumes escape.
"""

from fractions import Fraction as F
from functools import cache
from math import comb, prod

from tools import Checker, evidence_parser


def margins(check):
    # Closed rational bounds, with room for the vanishing errors in the proof.
    theta = F(317, 200)
    low = F(198, 125)
    beta = theta - 1
    gamma = F(5, 2) - low
    extra = F(161, 500)
    check.check('binary log three', 3**125 > 2**198 and 3**200 < 2**317)
    check.check('binary log five quarters', 5**500 < 2**1161)
    check.check('phase gain ratio', 16 * 2 * 4 > 9 * 9)
    check.check(
        'large strip aspect', theta * F(3, 16) / (1 + F('4.94') * F(3, 16)) < F('.16')
    )
    z = F('.16')
    other = F('3.5') + (beta + gamma * z) / (1 - 2 * z)
    check.check('second branch', other < F('4.61'))
    for a, c, price in (
        (F('.95'), F('.01'), F('5.01')),
        (F('.906311'), F('.019'), F('4.94')),
    ):
        label = str(a)
        check.check('outgoing coefficient ' + label, (1 - a) * beta < (1 - z) / 2)
        check.check('aspect derivative ' + label, a * (price - 2 * theta) > gamma)
        check.check('price at zero ' + label, F('3.5') + a * theta < price)
        check.check(
            'fixed height slope ' + label,
            beta * (1 - a / (1 + price * c)) < (1 - z) / 2,
        )
        p = F('3.5') + theta * (a + gamma * c) / (1 + (price - 2 * theta) * c)
        check.check('vanishing phase error ' + label, c * max(other, p) < 1 - a)
        check.check('short terminal strip ' + label, F(3, 16) * (price + extra) < 1)

    check.check(
        'single terminal and other logarithms',
        log2_bounds(F(5, 3))[1] < F('.737')
        and log2_bounds(F(5, 2))[1] < F('1.322')
        and log2_bounds(F(20, 11))[1] < F('.863')
        and log2_bounds(F(50, 41))[1] < F('.287'),
    )
    ln2min, ln2max = natural(2)
    check.check(
        'derivative lower bound for the saving',
        ln2max < F('.694')
        and 3 / (8 * ln2max) - F('.25') > F('.29')
        and 1 / ln2min < F('1.443'),
    )
    c = F('.234')
    price = F('4.27')
    check.check('finite height and length', c * price == F('.99918'))
    for rate, chord in [(theta, F('.295')), (1, F('.153'))]:
        check.check(
            f'finite aspect at {rate}', rate * c / (1 + (price - 2 * rate) * c) < chord
        )
    for k, target in [(F('.153'), F('.147')), (F('.295'), F('.215'))]:
        check.check(
            f'concavity chord at {k}', k * (F('.29') - log2_bounds(k)[1] / 4) > target
        )
    k = F('.3')
    check.check(
        'increasing saving',
        F('.29') - log2_bounds(k)[1] / 4 - F('1.443') / 4 > 0
        and k * (F('.29') - log2_bounds(k)[0] / 4) < F('.218')
        and F('2.3') * F('.218') < F('.737'),
    )
    base = F('3.822') + F('1.5') * F('.295')
    slope = F('.263') + beta * F('.295') - F('1.5') * F('.142')
    linear = slope - F('.215')
    quadratic = beta * F('.142') - F('.068')
    check.check(
        'coefficient of the main norm',
        (base, linear, quadratic) == (F('4.2645'), F('.007575'), F('.01507'))
        and base + linear**2 / (4 * quadratic) < F('4.266'),
    )
    check.check(
        'projection at small right fraction',
        slope > 0 and base + slope * F('.02') < price,
    )
    secondary = extra + beta * F('.295') + F('.218') - F('.584') * (2 + 1 / F('.295'))
    check.check(
        'coefficient of the second norm',
        secondary < -F('2.4')
        and F('4.085') + F('1.5') * F('.295') - F('.215') - F('2.4') * F('.02')
        == F('4.2645')
        and F('4.085') + F('1.5') * F('.295') - F('.215') + secondary * F('.02')
        < F('4.2645'),
    )
    for w, limits in [
        (F(33, 40), [(1, '.530')]),
        (
            F(2, 3),
            [(1, '.489'), (F(2, 3), '.249'), (F(1, 3), '.060'), (F(11, 20), '.170')],
        ),
        (F(2), [(1, '.690'), (F(2, 3), '.435'), (F(41, 50), '.556')]),
    ]:
        for u, limit in limits:
            check.check(
                f'derivative volume {w} at radius {u}',
                derivative_price(w, F(u)) < F(limit),
            )
    check.check('table row one', theta + beta * F(40, 33) + F('.530') < F(113, 40))
    check.check(
        'table row two',
        theta + beta * F(3, 2) + F('.489') < F('2.96')
        and F(8, 3) - theta - beta * F(3, 2) > F('.204')
        and F('2.96') * F(3, 8) < low,
    )
    check.check(
        'table row three',
        theta + beta / 2 + F('.690') < F('2.57')
        and F(100, 41) - theta - beta / 2 > F('.561')
        and F('2.57') * F('.41') < F('1.054'),
    )
    check.check('outgoing nonzero', beta * F(3, 2) + F('.489') < F('1.367') < low)
    check.check(
        'negative minimum',
        F('.060') + theta * F('.087') < F('.204')
        and F('.584') * F('.087') + F('.204') - F('.249') > 0,
    )
    for w, cap, start, cost, outer, point, loss, constant, rate in [
        (F(2, 3), '.190', '.204', '.489', '.249', '.170', '.863', '.020', '1.715'),
        (F(2), '.258', '.561', '.690', '.435', '.556', '.287', '.01', '1.72'),
    ]:
        cap, start, cost, outer, point, loss, constant, rate = map(
            F, (cap, start, cost, outer, point, loss, constant, rate)
        )
        check.check(
            f'nonnegative minimum at {w}',
            w * (cost - start) <= cap
            and F('.584') * rate > 1
            and (w < 1 or start > outer)
            and constant + rate * cap < min(1, w)
            and all(
                point + loss * (constant + rate * z) < start + z / w
                for z in (F(0), cap)
            ),
        )


@cache
def natural(x):
    """Enclose ln(x) on [1,2] by integrating the geometric series."""
    x = F(x)
    if not 1 <= x <= 2:
        raise ValueError('expected a reduced logarithm argument')
    z = (x - 1) / (x + 1)
    lower = 2 * sum(z**i / i for i in range(1, 24, 2))
    return lower, lower + 2 * z**25 / (25 * (1 - z * z))


@cache
def log2_bounds(x):
    x = F(x)
    if x <= 0:
        raise ValueError('positive argument required')
    e = x.numerator.bit_length() - x.denominator.bit_length()
    x /= F(2) ** e
    if x < 1:
        e -= 1
        x *= 2
    a, b = natural(x)
    lo, hi = natural(2)
    return e + a / hi, e + b / lo


def derivative_price(w, u):
    """Upper endpoint in the off-circle comparison (3a)."""
    value = (
        (
            (1 + 2 * w) ** 2 * log2_bounds(1 + 2 * w)[1]
            - 2 * (1 + w) ** 2 * log2_bounds(1 + w)[0]
        )
        / (4 * w)
        - w * log2_bounds(w)[0] / 2
        - w
    )
    return (
        value
        + log2_bounds(u)[1] / 2
        + (F(1, 2) + 1 / (4 * w)) * log2_bounds((1 + u) ** 2 / (4 * u))[1]
    )


def require(condition, label):
    if not condition:
        raise ArithmeticError(str(label))


def det(mat):
    a = [list(map(F, row)) for row in mat]
    n = len(a)
    result = F(1)
    for j in range(n):
        pivot = next((i for i in range(j, n) if a[i][j]), None)
        if pivot is None:
            return F(0)
        if pivot != j:
            result = -result
            a[pivot], a[j] = a[j], a[pivot]
        result *= a[j][j]
        for i in range(j + 1, n):
            c = a[i][j] / a[j][j]
            for k in range(j, n):
                a[i][k] -= c * a[j][k]
    return result


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def gram(rows):
    return [[dot(a, b) for a in rows] for b in rows]


def shifts(P, s):
    return [[0] * i + P + [0] * (s - 1 - i) for i in range(s)]


def projections(check):
    count = 0
    for P in [[1], [1, 0, 2], [0, 3, -1], [2, -3, 5, -7], [0, 0, 1]]:
        for w in (F(2, 3), F(1), F(5, 4)):
            B = [v * w**j for j, v in enumerate(P)]
            r = len(P) - 1
            for n in range(1, 6):
                S = shifts(B, n)
                G = gram(S)
                V = det(G)
                for y in (F(1), F(2, 3), F(1, 4)):
                    u = [y**i for i in range(n)]
                    # Lagrange multiplier for minimizing a^T G a under u^T a=1.
                    aug = [row + [u[j]] for j, row in enumerate(G)] + [u + [0]]
                    minimum = -V / det(aug)
                    M = [c - y * d for c, d in zip([0] + B, B + [0], strict=True)]
                    ratio = V / det(gram(shifts(M, n - 1)))
                    require(minimum == ratio, 'minimum==ratio')
                    require(
                        ratio**n <= V * (1 + y) ** (2 * r * n),
                        'ratio**n<=V*(1+y)**(2*r*n)',
                    )
                    count += 1
    check.check(
        'exact constrained minima and both projection bounds', count == 225, str(count)
    )


def derivative_controls(check):
    count = 0
    for d in range(1, 7):
        for t in range(1, 7):
            H = d + t
            for y in (F(1), F(2, 3), F(1, 3), F(11, 20)):
                J = [
                    [comb(j, i) * y ** (j - i) if j >= i else 0 for j in range(H)]
                    for i in range(t)
                ]
                B = [comb(t, i) * (-y) ** (t - i) for i in range(t + 1)]
                jet = det(gram(J))
                require(jet == det(gram(shifts(B, d))), 'jet==det(gram(shifts(B,d)))')
                if y == 1:
                    require(
                        jet
                        == prod(
                            F(comb(H + i, 2 * i + 1), comb(2 * i, i)) for i in range(t)
                        ),
                        'jet==prod(F(comb(H+i,2*i+1),comb(2*i,i)) for i in range(t))',
                    )
                count += 1
    check.check('derivative determinants at four radii', count == 144, str(count))


def outgoing(check):
    for R in range(4, 23, 2):
        L = R + 1
        v = 2 ** (R + 1) - 1
        require(v % 3 == 1 and 2**R < v < 2 ** (R + 1), 'v%3==1 and 2**R<v<2**(R+1)')
        C = {0: v}
        for i in range(R):
            require(
                C[i] >= v and (3 * C[i] + 1) % 4 == 2, 'C[i]>=v and (3*C[i]+1)%4==2'
            )
            C[i + 1] = (3 * C[i] + 1) // 2
        for j in range(-1, -L - 1, -1):
            C[j] = v * (2 * C[j + 2] - 3 * C[j + 1])
        G = {j: 2 * C[j + 1] - 3 * C[j] for j in range(-L, R)}
        require(
            G[-1] == -v and all(G[j] == 1 for j in range(R)),
            'G[-1]==-v and all(G[j]==1 for j in range(R))',
        )
        for Z, end in ((C, 1), (G, 0)):
            require(
                all(
                    Z[j] + 3 * v * Z[j + 1] - 2 * v * Z[j + 2] == 0
                    for j in range(-L, end)
                ),
                'all(Z[j]+3*v*Z[j+1]-2*v*Z[j+2]==0 for j in range(-L,end))',
            )
        square = [[G[i + j - R + 1] for i in range(R)] for j in range(R)]
        check.check(
            f'order-one obstruction at R={R}',
            G[-1] == -v and abs(det(square)) == (v + 1) ** (R - 1),
        )


def step(x):
    n = 3 * x + 1
    g = (n & -n).bit_length() - 1
    return n >> g, g


def determinant(rows):
    if not rows:
        return 1
    return sum(
        (-1) ** i * value * determinant([r[:i] + r[i + 1 :] for r in rows[1:]])
        for i, value in enumerate(rows[0])
    )


def square(data, n):
    return [data[i : i + n] for i in range(n)]


def profile(pairs):
    c = [F(2) ** (d - h) * x for d, (x, h) in enumerate(pairs)]
    return [2 * x - 3 * y for x, y in zip(c[:-1], c[1:], strict=True)]


@cache
def paths(y, d):
    """Compare all unit paths with gaps in the proven search range."""
    if not d:
        return (y, 0), (y, 0)
    short = []
    phase = []
    for gap in range(1, max(3 * d + 1, d + 4) + 1):
        x, r = divmod((y << gap) - 1, 3)
        if r or not x % 3:
            continue
        (u, h), (w, k) = paths(x, d - 1)
        short.append((u, h + gap))
        phase.append((w, k + gap))
    return (
        min(short, key=lambda p: p[::-1]),
        min(phase, key=lambda p: F(p[0], 1 << p[1])),
    )


def changes(check):
    opt = [
        (127, 0),
        (169, 2),
        (901, 6),
        (1201, 8),
        (1601, 10),
        (1067, 11),
        (2845, 14),
        (3793, 16),
    ]
    fast = opt.copy()
    fast[2:4] = [(451, 5), (601, 7)]
    fast[6:8] = [(1423, 13), (1897, 15)]
    for d in range(8):
        check.check(f'127 minima depth {d}', paths(127, d) == (fast[d], opt[d]))
        for label, (x, h) in zip(['short', 'cost'], [fast[d], opt[d]], strict=True):
            for _ in range(d):
                x, g = step(x)
                h -= g
            check.check(f'{label} arrival depth {d}', (x, h) == (127, 0))
    check.check(
        'cost determinant', determinant(square(profile(opt), 4)) == F(-13, 2**24)
    )
    check.check(
        'shortest determinant', determinant(square(profile(fast), 4)) == F(-539, 2**24)
    )
    mixed = opt.copy()
    mixed[2] = fast[2]
    dif = [512 * x for x in profile(mixed)]
    check.check('mixed increments', dif == [256, -64, 80, 8, 8, 2, 1])
    check.check('mixed lower rank', determinant(square(dif, 3)) != 0)
    check.check(
        'mixed upper rank',
        all(-b - 2 * c + 12 * d == 0 for _, b, c, d in square(dif, 4)),
    )


def families(check, limit):
    for n in range(2, limit + 1):
        for before in range(n + 1):
            x = 3 * 2 ** (n + 1) - 1
            expected = 3 ** (before + 1) * 2 ** (n - before + 1) - 1
            gaps = []
            entries = []
            for j in range(n + 1):
                entries.append(x)
                if j < n:
                    x, g = step(x)
                    gaps.append(g)
            if (
                entries[before] != expected
                or any(x % 3 == 0 for x in entries)
                or gaps != [1] * n
                or any(
                    2 * y - 3 * x != 1
                    for x, y in zip(entries[:-1], entries[1:], strict=True)
                )
            ):
                raise ValueError((n, before))
        check.check(f'all splits length {n}', entries[-1] == 2 * 3 ** (n + 1) - 1)
    # Construct the first large gap by lifting the exponent one trit at a time.
    for y in [1, 5, 127]:
        modulus = 3
        period = 2
        g = 1 if y % 3 == 2 else 2
        for n in range(1, 9):
            modulus *= 3
            g = next(
                h
                for h in range(g, g + 3 * period, period)
                if (pow(2, h, modulus) * y + 2) % modulus == 0
            )
            period *= 3
            gap = g + period
            x = ((y << gap) - 1) // 3
            data = [(y, 0), (x, gap)]
            for i in range(1, n):
                x = ((x + 1) * 2) // 3 - 1
                data.append((x, gap + i))
            if any(u % 3 == 0 or u < 1 or u % 2 == 0 for u, h in data):
                raise ValueError((y, n, 'source'))
            if any(
                step(data[i][0]) != (data[i - 1][0], gap if i == 1 else 1)
                for i in range(1, n + 1)
            ):
                raise ValueError((y, n, 'gap'))
            check.check(
                f'free incoming {y} at {n}', profile(data) == [F(2) ** (1 - gap)] * n
            )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    margins(check)
    projections(check)
    derivative_controls(check)
    outgoing(check)
    changes(check)
    if args.quick:
        print('Quick run checks all-ones paths through length 6 instead of 24.')
    families(check, 6 if args.quick else 24)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
