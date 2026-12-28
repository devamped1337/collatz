"""Check the strip bounds for R = 6, 12, 24, 48 by integer arithmetic.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15507_the_balancing_field_at_the_half_exponent/evidence/main.py
Both modes take a few seconds with the repository tools. The quick run
uses R = 6, 12. For every offset from zero through 2R and every prime
5 <= p < 2R^2, test the area bound or a short difference for repeated
hits. Two small examples test the role of the lattice and the use of
both exponents. No asymptotic or distributional claim is tested.
"""

from functools import cache
from itertools import pairwise
from math import isqrt, lcm

from tools import Checker, evidence_parser


def order(base, p):
    value = 1
    for m in range(1, p):
        value = value * base % p
        if value == 1:
            return m
    raise ValueError(f'no order for {base} modulo {p}')


@cache
def index(p):
    return lcm(order(2, p), order(3, p))


def short_steps(radius, gaps):
    """Enumerate (8) independently of the hit list."""
    steps = {}
    for a in range(1, radius // gaps + 1):
        k = (3**a).bit_length() - 1
        for b in (k, k + 1):
            if 2 ** (gaps * b - 1) < 3 ** (gaps * a) < 2 ** (gaps * b + 1):
                steps[a, b] = 3**a - 2**b
    return steps


def sample(radius, expected, check):
    primes = [
        p for p in range(5, 2 * radius**2) if all(p % d for d in range(2, isqrt(p) + 1))
    ]
    steps = {q: short_steps(radius, q) for q in range(1, radius)}
    counts = [0] * 5
    for j in range(2 * radius + 1):
        rows = []
        for r in range(radius + 1, 2 * radius + 1):
            k = (3**r).bit_length() - 1 - j
            if k >= r:
                rows.append((r, k, 3**r - 2**k))
        for p in primes:
            hits = [(r, k) for r, k, d in rows if d % p == 0]
            n = len(hits)
            if (radius, j, p) == (6, 1, 7):
                check.check(
                    'the hit difference (2,4) cannot be divided by two',
                    hits == [(10, 14), (12, 18)] and (3 - 2**2) % p != 0,
                )
            if n < 2:
                counts[n] += 1
                continue
            r0, k0 = hits[0]
            dr, dk = hits[-1][0] - r0, hits[-1][1] - k0
            areas = [dr * (k - k0) - dk * (r - r0) for r, k in hits[1:-1]]
            if any(areas):
                counts[4] += 1
                d = index(p)
                if (n - 2) * d > 2 * radius or any(area % d for area in areas):
                    check.check(f'area bound at R={radius}, j={j}, p={p}', False)
                    return
            else:
                counts[2 if n == 2 else 3] += 1
                step = min((x - r, y - k) for (r, k), (x, y) in pairwise(hits))
                candidates = steps[n - 1]
                if step not in candidates or candidates[step] % p:
                    check.check(f'line bound at R={radius}, j={j}, p={p}', False)
                    return
    check.check(f'area and line counts at R={radius}', counts == expected, str(counts))


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    sample(6, [195, 34, 5, 0, 0], check)
    sample(12, [1322, 120, 20, 10, 3], check)
    if not args.quick:
        sample(24, [8588, 473, 81, 19, 51], check)
        sample(48, [57718, 1930, 278, 133, 178], check)

    hits = [(r, k) for r in range(10) for k in range(10) if (3**r - 2**k) % 11 == 0]
    check.check(
        'fixing the second exponent can increase the hit probability',
        index(11) == 10
        and len(hits) == 10
        and [r for r, k in hits if k == 0] == [0, 5],
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
