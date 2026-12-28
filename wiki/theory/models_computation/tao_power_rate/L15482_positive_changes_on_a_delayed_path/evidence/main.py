"""Check finite identities in the delayed path argument of L15482.

From the claim folder, run uv run --no-sync python evidence/main.py.
Use the standard library and the project evidence harness. All arithmetic is
exact. Full mode takes a few seconds or less. Add --quick for smaller ranges.
Test strict arrivals and signed path tests, not the infinite comparison or
the existence of a miss.
"""

from __future__ import annotations

from fractions import Fraction
from functools import cache

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Take one positive shortcut step."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def parents(y: int) -> tuple[int, ...]:
    """Return every positive predecessor of y."""
    if y % 3 == 2:
        return 2 * y, (2 * y - 1) // 3
    return (2 * y,)


def strict(v: int, n: int) -> list[Fraction]:
    """Extend a strict prefix one site to the left at tilt 1/128."""
    frontier = [v]
    row = [Fraction(1)]
    for h in range(1, n + 1):
        threshold = v**128 << h
        frontier = [x for y in frontier for x in parents(y) if x**128 > threshold]
        row.append(sum((Fraction(v, x) for x in frontier), Fraction()))
    return row


def discount(seeds: tuple[int, ...]) -> dict[int, Fraction]:
    """Use 1/(j+1) through the first repetition on each path."""
    weights: dict[int, Fraction] = {}
    for y in seeds:
        seen = set()
        while y not in seen:
            weights[y] = max(weights.get(y, Fraction()), Fraction(1, len(seen) + 1))
            seen.add(y)
            y = step(y)
    return weights


def summation(chk: Checker, limit: int, n: int) -> None:
    """Test a rational discount and the partial summation with its error."""
    tests = [discount(seeds) for seeds in ((1,), (2,), (3, 5, 27), (7, 9, 11, 17))]
    cases = 0
    nonconstant = False
    for v in range(1, limit + 1):
        path = [v]
        for _ in range(n):
            path.append(step(path[-1]))
        row = strict(v, n)
        for h, mass in enumerate(row):
            if mass < Fraction(1, 1 << h) or (
                v % 3 == 0 and mass != Fraction(1, 1 << h)
            ):
                chk.check(f'All-even strict arrival at {v}, duration {h}', False)
        delta = [mass - (row[h - 1] if h else 0) for h, mass in enumerate(row)]
        for test in tests:
            f = [test.get(y, Fraction()) for y in reversed(path)]
            z = [value / (1 << h) for h, value in enumerate(f)]
            lhs = sum(a * b for a, b in zip(delta, z, strict=True))
            rhs = row[n] * z[n] + sum(row[h] * (z[h] - z[h + 1]) for h in range(n))
            good = all(f[h] <= (h + 1) * f[0] for h in range(n + 1))
            good &= all(z[h] >= z[h + 1] for h in range(n))
            good &= lhs == rhs and lhs >= min(row) * f[0]
            signed = sum(a * b for a, b in zip(delta, f, strict=True))
            error = sum(abs(a) * (b - c) for a, b, c in zip(delta, f, z, strict=True))
            good &= signed + error >= min(row) * f[0]
            if not good:
                chk.check(f'Partial summation at {v}', False)
            nonconstant |= len(set(f)) > 1 and f[0] > 0
            cases += 1
    chk.check(
        'Every terminal with every test, including varying weights',
        cases == 4 * limit and nonconstant,
    )


@cache
def mass(n: int, y: int) -> Fraction:
    """Sum reciprocal weights by inverting all n steps."""
    if n == 0:
        return Fraction(1, y)
    return sum((mass(n - 1, x) for x in parents(y)), Fraction())


def segment(chk: Checker, n: int) -> None:
    """Compare direct linear tests with the row from arbitrary preimages."""
    limit = 1 << n
    row = {y: mass(n, y) - mass(n - 1, y) for y in range(3, limit + 1)}
    paths = []
    for x in range(1, 129):
        path = [x]
        for _ in range(2 * n):
            path.append(step(path[-1]))
        if 1 not in path:
            paths.append(path[n : 2 * n])

    seeds = {path[0] for path in paths}
    weights: dict[int, Fraction] = {}
    for j in range(n):
        for path in paths:
            weights.setdefault(path[j], Fraction(1, j + 1))
    chk.check(
        f'Overlapping delayed segments at date {n}',
        bool(seeds) and min(weights) > 2 and len(weights) < n * len(seeds),
    )
    total = sum(value * weights.get(y, 0) for y, value in row.items())
    direct = Fraction()
    for x in range(1, limit**2 + 1):
        y = x
        for _ in range(n - 1):
            y = step(y)
        z = step(y)
        before = weights.get(y, 0) if y <= limit else 0
        after = weights.get(z, 0) if z <= limit else 0
        if before != after:
            direct += Fraction(after - before, x)
    top = sum(sorted((v for v in row.values() if v > 0), reverse=True)[: len(seeds)])
    chk.check(f'Signed test with the same output cutoff at date {n}', total == direct)
    chk.check(
        f'Bound by the largest positive entries at date {n}',
        total <= top * sum(Fraction(1, j + 1) for j in range(n)),
    )


def main() -> int:
    """Test both signs and the endpoints of a finite test segment."""
    args = evidence_parser(__doc__).parse_args()
    chk = Checker()
    summation(chk, 30 if args.quick else 120, 5 if args.quick else 10)
    for n in range(3, 6 if args.quick else 8):
        segment(chk, n)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
