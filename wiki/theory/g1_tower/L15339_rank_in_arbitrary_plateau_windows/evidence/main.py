"""Check small plateau words with exact arithmetic.

Run with uv run --no-sync python and this file. The default has eleven blocks.
Use --quick for nine. No asymptotic bound is inferred from the sample.
"""

from collections import Counter
from itertools import combinations, permutations, product
from math import gcd

from tools import Checker, evidence_parser


def require(ok, label):
    """Keep checks inside the enumeration active under optimized Python."""
    if not ok:
        raise ArithmeticError(label)


def determinant(rows):
    """Fraction-free elimination on a square."""
    a = [list(row) for row in rows]
    denominator = sign = 1
    n = len(a)
    for j in range(n - 1):
        pivot = next((i for i in range(j, n) if a[i][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            a[pivot], a[j] = a[j], a[pivot]
            sign = -sign
        for i in range(j + 1, n):
            for k in range(j + 1, n):
                value = a[j][j] * a[i][k] - a[i][j] * a[j][k]
                a[i][k], remainder = divmod(value, denominator)
                require(remainder == 0, 'exact division')
        denominator = a[j][j]
    return sign * a[-1][-1]


def pivots(u, h, width):
    rows = [u[i : i + width] for i in range(h)]
    result = []
    for j in range(width):
        r = len(result)
        i = next((i for i in range(r, h) if rows[i][j]), None)
        if i is None:
            continue
        rows[r], rows[i] = rows[i], rows[r]
        for i in range(r + 1, h):
            z, w = rows[i][j], rows[r][j]
            if z:
                values = [w * a - z * b for a, b in zip(rows[i], rows[r], strict=True)]
                divisor = gcd(*values) or 1
                rows[i] = [v // divisor for v in values]
        result.append(j)
    return result


def follow(bits, depth):
    """Solve the final divisibility and check every intervening shortcut."""
    d = 3**depth
    a = 1 << (d.bit_length() - 3)
    c = d - 2**depth
    offset, denom = 0, 1
    powers = [1]
    for bit in bits:
        offset = d * offset + c * denom
        denom *= a << bit
        powers.append(powers[-1] << bit)
    x = -offset * pow(d ** len(bits), -1, denom) % denom or denom
    heads = [x]
    for bit in bits:
        for parity in [1] * depth + [0] * (a.bit_length() - 1 - depth + bit):
            require(x % 2 == parity, 'input parity')
            x = (3 * x + 1) // 2 if parity else x // 2
        require(x * (a << bit) == d * heads[-1] + c, 'block law')
        heads.append(x)
    return a, d, c, powers, [x * u for x, u in zip(heads, powers, strict=True)]


def assignments(u, k):
    sums = [
        sum(u[i + j].bit_length() - 1 for i, j in enumerate(p))
        for p in permutations(range(k))
    ]
    low = min(sums)
    spread = max(sums) - low
    require(spread <= k * k // 4, 'permutation spread')
    return low, spread


def relation(u, y, h, r, a, d, counts):
    """Recover the primitive kernel and compare each complementary minor factor."""
    counts['defects'] += 1
    f = [u[i : i + h + 1] for i in range(r)]

    def minor(indices):
        return determinant([[row[i] for i in indices] for row in f])

    signed = [
        (-1) ** j * minor([i for i in range(r + 1) if i != j]) for j in range(r + 1)
    ]
    divisor = gcd(*signed)
    require(divisor > 0 and signed[-1] != 0, 'shortest degree')
    p = [x // divisor for x in signed]
    counts['zero constants'] += int(p[0] == 0)

    def apply(v, j):
        return sum(b * v[i + j] for i, b in enumerate(p))

    require(all(apply(u, j) == 0 for j in range(h)), 'annihilation on all shifts')
    t = h + 1 - r
    mu, delta = assignments(u, r)
    factor = gcd(*(minor(cols) for cols in combinations(range(h + 1), r)))
    require(
        factor * abs(p[-1]) ** t == abs(signed[-1]),
        'minor factor',
    )
    require(factor % (1 << mu) == 0, 'common power of two')
    for num, den in [(1, 1), (d, a)]:
        norm = sum(abs(b) * num**i * den ** (r - i) for i, b in enumerate(p))
        bound = ((2 * den + num) ** (2 * r * t) * (h + 1) ** r) << (2 * delta)
        require(norm ** (2 * t) <= bound, 'weighted norm')
    first, last = apply(y, 0), apply(y, h)
    require(first * d**h == last * a**h, 'last shifted identity')
    require(first % (a**h * u[h]) == 0, 'initial divisibility')


def test_word(bits, depth, counts):
    n = len(bits)
    a, d, c, u, y = follow(bits, depth)
    profile = [pivots(u, n + 1 - k, k) for k in range(1, n + 1)]
    center = len(profile[(n - 1) // 2])
    require(
        all(len(p) == min(k, n + 1 - k, center) for k, p in enumerate(profile, 1)),
        'rank profile',
    )
    for m in range(1, (n + 1) // 2):
        counts['rectangles'] += 1
        indices = profile[m]
        if len(indices) < m + 1:
            r = next(j for j in range(m + 1) if j not in indices)
            counts['lower degree'] += int(r < m)
            relation(u, y, n - m, r, a, d, counts)

    # Keys use the start and radius, and the matrix has order k+1.
    nonsingular = set()
    for k in range(1, n // 2 + 1):
        for s in range(n - 2 * k + 1):
            v = [t // u[s] for t in u[s:]]
            z = [t // u[s] for t in y[s:]]
            j_det = determinant([z[i : i + k + 1] for i in range(k + 1)])
            mixed = determinant([[z[i], *v[i : i + k]] for i in range(k + 1)])
            require(c**k * mixed == a**k * j_det, 'mixed determinant')
            mu, delta = assignments(v, k)
            require(mixed % (a**k * v[k] * (1 << mu)) == 0, 'mixed divisibility')
            counts['head squares'] += 1
            if j_det:
                nonsingular.add((s, k))
                # Exponentiate twice to remove the half-power of k in (1).
                lhs = (z[0] + 2) * d ** (k + 1) * (1 << delta)
                rhs = a ** (2 * k) * v[k] * (d - 2 * a)
                require(lhs * lhs * k**k > rhs * rhs, 'necessary entry height')
    for bound in range(1, n // 2 + 1):
        for m in range(1, bound + 1):
            if len(pivots(u, n - bound - m, m + 1)) < m + 1:
                continue
            radii = range(m, bound + 1)
            if any((0, k) in nonsingular for k in radii):
                counts['entry alternative'] += 1
            else:
                require(
                    any(
                        all((i - k, k) in nonsingular for k in radii)
                        for i in range(bound + 1, n - bound + 1)
                    ),
                    'common center',
                )
                counts['later alternative'] += 1
    counts['words'] += 1


def expanded(check):
    """Check all shapes of the repeated list against the difference formula."""
    tests = 0
    seen = set()
    added = set()
    for depth in (4, 6):
        for bits in product(range(2), repeat=5):
            a, _, _, powers, values = follow(bits, depth)
            x = values[0]
            data = []
            costs = []
            times = 0
            for _ in range(5 * depth + 1):
                while not x % 2:
                    x //= 2
                    times += 1
                data.append(1 << (times - len(data)))
                costs.append(data[-1] * x)
                x = (3 * x + 1) // 2
                times += 1
            data.pop()
            r = len(pivots(powers, 3, 3))
            g = [powers[i] * (a >> depth) ** i for i in range(5)]
            require(data == [z for z in g for _ in range(depth)], 'odd departures')
            diff = [g[j + 1] - g[j] for j in range(4)]
            rp = len(pivots(diff, 3, 2))
            seen.add(r - rp)
            scaled = [g[i] * (values[i] // powers[i] + 1) for i in range(5)]
            ry = len(pivots(scaled, 3, 3))
            added.add(ry - rp)
            require(costs[-1] == values[-1] * (a >> depth) ** 5, 'last scaled site')
            for k in range(1, len(costs) + 1):
                h = len(costs) + 1 - k
                require(
                    len(pivots(costs, h, k)) == min(h, k, r + (depth - 2) * rp + ry),
                    'scaled site rank',
                )
            for k in range(1, len(data) + 1):
                h = len(data) + 1 - k
                require(
                    len(pivots(data, h, k)) == min(h, k, r + (depth - 1) * rp),
                    'expanded rank',
                )
                tests += 1
    check.check(
        'extra column in the five-block sample', added == {1}, str(sorted(added))
    )
    check.check(
        'all expanded shapes', tests == 1600 and seen == {0, 1}, str((tests, seen))
    )


def rotation(check):
    """Rational arithmetic for the two-sided lower bound in Section 8."""
    check.check('lower integer slope', 3**12 > 2**19)
    weights = [t - t // 2 - t // 3 - t // 5 + t // 30 for t in range(30)]
    check.check(
        'period of factorial weights', min(weights) >= 0 and weights[1:6] == [1] * 5
    )
    constants = [1225, 1200, 1176]
    check.check('residue products', 1225 * 1200 * 1176 * 2 == (70 * 840) ** 2)
    check.check(
        'series divisibilities',
        all((70 * 840) % n == 840**2 % n == 0 for n in constants),
    )
    check.check(
        'integration endpoints', all(840 % i == 0 for i in [35, 40, 42, 30, 28])
    )
    check.check('factorial rate', 2**55 * 3**20 * 5**12 * 50**25 < 30**2 * 913**25)
    check.check('circle factors', 53 * 55 * 60**2 * 65 * 67 < 8192 * 25**2 * 95**2)
    check.check(
        'odd exponent choice', (8192 * 253) ** 20 * 913**111 < (251 * 50) ** 111
    )
    upper = lower = 0
    for i in range(4900):
        j = i + 1
        require(
            251 * j * max(abs(2500 - i), abs(2500 - j)) * (4900 - i)
            < 100 * (122500 - j) ** 2,
            ('absolute', i),
        )
        upper += 1
        if 1024 <= i < 1089:
            require(
                253 * i * (2500 - j) * (4900 - j) > 100 * (122500 - i) ** 2,
                ('positive', i),
            )
            lower += 1
    check.check('coverage of the signed interval bounds', (upper, lower) == (4900, 65))


def main():
    args = evidence_parser(__doc__).parse_args()
    length, depth = (9, 4) if args.quick else (11, 6)
    check = Checker()
    counts = Counter()
    for word in product(range(2), repeat=length):
        test_word(word, depth, counts)
    print('Cases', dict(counts))
    check.check('all block words', counts['words'] == 2**length)
    check.check(
        'all possible widths', counts['rectangles'] == (length // 2) * 2**length
    )
    for key in (
        'defects',
        'lower degree',
        'zero constants',
        'entry alternative',
        'later alternative',
    ):
        check.check(f'sample contains {key}', counts[key] > 0)
    check.check('depth margins for log base two of three', 2**158 < 3**100 < 2**159)
    expanded(check)
    rotation(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
