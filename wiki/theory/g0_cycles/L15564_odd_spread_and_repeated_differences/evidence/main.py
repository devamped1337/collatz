"""Check the mixed code rates, slice matrices, and seam cases of L15564.

Run at the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15564_odd_spread_and_repeated_differences/evidence/main.py
Use --quick for signed spheres through length six instead of twelve.
Both modes use integers, fractions, and the repository tools. Allow a few
seconds. They check identities of the proof. No nontrivial positive
integer cycle is available to test the asymptotic applications.
"""

from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import comb, factorial, isqrt

from tools import Checker, evidence_parser


def series(y):
    """Enclose half the natural logarithm after range reduction."""
    if not 1 <= y <= 2:
        raise ArithmeticError(y)
    z = (y - 1) / (y + 1)
    low = sum(z**i / i for i in range(1, 40, 2))
    return low, low + z**41 / (41 * (1 - z * z))


def logs(x):
    """Return rational bounds on a binary logarithm."""
    k = x.numerator.bit_length() - x.denominator.bit_length()
    if x < Q(2) ** k:
        k -= 1
    a, b = series(x / Q(2) ** k)
    c, d = series(Q(2))
    return k + a / d, k + b / c


def entropy(x):
    a, b = logs(1 / x)
    c, d = logs(1 / (1 - x))
    return x * a + (1 - x) * c, x * b + (1 - x) * d


def root(x):
    grid = 10**15
    low = isqrt(x.numerator * grid**2 // x.denominator)
    return Q(low, grid), Q(low + 1, grid)


def rates(x, u, v, p):
    """Upper bounds for the diagonal and distance costs."""
    x, u, v, p = map(Q, (x, u, v, p))
    if not (0 < v < v + u < x < Q(1, 2) and 0 < p < Q(1, 2)):
        raise ArithmeticError((x, u, v, p))
    theta, upper = logs(Q(3))
    r, s = 2 - theta, 2 * upper - 3
    alpha, z = (x - v) / (1 - v), u / (1 - v)
    b, top = root(z * (1 - z))
    lower = (alpha + b) * root((1 - v) / (1 + 2 * top))[0]
    ell = 2 * x - Q(3, 2) * (lower**2 + v) - lower * root(v)[0]
    d = upper - entropy(x)[0] - x + entropy(v)[1] + (1 - v) * entropy(z)[1]
    return (
        r * d + s * entropy(p)[1],
        r * upper * (1 + ell) + s * (Q(3, 2) - root(p * (1 - p))[0]),
    )


def check_rates(check):
    theta, _ = logs(Q(3))
    g = Q('.4471629')
    d, e = rates('.09015466', '.00454566', '.00077944', '.02594672')
    check.check('first diagonal', d < Q('.48974188'))
    check.check('first distance', e < Q('.97948381'))
    check.check('uniform bound', Q('.489741905') < theta * g / (1 + g))
    check.check('height exponent', 1 - 2 * g > Q('.105674'))
    check.check('fixed upper exponent', 1 - Q('2.0001') * g > Q('.105629'))
    check.check('minimum exponent', g / (1 + g) < Q('.3089928'))
    d, e = rates('.06736230', '.00259908', '.00043291', '.03011499')
    check.check('second diagonal', d < Q('.52832078') < theta / 3)
    check.check('second distance', e < Q('.95788667'))
    check.check('multiplicity', 2 - 3 * Q('.95788667') / theta > Q('.186922'))


def inner(weights, f, g):
    return sum(w * a * b for w, a, b in zip(weights, f, g, strict=True))


@cache
def slice_basis(n, p):
    """Monic orthogonal polynomials by exact Gram-Schmidt on intersections."""
    weights = [Q(comb(p, w) * comb(n - p, p - w), comb(n, p)) for w in range(p + 1)]
    basis = []
    for j in range(p + 1):
        values = [Q(w**j) for w in range(p + 1)]
        for row, norm in basis:
            t = inner(weights, values, row) / norm
            values = [a - t * b for a, b in zip(values, row, strict=True)]
        basis.append((values, inner(weights, values, values)))
    return basis


def dimension(n, j):
    return comb(n, j) - (comb(n, j - 1) if j else 0)


def leading_square(n, p, j):
    eigenvalue = Q(comb(n - 2 * j, p - j), comb(n, p))
    return 1 / (factorial(j) ** 2 * dimension(n, j) * eigenvalue**2)


def restriction_squares(n, p, j):
    c = leading_square(n, p, j)
    r = c / leading_square(n - 1, p - 1, j) if j < p else 0
    t = Q(n, p**2) ** 2 * leading_square(n - 1, p - 1, j - 1) / c if j else 0
    return r, t


def signs(w, b, k):
    """Sum products of k signs when b of w are negative."""
    return sum((-1) ** t * comb(b, t) * comb(w - b, k - t) for t in range(k + 1))


def sphere(n, a):
    """Compare multiplication on every orbit with the two predicted matrices."""
    classes = [(w, b) for w in range(a + 1) for b in range(w + 1)]
    weights = [
        Q(comb(a, w) * comb(n - a, a - w) * comb(w, b), comb(n, a) * 2**w)
        for w, b in classes
    ]
    if sum(weights) != 1:
        return False
    data = {}
    for k in range(a + 1):
        for j, (poly, norm) in enumerate(slice_basis(n - k, a - k)):
            if norm * leading_square(n - k, a - k, j) != 1:
                return False
            row = [signs(w, b, k) * poly[w - k] if w >= k else 0 for w, b in classes]
            squared = Q(comb(a, k) ** 2, comb(n, k)) * norm
            rank = comb(n, k) * dimension(n - k, j)
            if comb(a, k) ** 2 * poly[-1] ** 2 != squared * rank:
                return False
            data[k, j] = row, squared

    for (k, j), (row, norm) in data.items():
        size, p = n - k, a - k
        r, t = restriction_squares(size, p, j) if p else (0, 0)
        for (other_k, i), (other, scale) in data.items():
            if (other_k, i) < (k, j):
                continue
            mass = [x * y * w for x, y, w in zip(row, other, weights, strict=True)]
            if sum(mass) != (norm if (other_k, i) == (k, j) else 0):
                return False
            support = sum(x * w for x, (w, b) in zip(mass, classes, strict=True))
            sign = sum(x * (w - 2 * b) for x, (w, b) in zip(mass, classes, strict=True))
            if min(support, sign) < 0:
                return False
            if (other_k, i) == (k, j):
                if support != norm * (k + Q(p**2, size) * (r + t)):
                    return False
            elif other_k == k and i == j + 1:
                _, next_t = restriction_squares(size, p, i)
                if support**2 != norm * scale * Q(p**2, size) ** 2 * r * next_t:
                    return False
            elif support:
                return False
            if other_k == k + 1 and i in (j, j - 1):
                if sign**2 != norm * scale * Q(p**2 * (k + 1), size) * (
                    r if i == j else t
                ):
                    return False
            elif sign:
                return False
    return True


def seam():
    """Check zero transitions and the marks at the preceding wrap."""
    for marks in product((2, 4), repeat=3):
        a, b, c = marks
        change = a - 2 * b + c
        if not change % 3 and len(set(marks)) != 1:
            return False
        for x, y, z in product(range(1, 8, 2), repeat=3):
            if (a * x - 2 * b * y + c * z) % 8 == 0 and change > 0:
                return False
    wraps = [(a, 8, c) for a, c in product((2, 4), (4, 8)) if (a - 16 + c) % 3 == 0]
    if wraps != [(2, 8, 8)]:
        return False
    for a, b, c, d in product((1, 2, 4), repeat=4):
        change = a + b - c - d
        if (
            change
            and not change % 3
            and not any(max(x, y) == 4 * min(x, y) for x in (a, b) for y in (c, d))
        ):
            return False
    return True


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    check_rates(check)
    check.check('second differences and mark ratios', seam())
    for n in range(2, 7 if args.quick else 13):
        for a in range(1, n // 2 + 1):
            check.check(f'signed sphere n={n}, a={a}', sphere(n, a))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
