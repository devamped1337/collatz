"""Check projection bounds, orbit minima and character moments.

uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15571_logarithmic_mass_of_shifted_sites/evidence/main.py
Exact integers and fractions suffice. Quick mode uses shorter
shift lists and smaller moment orders. Both modes take at most
a few seconds. The checks do not certify convergence.
"""

from fractions import Fraction as Q
from itertools import product
from math import comb, factorial

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def projection(weights, parity):
    w = {k: a for k, a in weights.items() if a}
    prev = {2 * q for q in w}
    prev.update((2 * q - 1) // 3 for q in w if q % 3 == 2)
    all_sites = set(w) | prev
    norm = sum(a * a for a in w.values())
    mu = Q(sum(a * a for q, a in w.items() if q % 3 != 2), norm)
    av = aj = cross = Q(0)
    for r in all_sites:
        diag = Q(2 if r % 3 == 2 else 3, 4)
        a = w.get(r, 0)
        b = Q(w.get(step(r), 0) * (parity if r % 2 else 1), 2)
        av += diag * a * a
        aj += diag * b * b
        cross += diag * a * b
    base = Q(1, 2) + mu / 4
    lower = (av + aj - cross * cross / av) / norm
    return (
        av / norm == base
        and lower >= base
        and (13 - 16 * lower <= 0 or (13 - 16 * lower) ** 2 <= 17)
    )


def diagonal(roots):
    # First-return squares from the actual map. Stop on a repeat.
    data = dict.fromkeys(roots, Q(1))
    for r in roots:
        seen = set()
        q = r
        while q not in seen and len(seen) < 1000:
            seen.add(q)
            q = step(q)
            if q in roots:
                data[q] -= Q(1, 4 ** len(seen))
                break
        if len(seen) == 1000:
            raise ArithmeticError('Unexpectedly long finite example')
    return data


def moments(n, k):
    # Averaging phases kills unequal powers. Keep the sum of squares
    # of the multinomial coefficients for equal sized summands.
    vals = [1] + [0] * k
    for _ in range(n):
        vals = [
            sum(comb(d, j) ** 2 * vals[d - j] for j in range(d + 1))
            for d in range(k + 1)
        ]
    expected = Q(vals[k], n**k)
    lower = Q(factorial(k) ** 2 * comb(n, k), n**k)
    return lower <= expected <= factorial(k) and (k != 2 or expected == 2 - Q(1, n))


def schur(j, x, y):
    # Rational points on a circle of radius 5/4.
    t = Q(j, 40)
    a = Q(5, 2) * t / (1 + t * t)
    root = Q(5, 4) * (1 - t * t) / (1 + t * t)
    m = Q(3, 8) * (Q(5, 4) + root)
    beta = 3 * a / (4 * m)
    c = 4 - a * a - 4 * m
    re = Q(x, 10)
    sq = Q(x * x + y * y, 100)
    left = 1 + 2 * a * re + a * a * sq - (a * a + 2 * a * re + sq) / 4
    right = m * (1 + 2 * beta * re + beta * beta * sq) + c * (Q(1, 4) - sq)
    return (
        0 <= a <= 1
        and 0 <= beta <= 1
        and root * root + a * a == Q(25, 16)
        and c * (17 - 8 * a * a + 12 * root) == 8 * (1 - a * a) ** 2
        and left == right
    )


def endpoints(v):
    n = len(v)
    norm = sum(x * x for x in v)
    # The vector is padded by either one or two zeros on a cycle.
    for zeros in (1, 2):
        u = (0,) * zeros + v
        p = n + zeros
        a, b = (
            Q(sum(x * u[(j + h) % p] for j, x in enumerate(u)), norm) for h in (1, 2)
        )
        delta = (1 - a**2) ** 2 - (b - a**2) ** 2
        left = [u[(j + 1) % p] - a * x for j, x in enumerate(u)]
        right = [u[j - 1] - a * x for j, x in enumerate(u)]
        ab = sum(x * y for x, y in zip(left, right, strict=True))
        det = sum(x * x for x in left) * sum(y * y for y in right) - ab**2
        if delta * norm**2 != det or delta < 0:
            return False
        if zeros == 2 and delta * norm < (1 - a**2) * v[0] ** 2:
            return False
        if zeros == 1 and n == 1 and delta != 0:
            return False
    return True


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    count = 0
    ok = True
    sites = range(-1, 4 if args.quick else 6)
    for vals in product((-1, 0, 1), repeat=len(sites)):
        if not any(vals):
            continue
        for parity in (-1, 1):
            ok &= projection(dict(zip(sites, vals, strict=True)), parity)
            count += 1
    checker.check(
        f'Predecessor projection on {count} signed vectors and phases',
        ok and count == 2 * (3 ** len(sites) - 1),
    )
    checker.check(
        'Schur factorization at rational radii and complex arguments',
        all(
            schur(j, x, y)
            for j in range(0, 21, 4 if args.quick else 1)
            for x, y in product(range(-5, 6), repeat=2)
            if x * x + y * y <= 25
        ),
    )
    checker.check(
        'Lag two determinants with one and two omitted cycle positions',
        all(
            endpoints(v)
            for n in range(1, 5 if args.quick else 7)
            for v in product((-1, 0, 1), repeat=n)
            if v[0] and v[-1]
        ),
    )
    ok = True
    for i in range(501):
        t = Q(i, 500)
        mu = 1 / (1 + 2 * t * t)
        extra = max(0, t - 1) ** 2 * 2 * mu
        lower = Q(1, 2) + mu / 4 + extra / 8
        ok &= lower >= Q(7, 12)
    for i in range(501):
        t = Q(i, 500)
        mu = t * t / (2 + t * t)
        extra = (1 - t) ** 2 * 2 / (2 + t * t)
        lower = Q(1, 2) + mu / 4 + extra / 8
        ok &= 13 - 16 * lower <= 0 or (13 - 16 * lower) ** 2 <= 17
    checker.check(
        'Two ranges of the projection minimum and the eigenvalue bound',
        ok and (3 - Q(1, 12)) ** 2 > 8,
    )
    cases = [
        (r, d)
        for d, roots in [(1, (0, -1)), (2, (1, 2)), (3, (-5, -7, -10))]
        for r in roots
    ]
    checker.check(
        'Periodic shifts at periods one, two and three',
        all(diagonal({r})[r] == 1 - Q(1, 4**d) for r, d in cases),
    )
    bound = 18 if args.quick else 120
    checker.check(
        f'Nonperiodic positive shifts through {bound}',
        all(diagonal({r})[r] == 1 for r in range(3, bound + 1)),
    )
    size = 4 if args.quick else 8
    checker.check(
        f'Phase moments through order {2 * size}',
        all(moments(n, k) for n in (1, 2, 4, 8, 16, 48) for k in range(1, size + 1)),
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
