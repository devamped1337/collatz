"""Check backward nodes, moment isolation, and prime support for L15374.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L15374_prime_support_at_a_peak/evidence/main.py

Allow a few seconds with Python integers and tools. Both modes use
finite integer paths and signed rational laps. No unbounded rank or
prime estimates and no extra positive integer cycles are tested.
"""

from __future__ import annotations

from itertools import accumulate, combinations, combinations_with_replacement, product
from math import gcd, prod

from tools import Checker, evidence_parser, syracuse, v2


def nodes(gaps: tuple[int, ...]) -> tuple[list[int], list[int]]:
    """Read the block backward from the terminal site."""
    b = list(accumulate(reversed(gaps), initial=0))
    u = [0]
    for j, cost in enumerate(b[1:]):
        u.append(u[-1] + (3**j << (b[-1] - cost)))
    return b, u


def separation(b: list[int], u: list[int], k: int) -> bool:
    """Evaluate the polynomial killing the k preceding nodes."""
    for j in range(1, len(b)):
        if any(v2(u[j] - x) != b[-1] - b[j] for x in u[:j]):
            return False
        roots = u[max(0, j - k) : j]
        values = [prod(x - r for r in roots) for x in u[: j + 1]]
        if not values[-1] or any(values[max(0, j - k) : j]):
            return False
        for y in values[: max(0, j - k)]:
            if v2(y) - v2(values[-1]) < k * (k + 1) // 2:
                return False
    return True


def coefficients(roots: tuple[int, ...]) -> list[int]:
    """Expand a monic polynomial in descending order."""
    a = [1]
    for r in roots:
        a = [x - r * y for x, y in zip([*a, 0], [0, *a])]
    return a


def first_difference(left: tuple[int, ...], right: tuple[int, ...]) -> int:
    """Compare first unequal power sums with the leading coefficient."""
    a, b = coefficients(left), coefficients(right)
    for k in range(1, len(left) + 1):
        diff = sum(x**k for x in left) - sum(x**k for x in right)
        if k * (a[k] - b[k]) != -diff:
            raise ArithmeticError(f'moment {k} at {left}, {right}')
        if diff:
            return k
    raise ArithmeticError('distinct root lists with identical polynomials')


def window(sites: list[int], gaps: tuple[int, ...], q: int) -> int:
    """Check a full window, including a separate prime divisor per numerator."""
    h = max(map(abs, sites)).bit_length() - 1
    k = 1
    while 2 ** (k * k) < (h + 2) ** 8:
        k += 1
    n = h // (32 * k)
    k *= 3
    if sum(gaps[-n:]) > 2 * n:
        raise ArithmeticError('window over budget')
    b, u = nodes(gaps[-n:])
    x = sites[-n - 1 :][::-1]
    base = 2 ** b[-1] * x[0]
    for j, value in enumerate(x):
        if (value * 3**j << (b[-1] - b[j])) != base - q * u[j]:
            raise ArithmeticError(f'backward label at {j}')
    bound = (h + 2) ** 36
    radius = 2 ** (4 * n)
    if max(u) > radius or not separation(b, u, k):
        raise ArithmeticError('backward nodes')
    if (2 * (n + 1) * bound * radius ** (k + 1)) ** 2 >= 2**h:
        raise ArithmeticError('moment size')
    if q == 1:
        if x[0] != max(sites) or base <= 4 * (n + 1) * bound * radius ** (k + 1):
            raise ArithmeticError('real peak bound')
    elif q * q <= 2**h or q <= (n + 1) * bound * radius**k or gcd(q, base) != 1:
        raise ArithmeticError('large denominator bound')
    if (
        bound >= 2 ** (k * (k + 1) // 2)
        or (1 + 2 * (n + 1) * bound * (h + 2)) ** 18 > (bound + 1) ** 19
    ):
        raise ArithmeticError('digit or record size')

    # Remove all primes shared with any other position, without factoring.
    for j, value in enumerate(x):
        rest = abs(value)
        if gcd(rest, 6) != 1:
            raise ArithmeticError(f'factor two or three at {j}')
        for other in x[:j] + x[j + 1 :]:
            while (g := gcd(rest, other)) > 1:
                rest //= g
        if rest <= 1:
            raise ArithmeticError(f'no exclusive prime at {j}')
    return n


def lap(gaps: tuple[int, ...], sign: int) -> int:
    """Solve the fixed point, then run the signed numerator dynamics."""
    offset, scale = 0, 1
    for g in gaps:
        offset = 3 * offset + scale
        scale <<= g
    d = scale - 3 ** len(gaps)
    divisor = gcd(d, offset)
    q = abs(d) // divisor
    x = sign * offset // divisor
    sites = [x]
    for g in gaps:
        y = 3 * sites[-1] + q
        if v2(y) != g:
            raise ArithmeticError('wrong gap or sign')
        sites.append(y >> g)
    if sign * d <= 0 or sites[-1] != x or len(set(sites)) != len(gaps):
        raise ArithmeticError('signed lap')
    return window(sites, gaps, q)


def main() -> int:
    """Test small polynomials, an integer peak, and both signs of rational laps."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    orders = set()
    for gaps in product((1, 2, 3), repeat=3):
        b, u = nodes(gaps)
        if not separation(b, u, 2):
            raise ArithmeticError(f'node separation at {gaps}')
        triples = combinations_with_replacement(u, 3)
        orders.update(first_difference(a, b) for a, b in combinations(triples, 2))
    # Repeated roots on the nodes 0, 4, 10, 19 force higher first differences.
    orders.add(first_difference((4,) * 5, (0,) * 3 + (10,) * 2))
    orders.add(first_difference((4,) * 57 + (19,) * 8, (0,) * 27 + (10,) * 38))
    checker.check('first unequal moments', orders == {1, 2, 3})
    s = 3072 if args.quick else 4096
    sites = [2 ** (s + 1) - 1]
    for _ in range(s):
        sites.append(syracuse(sites[-1]))
    checker.check('terminal rising path', sites[-1] == 2 * 3**s - 1)
    n = window(sites, (1,) * s, 1)
    checker.check(f'integer peak, {n + 1} sites', n > 0)
    for tail, sign in (((1, 1), 1), ((1, 3), 1), ((2, 2), -1)):
        gaps = tail + ((2 if sign > 0 else 1),) * (s - 2)
        n = lap(gaps, sign)
        checker.check(f'signed lap with total {sum(gaps)}, {n + 1} sites', n > 0)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
