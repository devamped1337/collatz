"""Check the finite sparse endpoint comparisons and the large-exponent split.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16144_sparse_digit_visits/evidence/main.py
Allow a few seconds with Python integers, fractions, and the shared checker.
Finite vanishing sums do not test the external solution bound, sample its
enormous time threshold, or establish escape or limiting frequencies.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product

from tools import Checker, evidence_parser


def representations(base: int, height: int) -> dict[int, tuple[tuple[int, int], ...]]:
    """Keep one shortest representation with up to two bounded signed powers."""
    digits = list(product((-1, 1), range(height + 1)))
    found = {}
    for count in (1, 2):
        for terms in combinations_with_replacement(digits, count):
            x = sum(u * base**e for u, e in terms)
            if x > 0:
                found.setdefault(x, terms)
    return found


def part(values: list[int], marked: int) -> tuple[int, ...]:
    """Find a shortest zero subsum containing one required term."""
    others = [j for j in range(len(values)) if j != marked]
    for n in range(1, len(values)):
        for choice in combinations(others, n):
            if values[marked] + sum(values[j] for j in choice) == 0:
                return (marked, *choice)
    raise ValueError('missing vanishing part')


def valuation(x: int, p: int) -> int:
    """Return the exponent of p in a nonzero integer."""
    if x == 0:
        raise ValueError('zero term')
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def check_endpoints(
    base: int, p: int, height: int, steps: int, check: Checker
) -> tuple[int, ...]:
    """Look for collisions of ratios and recover exponents from additive terms."""
    signed = representations(base, height)
    visits = anchored = free = repeated = 0
    for (a, c), q in product(((3, 1), (3, -1), (5, 5)), (1, 2)):
        for value, initial in signed.items():
            y, rem = divmod(value, q)
            if rem:
                continue
            ratios = [{} for _ in initial]
            odd = []
            for s in range(1, steps + 1):
                if y % 2:
                    odd.append(s - 1)
                    y = (a * y + c) // 2
                else:
                    y //= 2
                if q * y not in signed:
                    continue
                visits += 1
                final = signed[q * y]
                o = len(odd)
                terms = [a**o * u * base**e for u, e in initial]
                terms.extend(-(2**s) * u * base**e for u, e in final)
                split = len(terms)
                terms.extend(q * c * a ** (o - j) * 2**t for j, t in enumerate(odd, 1))
                check.check('composite numerator', sum(terms) == 0)
                for i, (u, e) in enumerate(initial):
                    block = part(terms, i)
                    normalized = [-Fraction(terms[j], terms[i]) for j in block[1:]]
                    check.check('unit equation', sum(normalized) == 1)
                    check.check(
                        'nondegenerate',
                        all(
                            sum(piece) != 0
                            for r in range(1, len(normalized) + 1)
                            for piece in combinations(normalized, r)
                        ),
                    )
                    if max(block) >= split:
                        if p:
                            anchored += 1
                            j = max(block) - split + 1
                            xi = Fraction(terms[i], terms[max(block)])
                            v = valuation(xi.numerator, p) - valuation(
                                xi.denominator, p
                            )
                            v += (
                                valuation(q * c, p)
                                - valuation(u, p)
                                - j * valuation(a, p)
                            )
                            check.check(
                                'recover exponent',
                                divmod(v, valuation(base, p)) == (e, 0),
                            )
                        continue
                    free += 1
                    j = max(block)
                    check.check('two endpoints', len(initial) <= j < split)
                    v, f = final[j - len(initial)]
                    ratio = -Fraction(terms[j] * u, terms[i] * v)
                    check.check(
                        'ratio',
                        ratio == Fraction(2**s, a**o) * Fraction(base) ** (f - e),
                    )
                    if ratio in ratios[i]:
                        repeated += 1
                        check.check('allowed repeat', not p and ratios[i][ratio] == o)
                    ratios[i][ratio] = o
    return visits, anchored, free, repeated


def check_large_term(base: int, steps: int, c: int, check: Checker) -> None:
    """Plant a large digit and a small digit with a genuine additive correction."""
    a = 3
    z, odd = 1, 0
    for _ in range(steps):
        odd += z % 2
        z = (a * z + c if z % 2 else z) // 2
    scale = 2**steps
    p = max(scale, a**odd, z)
    upper = 5 * (2 * a) ** steps * (p + abs(c))
    g = 1
    while base**g <= upper:
        g += 1
    e = steps + 4 * g
    threshold = 2 * p * base**e
    while scale * base**e < threshold:
        e += 1
    x = scale * base**e + 1
    y = x
    for _ in range(steps):
        y = (a * y + c if y % 2 else y) // 2
    check.check('explicit split', x >= threshold and y == a**odd * base**e + z)
    high = a**odd * (x - 1)
    low = scale * z - a**odd
    values = [high, a**odd, low, -scale * (y - z), -scale * z]
    check.check('constant present', low != 0)
    check.check('largest term avoids the constant', part(values, 0) == (0, 3))


def check_patterns(limit: int, check: Checker) -> None:
    """Read repeated blocks directly and compare with six signed powers."""
    for b, k, repeats in product((3, 5, 6), range(limit), range(limit)):
        word = '1' + k * '01' + '1' + repeats * '10'
        q = b**2 - 1
        left = q * int(word, b)
        right = q * b ** (2 * k + 1 + 2 * repeats)
        right += (b ** (2 * k) - 1) * b ** (1 + 2 * repeats)
        right += q * b ** (2 * repeats) + b * (b ** (2 * repeats) - 1)
        check.check('repeated blocks', left == right)


def main() -> int:
    """Run the endpoint, gap, and language checks."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    height, steps = (4, 4) if args.quick else (8, 7)
    print('Maximum exponent and number of steps', height, steps)
    results = []
    for b, p in ((2, 0), (3, 3), (4, 0), (5, 5), (6, 3)):
        counts = check_endpoints(b, p, height, steps, check)
        results.append(counts)
        for c, s in product((-1, 1, 5), range(1, steps + 1)):
            check_large_term(b, s, c, check)
    print('Endpoint pairs, exponent recoveries, free terms, repeats by base', results)
    expected = (
        [
            (297, 0, 207, 105),
            (232, 197, 248, 0),
            (353, 0, 431, 164),
            (169, 167, 154, 0),
            (73, 75, 54, 0),
        ]
        if args.quick
        else [
            (1776, 0, 1623, 1073),
            (577, 558, 560, 0),
            (1597, 0, 2255, 1337),
            (415, 482, 314, 0),
            (174, 205, 102, 0),
        ]
    )
    check.check('both kinds of parts and dyadic repeats', results == expected)
    check_patterns(height, check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
