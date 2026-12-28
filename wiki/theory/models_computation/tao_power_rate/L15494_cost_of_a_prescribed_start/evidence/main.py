"""Check the integer-edge identity, last digit correction and path minimax.

Run from the repository root with uv run --no-sync python and this file.
Default tests reach depth four for the exact linear systems, eight for
the edge identity and forty for the path problems. Allow a few seconds.
Uses integers, fractions and the repository harness. Add --quick for
smaller ranges. No asymptotic estimates or full Poisson optima are tested.
"""

from fractions import Fraction
from heapq import heappop, heappush

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def branches(x, q):
    even = (x * pow(2, -1, q) - 1) % q + 1
    odd = ((3 * x + 1) * pow(2, -1, 3 * q) - 1) % (3 * q) + 1
    return even, odd


def edge_test(n, check):
    q = 3 ** (n - 1)
    z = Fraction(1, 9)
    top = {x: Fraction(x - (3 * q + 1) // 2, q**3) for x in range(1, 3 * q + 1)}
    row = {x: top[x] + top[x + q] + top[x + 2 * q] for x in range(1, q + 1)}
    valid = 0
    for x in range(1, q // 2 + 1):
        even, odd = branches(x, q)
        d = Fraction(3 * x, 3 * x + 1) if x % 2 else Fraction(1)
        residual = d * row[x] - row[even] / 2 - 3 * top[odd] / 2 + z / q
        y = step(x)
        if x % 2:
            unused = row[even] / 2
            lift = y * (top[y + q] + top[y + 2 * q])
            indices = 2 * even >= q and odd == y
        else:
            unused = 3 * top[odd] / 2
            lift = 0
            indices = 2 * odd >= 3 * q and even == y
        corrected = x / d * (residual - z / q + unused) - lift
        valid += indices and corrected == x * row[x] - y * row[y]
    check.check(f'n={n} scaled edges including unused branches', valid == q // 2)


def solve(matrix, rhs):
    """Exact elimination with the last coordinate as right hand side."""
    size = len(rhs)
    rows = [
        list(map(Fraction, row)) + [Fraction(value)]
        for row, value in zip(matrix, rhs, strict=True)
    ]
    for j in range(size):
        pivot = next(i for i in range(j, size) if rows[i][j])
        rows[j], rows[pivot] = rows[pivot], rows[j]
        rows[j] = [x / rows[j][j] for x in rows[j]]
        for i in range(size):
            if i != j and rows[i][j]:
                rows[i] = [
                    x - rows[i][j] * y for x, y in zip(rows[i], rows[j], strict=True)
                ]
    return [row[-1] for row in rows]


def correction_test(n, check):
    size = 3**n
    # Index the density by ordinary residues, including zero.
    matrix = [[1] * size for _ in range(size)]
    for x in range(size):
        matrix[x][x] += 2
        matrix[x][x * pow(2, -1, size) % size] -= 1
        matrix[x][(3 * x + 1) * pow(2, -1, size) % size] -= 1
    nu = solve(list(zip(*matrix, strict=True)), [1] * size)
    check.check(f'n={n} stationary probability', sum(nu) == 1 and min(nu) >= 0)

    def center(values):
        q = size // 3
        means = [sum(values[x::q]) / 3 for x in range(q)]
        return [value - means[x % q] for x, value in enumerate(values)]

    delta = center([size * x for x in nu])
    u = center([Fraction((x > 0) - (x < 0)) for x in delta])

    def mean(values):
        return sum(a * b for a, b in zip(nu, values, strict=True))

    check.check(
        f'n={n} last digit denominator',
        mean(u) == sum(map(abs, delta)) / size > 0,
    )
    h = [0] * size
    h[1], h[2] = 1, -n
    ratio = mean(h) / mean(u)
    adjusted = [a - ratio * b for a, b in zip(h, u, strict=True)]
    check.check(f'n={n} nontrivial adjustment', mean(h) != 0 and mean(adjusted) == 0)
    # Solve (2I - 2P + all ones)g = -2 adjusted.
    g = solve(matrix, [-2 * v for v in adjusted])
    check.check(f'n={n} centered potential', sum(g) == 0)
    for r in range(n):
        q = 3**r
        valid = 0
        for i in range(1, q + 1):
            even, odd = branches(i, q)
            row = sum(g[i % q :: q]) - sum(g[even % q :: q]) / 2
            row -= 3 * sum(g[odd % (3 * q) :: 3 * q]) / 2
            valid += row == -sum(h[i % q :: q])
        check.check(f'n={n} original sources canceled at level {r}', valid == q)


def certificate(m, n, check):
    """Compare explicit path mixtures with edge charges in units of Q."""
    N = n + 1
    if m == 2:
        paths = ((1,), (2,))
        charges = {1: Fraction(N + 2 * N**2, 3), 2: Fraction(N**2 - N, 3)}
    else:
        paths = ((4,), (8, 5, 3))
        charges = {4: N + Fraction(2 * N**2, 3), 8: Fraction(N**2, 3) - N}
    valid = True
    load = {}
    for path, weight in zip(paths, (Fraction(2, 3), Fraction(1, 3)), strict=True):
        v = m
        for x in path:
            y = step(x)
            valid &= v in (x, y)
            v = x + y - v
            load[x] = load.get(x, 0) + weight * x
        valid &= 0 < v < m
    cost = N * sum(load.values()) + N**2 * max(load.values())
    check.check(
        f'm={m}, n={n} paths and dual budget',
        valid and min(charges.values()) >= 0 and sum(charges.values()) == N**2,
    )
    # Positive edge lengths make the first smaller vertex final.
    queue = [(0, m)]
    seen = set()
    while queue:
        dist, v = heappop(queue)
        if v in seen:
            continue
        if v < m:
            check.check(f'm={m}, n={n} matching lower bound', dist == cost)
            return
        seen.add(v)
        edges = [(v, step(v)), (2 * v, 2 * v)]
        if v % 3 == 2:
            x = (2 * v - 1) // 3
            edges.append((x, x))
        for x, neighbor in edges:
            heappush(queue, (dist + x * (N + charges.get(x, 0)), neighbor))
    check.check(f'm={m}, n={n} path exists', False)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    for n in range(2, 5 if args.quick else 9):
        edge_test(n, check)
    for n in range(1, 4 if args.quick else 5):
        correction_test(n, check)
    for n in range(2, 7 if args.quick else 41):
        for m in (2, 4):
            certificate(m, n, check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
