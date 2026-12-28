"""Test prime directions for finite ordered lists of affine values.

uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15569_prime_directions_through_first_descent/evidence/main.py
All calculations use integers and rational numbers. The full run
uses all words through length seven, three finite pivot examples
and signed products on a short segment. The quick run reduces
word lengths and the number of signed products. Both take a few
seconds or less. The small pivot examples ignore primes two and
three. They do not model the asymptotic sizes in the claim.
"""

from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import gcd, prod

from tools import Checker, evidence_parser


@lru_cache(maxsize=None)
def factors(x):
    if x < 1:
        raise ValueError('Expected a positive integer')
    out = {}
    p = 2
    while p * p <= x:
        if x % p == 0:
            n = 0
            while x % p == 0:
                n += 1
                x //= p
            out[p] = n
        p += 1 if p == 2 else 2
    if x > 1:
        out[x] = 1
    return out


def path(x, n):
    data = []
    top, inter, bot = 1, 0, 1
    for _ in range(n):
        data.append((x, top, inter, bot))
        if x % 2:
            top *= 3
            inter = inter * 3 + bot
            x = 3 * x + 1
        x //= 2
        bot *= 2
    return data


def classes(x, n, marks):
    data = {}
    for z, t, i, b in path(x, n):
        for a, c in marks:
            p, q = a * t, a * i + b * c
            g = gcd(p, q)
            key = p // g, q // g
            val = a * z + c
            first = data.setdefault(key, val)
            rat = Q(val, first)
            if any(f > 3 for f in factors(rat.numerator * rat.denominator)):
                raise ArithmeticError('Proportional forms have an unexpected ratio')
    return list(data.values())


def pivots(vals, full):
    occurrences = Counter(p for y in vals for p in factors(y))
    two_sided = True
    choices = []
    used = set()
    for y in reversed(vals):
        avail = [p for p, k in factors(y).items() if k == 1 and p > 3 and p not in used]
        both = [p for p in avail if occurrences[p] == 1]
        if not avail or (full and not both):
            return False
        two_sided &= bool(both)
        choices.append(max(both if full else avail))
        used.update(factors(y))
    rows = [[factors(v).get(p, 0) for v in vals] for p in reversed(choices)]
    return two_sided == full and all(
        row[i] == 1 and not any(row[i + 1 :]) for i, row in enumerate(rows)
    )


def branch_checks(size, marks):
    count = 0
    for h in range(size + 1):
        top = 1 << h
        seen = set()
        for x in range(10 * top, 11 * top):
            track = path(x, h + 1)
            word = tuple(r[0] % 2 for r in track[:-1])
            seen.add(word)
            w, t, c, b = track[-1]
            correction = prod(Q(3 * y + 1, 3 * y) for y, *_ in track[:-1] if y % 2)
            if (
                t != 3 ** sum(word)
                or b != top
                or not 0 <= c <= 3**h - top
                or b * w != t * x + c
                or b * w != t * x * correction
            ):
                return False, count
            if (c == 0) != (not any(word)) or (c + top == t) != all(word):
                return False, count
            if h and c == t:
                return False, count
            for (a, l), (r, d) in product(marks, repeat=2):
                det = a * (r * c + b * d) - t * r * l
                u, v = a * x + l, r * w + d
                if (
                    det != a * b * v - t * r * u
                    or det % gcd(u, v)
                    or abs(det) > 12 * 3**h
                ):
                    return False, count
                if det == 0 and h and a == r == 2 and l % 2 and d % 2:
                    return False, count
                count += 1
        if len(seen) != top:
            return False, count
    return True, count


def distance(k, d):
    return abs(k) if not d else min(k % d, (-k) % d)


def product_checks(vals):
    # Use nonoverlapping large squarefree portions, one for each column.
    active = Counter(p for v in vals for p in factors(v))
    left = [
        prod(p for p, k in factors(v).items() if p > 3 and active[p] == 1 and k == 1)
        for v in vals
    ]
    primes = [p for p in active if p > 3]
    mat = [[factors(v).get(p, 0) for v in vals] for p in primes]
    count = 0
    for exps in product((-1, 0, 1), repeat=len(vals)):
        totals = [sum(c * e for c, e in zip(row, exps, strict=True)) for row in mat]
        for d in (2, 3, 0):
            norm = prod(
                p ** distance(t, d) for p, t in zip(primes, totals, strict=True)
            )
            source = prod(v ** distance(e, d) for v, e in zip(vals, exps, strict=True))
            pivot = prod(v ** distance(e, d) for v, e in zip(left, exps, strict=True))
            if not pivot**2 <= source * norm <= source**2 or (norm == 1) != (
                source == 1
            ):
                return False, count
            count += 1
    return True, count


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    marks = [(a, b) for a in (1, 2) for b in range(-2, 3)]
    native = [(1, 0), (1, 1)]
    size = 4 if args.quick else 7
    ok, count = branch_checks(size, marks)
    check.check(
        f'All word branches through length {size} and {count} determinants',
        ok and count == 100 * ((1 << (size + 1)) - 1),
    )
    for x, n, forms, full, k in [
        (31016, 8, native, False, 9),
        (31000, 8, native, True, 9),
        (31002, 5, marks, True, 17),
    ]:
        vals = classes(x, n, forms)
        check.check(
            f'Start {x}, {k} classes, two-sided choices {full}',
            len(vals) == k and pivots(vals, full),
        )
    vals = classes(31000, 4 if args.quick else 6, native)
    ok, count = product_checks(vals)
    check.check(
        f'Product and distance bounds for {count} choices',
        ok and count == 3 ** (len(vals) + 1),
    )
    check.check(
        'Constants for common primes and smooth divisors',
        3**5 < 2**8
        and Q(5, 128) * (1024 - 6) - 3 > 32
        and 2**32 // 32768 == 2**17
        and 2**17 // 8 > 1000,
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
