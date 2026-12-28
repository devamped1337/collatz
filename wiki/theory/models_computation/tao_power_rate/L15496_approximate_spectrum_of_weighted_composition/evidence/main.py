"""Check finite inverse masses and weighted composition residuals exactly.

From the repository root use uv run --no-sync python and this file.
The full run goes through depth seven, the quick run through four.
Both take a few seconds or less. These finite grids prove no limiting
rate, spectral assertion, or decision about escape.
"""

from fractions import Fraction

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def inverse_rows(n, size):
    # Keep the numerators of the full and unit-source masses at r=2.
    rows = [(1, int(y % 3 != 0)) for y in range(size)]
    for _ in range(n):
        new = []
        for y in range(size):
            v, w = rows[2 * y % size]
            if y % 3 == 2:
                full, units = rows[(2 * y - 1) // 3]
                v += 9 * full
                w += 9 * units
            new.append((v, w))
        rows = new
    return rows


def forward_rows(n, size):
    # No source above 2^n times the target can reach it at step n.
    rows = [(0, 0)] * size
    for x in range(1, (size << n) + 1):
        y = x
        weight = 1
        for _ in range(n):
            if y % 2:
                weight *= 9
            y = step(y)
        if y <= size:
            v, w = rows[y % size]
            rows[y % size] = (v + weight, w + (weight if x % 3 else 0))
    return rows


def levels(y, depth):
    layer = {y: Fraction(1)}
    yield layer
    for _ in range(depth):
        children = {}
        for u, weight in layer.items():
            children[2 * u] = weight / 2
            if u % 3 == 2:
                children[(2 * u - 1) // 3] = 3 * weight / 2
        layer = children
        yield layer


def witness(check, k, m, n, last):
    y = 2**k
    layers = list(levels(y, n + 1))
    sites = set().union(*layers)
    check.check(f'disjoint levels at 2^{k}', len(sites) == sum(map(len, layers)))
    check.check(
        f'two scales at 2^{k}',
        (y + 1) % 3**m == 0
        and max(layers[m].values()) == Fraction(3, 2) ** m
        and sum(t**2 for t in layers[-1].values()) == last <= 1,
    )
    for p, s in [(1, 2), (2, 1)]:
        for z in [1, -1]:
            f = {
                x: t**s * z**j
                for j, row in enumerate(layers[:-1])
                for x, t in row.items()
            }
            residual = {}
            for x in sites:
                weight = Fraction(3 if x % 2 else 1, 2) ** s
                value = weight * f.get(step(x), 0) - z * f.get(x, 0)
                if value:
                    residual[x] = value
            check.check(
                f'residual at 2^{k}, p={p}, z={z}',
                set(residual) == {y} | layers[-1].keys()
                and residual[y] == -z
                and sum(abs(u) ** p for u in residual.values()) == 1 + last
                and sum(abs(u) ** p for u in f.values()) >= Fraction(9, 4) ** m,
            )
    return sites


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    minima = [1, 1, 1, 10, 10, 19, 100]
    for n in range(1, 1 + (4 if args.quick else 7)):
        size = 3 ** (n + 1)
        rows = inverse_rows(n, size)
        check.check(f'forward and inverse tables at {n}', rows == forward_rows(n, size))
        check.check(f'full mean at {n}', sum(v for v, _ in rows) == size * 4**n)
        check.check(
            f'unit comparison at {n}',
            all(w <= v <= (1 + 9 * n) * w for y, (v, w) in enumerate(rows) if y % 3),
        )
        check.check(
            f'unit minimum at {n}',
            min(w for y, (_, w) in enumerate(rows) if y % 3) == minima[n - 1],
        )
    support = set()
    for k, m, n, last in [
        (3, 2, 3, Fraction(181, 256)),
        (27, 4, 6, Fraction(7835, 8192)),
        (45, 3, 5, Fraction(1729, 4096)),
    ]:
        sites = witness(check, k, m, n, last)
        check.check(f'support separation at 2^{k}', support.isdisjoint(sites))
        support.update(sites)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
