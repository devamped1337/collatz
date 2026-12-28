"""Check the numerical steps of the grid join and the Dirichlet step.

The size margin at L = 1000 and the corollary constant are compared in exact
integers. The Dirichlet step is replayed with exact fractions on pseudo-random
position sets with small boxes. The entrance identity that L13718 uses is
checked on random odd-denominator rationals. The claim itself starts at 2^1000
steps and is not tested. Run from the repository root with uv run --no-sync
python and the path of this file.
"""

from __future__ import annotations

import random
from fractions import Fraction
from itertools import product
from math import gcd

from tools import Checker, evidence_parser


def dirichlet(points: list[int], n: int, q: int) -> tuple[int, list[int]]:
    """Return k <= q^e and integers l with |100 k s / n - l| < 1/q."""
    e = len(points)
    if e == 0:
        return 1, []
    seen: dict[tuple[int, ...], int] = {}
    for i in range(q**e + 1):
        box = tuple((100 * i * s % n) * q // n for s in points)
        if box in seen:
            k = i - seen[box]
            return k, [round(Fraction(100 * k * s, n)) for s in points]
        seen[box] = i
    raise ValueError('pigeonhole failed')


def v2(x: Fraction) -> int:
    """Return the 2-adic valuation of a nonzero odd-denominator rational."""
    top = x.numerator
    count = 0
    while top % 2 == 0:
        top //= 2
        count += 1
    return count


def main() -> int:
    """Run the four checks."""
    quick = evidence_parser(__doc__).parse_args().quick
    chk = Checker()
    rng = random.Random(14620)
    # size margin: 2^(1000/17) >= 2^42 * 100 * (18000/17 + 8), raised to 17
    rhs = 100 * (1 << 42) * Fraction(18 * 1000 + 8 * 17, 17)
    chk.check('margin of 22 bits at L = 1000', rhs**17 <= (1 << 1000))
    chk.check('1/0.21921 < 4.562', Fraction(21921, 10**5) * Fraction(4562, 1000) > 1)
    # Dirichlet step with boxes of side 1/q
    trials = bad = 0
    for q, e in product((4, 16), range(4)):
        for _ in range(20 if quick else 100):
            n = rng.randrange(200, 5000)
            points = sorted(rng.sample(range(n), e))
            k, ls = dirichlet(points, n, q)
            m = 100 * k
            h = Fraction(n, m)
            trials += 1
            bad += not 1 <= k <= q**e
            for s, ell in zip(points, ls):
                bad += not 0 <= ell <= m or abs(s - h * ell) >= h / q
    chk.check(f'{trials} Dirichlet grids', bad == 0)
    # entrance identity for every odd denominator
    cases = bad = 0
    while cases < (100 if quick else 400):
        a, q = rng.randrange(1, 10**6), rng.randrange(1, 10**4) | 1
        if gcd(a, q) != 1:
            continue
        x, n, evens = Fraction(a, q), rng.randrange(1, 120), []
        for t in range(n):
            if x.numerator % 2 == 0:
                evens.append(t)
                x /= 2
            else:
                x = (3 * x + 1) / 2
        value = a + q + q * sum(3**i * Fraction(2, 3) ** p for i, p in enumerate(evens))
        cases += 1
        bad += v2(value) < n
    chk.check(f'{cases} entrance identities', bad == 0)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
