"""Check the alphabets and cost bounds for disjoint translates.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15892_witness_gaps_and_disjoint_translates/evidence/main.py
Both modes use Python integers, fractions, and the repository tools.
Allow a few seconds. Use --quick for alternating vectors through length
six instead of twelve. No nontrivial positive cycle is available to test.
The checks cover finite steps of the proof, not the asymptotic estimates.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
from math import comb, isqrt

from tools import Checker, evidence_parser


def vector(line):
    return tuple(map(Q, line.split()))


@cache
def logs(x):
    """Bound the binary logarithm by a series with geometric remainder."""

    def series(y):
        if not 1 <= y <= 2:
            raise ArithmeticError(y)
        z = (y - 1) / (y + 1)
        low = sum(z**j / j for j in range(1, 40, 2))
        return low, low + z**41 / (41 * (1 - z**2))

    k = x.numerator.bit_length() - x.denominator.bit_length()
    if x < Q(2) ** k:
        k -= 1
    a, b = series(x / Q(2) ** k)
    c, d = series(Q(2))
    grid = 10**15
    return k + Q(a * grid // d, grid), k + Q(1 + b * grid // c, grid)


def entropy(x):
    if x == 0:
        return Q(0), Q(0)
    a, b = logs(1 / x)
    c, d = logs(1 / (1 - x))
    return x * a + (1 - x) * c, x * b + (1 - x) * d


def root(x):
    grid = 10**15
    a = isqrt(x * grid**2 // 1)
    return Q(a, grid), Q(a + 1, grid)


def check_slice(n, a, j):
    """Compare the alternating vector at a positive entry with its scalar."""
    pairs = range(0, 2 * j, 2)
    start = set(pairs) | set(range(2 * j, a + j))
    result = 0
    for word in combinations(range(n), a):
        sign = 1
        for i in pairs:
            sign *= (i in word) - (i + 1 in word)
        result += sign * 3 ** len(start.intersection(word))
    return result == 2**j * sum(
        comb(a - j, k) * comb(n - a - j, k) * 3 ** (a - j - k) for k in range(a - j + 1)
    )


SPECIAL = vector(
    '.248894 .158052 .077499 .467887 .682806 .076084 .147484 '
    '.390146 .226660 .736473 .749417 .169729'
)
LEFT = vector(
    '.195364 .127049 .065437 .373616 .632658 .056922 .131243 '
    '.351766 .234315 .663496 .756441 .159594'
)
RIGHT = vector(
    '.160231 .119692 .053317 .326228 .626559 .039937 .113355 '
    '.258798 .199889 .489429 .730217 .141820'
)


def ordinary(q, params):
    """Bound diagonal, first moment, and squared majorant on one block."""
    if q == 3:
        p, t, j, c, k, e, z = params
    else:
        p, t, c, k, z = params
        e, j = Q(1), Q(0)
    u, v, rho = t**2, j**2, 1 - k**2
    m, l = p - u - v, 1 - p - u
    if not (
        0 < p < Q(1, 2)
        and 0 < z < min(m, l)
        and t > 0
        and j >= 0
        and (q == 2 or j > 0)
        and c > 0
        and e > 0
        and 0 < rho < 1
    ):
        raise ArithmeticError(params)
    alpha = (p - v) / (1 - v)
    s = u / (1 - v)
    low, high = root(s * (1 - s))
    lower = (alpha + low) * root((1 - v) / (1 + 2 * high))[0]
    upper = (alpha + high) * root((1 - v) / (1 + 2 * low))[1]

    def distance(x):
        return 2 * p - Q(q, q - 1) * (v + x**2) - j * x

    small, large = distance(upper), distance(lower)
    if not 0 < small < large < Q(1, 2):
        raise ArithmeticError((small, large))
    rank = [entropy(v)[i] + (1 - v) * entropy(s)[i] for i in (0, 1)]
    gamma = v * logs(e)[0] + u * logs(c * (1 - rho))[0] + m * logs(c)[0]
    gamma += m * entropy(z / m)[0] + l * entropy(z / l)[0] + z * logs(rho)[0]
    if q == 3:
        U, V = 1 + (c + e) ** 2 / 2, c * rho + (c - e) ** 2 / 4
    else:
        U, V = 1 + c**2, 2 * c * rho
    logq = logs(Q(q))[1]
    d = logq - entropy(p)[0] - (q - 2) * p + rank[1]
    first = logq * (1 + large)
    c1 = 2 * (logq - rank[0] - 2 * gamma) + logs(U**2 + q * (q - 1) * V**2)[1]
    c2 = logq * (2 + large) - entropy(small)[0] - (q - 2) * small
    return d, first, max(c1, c2)


LETTERS = (23, 29, 31, 37, 38, 46, 49, 58)
SIDE = {23, 31, 49, 58}
DEGREE = (1, 1, 2, 2, 2, 1, 2, 2, 2, 1)
TO_SIDE = {0, 1, 4, 7, 8}
COUNT = Counter(i - j for i in LETTERS for j in LETTERS)
P = vector(
    '.814296 .066530 .044245 .004776 .010566 .800216 .066038 .023056 .009969 .001658'
)
G = vector(
    '.9977172 .0542918 .0280907 .0016442 .0038242 .9968335 .0542586 .0143464 .0033862 .0005532'
)
B = vector(
    '.9857285 .1135559 .0835898 .0113359 .0246265 .9844748 .1134115 .0442393 .0240281 .0040196'
)


def edge(i, j):
    if i == j:
        a = 0
    elif (i in SIDE) == (j in SIDE):
        a = {3: 1, 1: 4}[COUNT[i - j]]
    else:
        a = {2: 2, 1: 3}[COUNT[i - j]]
    return a if i in SIDE else 5 + a


def check_letters(check):
    marks = {}
    for l, b, r in product((2, 4), (1, 2, 4), (2, 4)):
        if l > 2 * b or b > r:
            continue
        carry = 9 * l + 3 * 4 * b + 8 * r
        check.check(f'doubled carry {l, b, r}', carry % 2 == 0)
        marks[carry // 2] = (l, b, r)
    check.check('triple alphabet', tuple(sorted(marks)) == LETTERS)
    differences = defaultdict(set)
    for i, j in product(LETTERS, repeat=2):
        differences[i - j].add(
            tuple(a - b for a, b in zip(marks[i], marks[j], strict=True))
        )
    check.check(
        'integer records',
        len(differences) == 41 and all(len(v) == 1 for v in differences.values()),
    )
    check.check('positive matrices', min(P + G + B) > 0)
    for i in LETTERS:
        check.check(f'probability row {i}', sum(P[edge(i, j)] for j in LETTERS) == 1)
        for a, w in enumerate(DEGREE):
            out = sum(edge(i, j) == a for j in LETTERS)
            inc = sum(edge(j, i) == a for j in LETTERS)
            check.check(
                f'edge degrees {i} {a}',
                out == w * ((i in SIDE) == (a < 5))
                and inc == w * ((i in SIDE) == (a in TO_SIDE)),
            )
    for a, b, c, d in product((1, 2, 4), repeat=4):
        change = a + b - c - d
        if change and change % 3 == 0:
            check.check(
                f'opposite marks {a, b, c, d}',
                any({x, y} == {1, 4} for x in (a, b) for y in (c, d)),
            )


def center_mass(x):
    return sum(DEGREE[a] * P[a] * (x if a < 5 else 1 - x) for a in TO_SIDE)


def triple_bound(matrix, power, y, t):
    """Check both endpoints of the affine bound for the type."""
    values = defaultdict(int)
    for i, j in product(LETTERS, repeat=2):
        dot = sum(matrix[edge(i, k)] * matrix[edge(j, k)] for k in LETTERS)
        values[i - j] = max(values[i - j], dot)
    volume = sum(v**power * (y if d else 1) for d, v in values.items())
    reference = center_mass(t)
    rates = []
    for x in (Q(0), Q(1)):
        v = center_mass(x)
        h = 2 - v * logs(reference)[0] - (1 - v) * logs(1 - reference)[0]
        ell, factor = Q(1), Q(0)
        for a, w in enumerate(DEGREE):
            mass = P[a] * (x if a < 5 else 1 - x)
            ref = P[a] * (t if a < 5 else 1 - t)
            ref /= reference if a in TO_SIDE else 1 - reference
            ell -= w * (2 * ref * mass - ref**2 * (v if a in TO_SIDE else 1 - v))
            factor += w * mass * logs(P[a] / matrix[a])[1]
        if not 0 < ell < 1:
            raise ArithmeticError(ell)
        rates.append(power * (h + 2 * factor) + logs(volume)[1] - ell * logs(y)[0])
    return max(rates)


def triple_costs():
    diagonal = 3 + max(
        sum(DEGREE[a] * P[a] * logs(P[a])[1] for a in range(j, j + 5)) for j in (0, 5)
    )
    return (
        diagonal,
        triple_bound(G, 1, Q('.504'), Q('.525')),
        triple_bound(B, 2, Q(1), Q('.52825')),
    )


def costs(spread, mix, triple):
    params = (
        SPECIAL
        if spread == 4
        else [x + mix * (y - x) for x, y in zip(LEFT, RIGHT, strict=True)]
    )
    theta, high = logs(Q(3))
    lo, hi = logs(spread / 4)
    if not (0 <= lo <= hi < 2 * theta - 3 < 2 - high):
        raise ArithmeticError(spread)
    if spread == 4:
        hi = Q(0)
    weights = (2 - theta - lo, 2 * high - 3 - lo, hi)
    blocks = (ordinary(3, params[:7]), ordinary(2, params[7:]), triple)
    return tuple(
        sum(x * y for x, y in zip(weights, row, strict=True)) / theta
        for row in zip(*blocks, strict=True)
    )


COSTS = """
4     0    .230922154 .666296033 .803026813
4.20  .32  .295402316 .665779434 .858458951
4.22  .50  .302024459 .665515380 .864284562
4.24  .75  .310224020 .664327672 .870888116
4.26  .80  .313853524 .665812585 .875385007
4.264 .792 .314168394 .666347649 .876087512
4.20  .80  .306388512 .659307570 .863476843
4.22  .90  .311314531 .660078169 .868629124
4.24  .80  .311376934 .663654483 .871434357
"""
TARGETS = """
4     0    1.5909 .29545 .2194
4.20  .32  1.4246 .2123  .0531
4.22  .50  1.4071 .2035  .0356
4.24  .75  1.3873 .1936  .0158
4.26  .80  1.3738 .1869  .0023
4.264 .792 1.3717 .1858  .0002
"""


def check_rates(check):
    triple = triple_costs()
    check.check(
        'triple costs',
        all(
            x < y
            for x, y in zip(triple, vector('1.888118 3.660885 4.923165'), strict=True)
        ),
    )
    table = {}
    for line in COSTS.strip().splitlines():
        spread, mix, *upper = vector(line)
        actual = costs(spread, mix, triple)
        check.check(
            f'costs {line}', all(0 < x < y for x, y in zip(actual, upper, strict=True))
        )
        table[spread, mix] = upper
    check.check('cost rows', len(table) == 9)
    seen = set()
    for line in TARGETS.strip().splitlines():
        spread, mix, q, g, a = vector(line)
        seen.add(spread)
        d, e, c = table[spread, mix]
        check.check(f'diagonal {spread}', 3 * d < 1)
        check.check(f'first moment {spread}', 2 - 3 * e > Q('.0005'))
        check.check(f'rectangles {spread}', 4 - 3 * c > q)
        for beta in (Q(7, 3), Q(3)):
            f = 4 - beta * c
            check.check(f'translates {spread} {beta}', f > max(Q(48, 35), 4 - beta) + a)
            check.check(f'gaps {spread} {beta}', min((f - 1) / 2, f - 4 + beta) > g)
    check.check('spread rows', len(seen) == 6)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    check_letters(check)
    check_rates(check)
    for n in range(2, 7 if args.quick else 13):
        for a in range(1, n // 2 + 1):
            for j in range(a + 1):
                check.check(f'slice {n} {a} {j}', check_slice(n, a, j))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
