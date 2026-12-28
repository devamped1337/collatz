"""Check grid coefficients and finite harmonic sums using exact integers.

From the repository root run uv run --no-sync python and this file.
The full run takes a few seconds or less for even lengths through ten.
The quick run stops at six. Neither checks an asymptotic estimate.
"""

from math import comb, lcm

from tools import Checker, evidence_parser


def balanced(n):
    """Generate all balanced representatives from the words."""
    size = 1 << n
    inverse = pow(3, -(n // 2), size)
    for word in range(size):
        if word.bit_count() == n // 2:
            carry = 0
            for h in range(n):
                if word >> h & 1:
                    carry = 3 * carry + (1 << h)
            yield -carry * inverse % size


def count(x, t):
    total = 0
    for _ in range(t):
        if x % 2:
            total += 1
            x = 3 * x + 1
        x //= 2
    return total


def kernel(size, radius, scale):
    """Return scale times K_radius(r/size) on one period."""
    table = [-2 * sum(scale // h for h in range(1, radius + 1))] * size
    for h in range(1, radius * size + 1):
        term = size * (scale // h)
        table[h % size] += term
        table[-h % size] += term
    return table


def grid(n, check):
    size = 1 << n
    scale = lcm(*range(1, size * 3 + 1))
    tables = {radius: kernel(size, radius, scale) for radius in (1, 3)}
    words = list(balanced(n))
    check.check(
        f'length {n} balanced representatives',
        len(set(words)) == len(words) == comb(n, n // 2),
    )
    for i in range(n + 1):
        depth = 1 << i
        period = size // depth
        hits = [0] * period
        for x in words:
            hits[x % period] += 1
        predicted = []
        for r in range(period):
            ell = n // 2 - count(r, n - i)
            predicted.append(comb(i, ell) if 0 <= ell <= i else 0)
        check.check(f'length {n} depth {i} prefix counts', hits == predicted)
        check.check(f'length {n} depth {i} poles', (hits[0] > 0) == (i >= n // 2))
        # Each translate runs through exactly one class modulo period.
        for radius, values in tables.items():
            target = kernel(period, depth * radius, scale)
            shift = 2 * sum(scale // h for h in range(radius + 1, depth * radius + 1))
            check.check(
                f'length {n} depth {i} radius {radius} grid means',
                all(
                    sum(values[r::period]) == depth * (target[r] + shift)
                    for r in range(period)
                ),
            )


def folded(j, radius, check):
    size = 1 << j
    limit = 3 * size * radius
    scale = lcm(*range(1, limit + 1))
    observed = [0] * size
    for y in range(-limit, limit + 1):
        if y:
            observed[y % size] -= scale // abs(y)
        if (2 * y - 1) % 3 == 0:
            observed[y % size] += (6 * scale) // abs(2 * y - 1)
    odd = kernel(2 * size, radius, scale)
    all_sites = kernel(size, 3 * radius, scale)
    shift = 2 * sum(scale // h for h in range(radius + 1, 3 * radius + 1))
    inverse = pow(3, -1, 2 * size)
    predicted = [
        odd[(2 * r - 1) * inverse % (2 * size)] - all_sites[r] - shift
        for r in range(size)
    ]
    check.check(
        f'date {j} radius {radius} signed residue weights',
        [size * v for v in observed] == predicted,
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    end = 6 if args.quick else 10
    for n in range(2, end + 1, 2):
        grid(n, check)
    for radius in (1, 3):
        for j in range(end):
            folded(j, radius, check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
