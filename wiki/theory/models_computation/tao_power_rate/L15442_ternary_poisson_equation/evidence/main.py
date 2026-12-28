"""Check the signed ternary equation by integer orbits and rational finite sums.

Run from the repository root with uv run --no-sync python and this file.
The full check takes a few seconds or less. Add --quick for fewer steps
and classes. These checks test neither infinite limits nor actual escape.
"""

from fractions import Fraction

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def periods(depth, steps, check):
    """Compare 2^n K^n on the cylinder basis with direct endpoint counts."""
    q = 3**depth
    rows = [[int(i == j) for j in range(q)] for i in range(q)]
    for n in range(1, steps + 1):
        modulus = q * 3**n
        counts = [[0] * modulus for _ in range(q)]
        for x in range(1, (modulus << n) + 1):
            y = x
            for _ in range(n):
                y = step(y)
            counts[x % q][y % modulus] += 1

        for i, row in enumerate(rows):
            next_row = []
            for y in range(modulus):
                value = row[2 * y % len(row)]
                if y % 3 == 2:
                    value += 3 * row[(2 * y - 1) // 3 % len(row)]
                next_row.append(value)
            rows[i] = next_row
        check.check(f'full period at depth {depth}, time {n}', rows == counts)


def centered(weights, q):
    total = sum(weights)
    entries = [-total / q] * q
    for x, weight in enumerate(weights, 1):
        entries[x % q] += weight
    return entries


def apply_equation(lower, upper):
    q = len(lower)
    half = pow(2, -1, q)
    fine_half = pow(2, -1, 3 * q)
    return [
        lower[i]
        - lower[i * half % q] / 2
        - 3 * upper[(3 * i + 1) * fine_half % (3 * q)] / 2
        for i in range(q)
    ]


def signed_source(q, check):
    """Form g-Pg at depth two and w-a(w composed with T) on integers."""
    g = [4, -3, 5, 7, -1, -2, -8, 1, -3]
    h = [g[i] - Fraction(g[5 * i % 9] + g[5 * (3 * i + 1) % 9], 2) for i in range(9)]
    w = [Fraction((-1) ** x, x) for x in range(1, 38)]

    def weight(x):
        return w[x - 1] if x <= len(w) else 0

    def table(modulus):
        row = centered(w, modulus)
        for x in range(max(9, modulus)):
            row[x % modulus] += Fraction(g[x % 9], max(9, modulus))
        return row

    lower = table(q)
    upper = table(3 * q)
    target = [Fraction(0)] * q
    for x in range(max(9, q)):
        target[x % q] += h[x % 9] / max(9, q)
    for x in range(1, 2 * len(w) + 1):
        slope = Fraction(3 if x % 2 else 1, 2)
        target[x % q] += weight(x) - slope * weight(step(x))
    check.check(f'normalization modulo {q}', sum(lower) == sum(upper) == 0)
    check.check(f'signed source modulo {q}', apply_equation(lower, upper) == target)


def moving_cutoff(q, check):
    """Use f=1 and compare the two shells with the class equations."""
    limit = 24 * q
    weights = [Fraction(1, x) for x in range(1, limit + 1)]
    actual = apply_equation(centered(weights, q), centered(weights, 3 * q))
    source = [Fraction(0)] * q
    boundary = [Fraction(0)] * q
    for x in range(1, 2 * limit + 1):
        if x % 2 and step(x) <= limit:
            source[x % q] += Fraction(1, x * (3 * x + 1))
        if x % 2 and 2 * limit // 3 < x <= limit:
            boundary[x % q] += Fraction(1, x)
        if x % 2 == 0 and limit < x:
            boundary[x % q] -= Fraction(1, x)
    check.check(
        f'cutoff identity modulo {q}',
        actual == [a + b for a, b in zip(source, boundary)],
    )
    # Bound ln(4/3)/2 by consecutive alternating partial sums.
    low = sum(Fraction((-1) ** (j + 1), 2 * j * 3**j) for j in range(1, 13))
    high = low + Fraction(1, 26 * 3**13)
    check.check(
        f'negative cutoff term modulo {q}',
        all(
            -high / q - Fraction(1, limit) <= v <= -low / q + Fraction(1, limit) < 0
            for v in boundary
        ),
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    steps, depth = (3, 2) if args.quick else (5, 4)
    for s in (1, 2):
        periods(s, steps, check)
    for r in range(depth + 1):
        signed_source(3**r, check)
        moving_cutoff(3**r, check)

    # Raise both bases in the two geometric comparisons to the fifth power.
    check.check('entropy ratio', 5**5 * 100**5 < 2**7 * 3**3 * 99**5)
    check.check('endpoint ratio', 3**3 * 100**5 < 2**5 * 97**5)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
