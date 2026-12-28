"""Check the cluster proof's constants, grids, and weighted cancellation.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16071_even_steps_in_clusters/evidence/main.py
Use the repository tools and exact integers and fractions. Both modes
take a few seconds or less. The checks stop short of 2^100 steps.
"""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import product

from tools import Checker, evidence_parser


def constants(check: Checker) -> None:
    """Check the worst-case rational comparisons in the proof."""
    upper = Q(317, 200)
    h = 2**19
    check.check('log base two of three', 2**158 < 3**100 and 3**200 < 2**317)
    check.check('step size', 50 * h < 2**25)
    cost = 2 * Q(1, 64) + Q(3, 1000) + Q(6, h)
    check.check('height of the weighted coefficients', upper * cost < Q(1, 18))
    check.check('dimension', 8 * 53 > 9 * 47)
    check.check('dominant term', 2 ** (2 * h) > 6**25)
    slope = 1 - Q(53, 100) * upper - Q(10, 18 * 50) - Q(3, 2**100)
    check.check('height contradiction', slope > Q(1, 7))
    check.check('singletons', 8 * 2**25 > 50000 * 100)
    check.check('shifted height', Q(1, 8) + upper - 1 < Q(5, 7))
    check.check('windows', 5 * 2**98 >= 2**100 and 6**8 < 2**21)


def grids(check: Checker, size: int) -> None:
    """Find simultaneous approximations for pairs of dates, using the actual radix."""
    n = 10007
    seen = 0
    for starts in product(range(0, size * 719, 719), repeat=2):
        boxes = {}
        for i in range(64**2 + 1):
            box = tuple((50 * i * s % n) * 64 // n for s in starts)
            if box in boxes:
                m = 50 * (i - boxes[box])
                for s in starts:
                    ell = (m * s + n // 2) // n
                    if not (0 <= ell <= m and 64 * abs(m * s - n * ell) < n):
                        raise ArithmeticError((starts, m, s, ell))
                seen += 1
                break
            boxes[box] = i
    check.check('simultaneous grid witnesses', seen == size**2)


def segment(n: int, q: int, positions: list[int]) -> tuple[int, int]:
    """Realize the prescribed word and follow the unreduced numerator directly."""
    modulus = 2**n
    z = 2 * pow(3, -1, modulus)
    offset = sum(3**j * pow(z, t, modulus) for j, t in enumerate(positions))
    a = -q * (1 + offset) % modulus
    while a == 0 or (q == 3 and a % 3 == 0):
        a += modulus
    value = a
    evens = []
    for i in range(n):
        if value % 2:
            value = (3 * value + q) // 2
        else:
            evens.append(i)
            value //= 2
    if evens != positions:
        raise ArithmeticError((a, q, evens, positions))
    return a, value


def weighted(check: Checker, masks: range) -> None:
    """Cancel the degree-three row on a four-cell grid of step 320 and 3/4."""
    m, n, degree = 4, 1283, 2
    floors = [n * i // m for i in range(m + degree + 1)]
    weights = [Q(2, 3) ** k for k in floors]
    carries = set()
    visits = cancellations = 0
    for mask, q in product(masks, (1, 3)):
        indices = [i for i in range(m + 1) if mask & (1 << i)]
        offsets = [0 if i == 0 else -1 if i == m else 1 for i in indices]
        positions = [floors[i] + d for i, d in zip(indices, offsets, strict=True)]
        a, end = segment(n, q, positions)
        radius = max(map(abs, offsets), default=0)
        s = [0] * (m + 1)
        for j, i in enumerate(indices):
            d = offsets[j]
            s[i] = 2 ** (radius + d) * 3 ** (radius + j - d)
        start = 6**radius * (a + q)
        total = sum(s[i] * weights[i] for i in range(m + 1))
        if (start + q * total) * 3 ** (n - len(indices)) != 6**radius * 2**n * (
            end + q
        ):
            raise ArithmeticError(('segment', mask, q))

        # Each row acts on the three coefficients of A before multiplication by two.
        rows = []
        for t in range(m + degree + 1):
            row = []
            for i in range(degree + 1):
                if 0 <= t - i <= m:
                    ratio = 2 * weights[t - i] * weights[i] / weights[t]
                    carries.add(ratio)
                    row.append(s[t - i] * ratio)
                else:
                    row.append(Q(0))
            rows.append(row)
        u, v, w = rows[3]
        if u or v:
            c = [v, -u, Q(0)]
        elif w:
            c = [w, Q(0), -u]
        else:
            c = [Q(1), Q(0), Q(0)]
        b = [sum(x * y for x, y in zip(row, c, strict=True)) for row in rows]
        if b[3] or any(t.denominator != 1 for t in b):
            raise ArithmeticError(('cancellation', mask, q))
        cancellations += bool(u and v)
        first = next(i for i, x in enumerate(c) if x)
        val = sum(weights[i] * (2 * start * c[i] + q * b[i]) for i in range(degree + 1))
        integer = val * 3 ** floors[degree]
        if val * c[first] <= 0 or integer.denominator != 1 or integer % 2**n:
            raise ArithmeticError(('sign or divisibility', mask, q))
        visits += 1
    print('grid segments and two-term cancellations', visits, cancellations)
    check.check(
        'weighted grid arithmetic', carries == {2, 3} and visits == 2 * len(masks)
    )
    check.check('two nonzero summands cancelled', cancellations == len(masks) // 2)


def waiting(check: Checker, limit: int, expected: int) -> None:
    """Test the integer bound with a smaller rational growth factor."""
    if 3**12 <= 2**19:
        raise ArithmeticError('lower bound for log base two of three')
    total = 0
    for width in range(1, limit + 1):
        value = 2**width - 1
        t = 0
        for j in range(1, 9):
            while value % 2:
                value = (3 * value + 1) // 2
                t += 1
            upper = j - 1 + width * sum(Q(19, 12) ** i for i in range(j))
            if t > upper or (j == 1 and t != width):
                raise ArithmeticError((width, j, t))
            total += t
            value //= 2
            t += 1
    check.check('sum of the first eight even dates', total == expected)


def main() -> int:
    """Run the exact comparisons and selected finite checks."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    constants(check)
    grids(check, 4 if args.quick else 10)
    weighted(check, range(16 if args.quick else 32))
    if args.quick:
        waiting(check, 6, 491)
    else:
        waiting(check, 20, 2741)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
