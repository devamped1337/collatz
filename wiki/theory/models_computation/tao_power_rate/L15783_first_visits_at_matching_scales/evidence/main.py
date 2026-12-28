"""Check finite parity, stop and product identities for L15783.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15783_first_visits_at_matching_scales/evidence/main.py
from the repository root. Uses Python integers, fractions and the shared tools.
Allow a few seconds. With --quick use 8 bits instead of 11. No asymptotic,
arithmetic input or probability estimate follows from these finite checks.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser


def step(x: int) -> int:
    return (3 * x + 1) // 2 if x % 2 else x // 2


def prefix(x: int, n: int) -> tuple[int, int]:
    count = 0
    for _ in range(n):
        count += x % 2
        x = step(x)
    return x, count


def lifted_rows(checker: Checker, n: int) -> None:
    """Check unequal prefix lengths and the simultaneous equality flag."""
    merged = held = 0
    for u in range(1, 2**n + 1):
        for slope, offset in ((1, 4), (3, 0), (3, 1), (9, -2)):
            v = slope * u + offset
            a, j = prefix(u, n - 2)
            b, k = prefix(v, n - 2)
            tie = 3**j == slope * 3**k
            merged += tie and a == b
            held += tie and a != b
            aa, jj = prefix(u + 2**n, n - 2)
            bb, kk = prefix(v + slope * 2**n, n - 2)
            if (jj, kk, aa - a, bb - b) != (j, k, 4 * 3**j, 4 * slope * 3**k):
                raise ArithmeticError(f'lift failed at {u}, {slope}, {offset}')
            if tie and (aa == bb) != (a == b):
                raise ArithmeticError(f'equality flag at {u}, {slope}, {offset}')
            if prefix(v, n)[1] != prefix(v + slope * 2**n, n)[1]:
                raise ArithmeticError(f'long count at {u}, {slope}, {offset}')
    checker.check(f'slope ties with equal sites: {merged}', merged > 0)
    checker.check(f'slope ties with different sites: {held}', held > 0)


def path(x: int) -> list[int]:
    sites = [x]
    for _ in range(1000):
        if sites[-1] == 1:
            return sites
        sites.append(step(sites[-1]))
    raise ArithmeticError(f'path limit at {x}')


def minimum(sites: list[int]) -> int:
    return min(range(len(sites)), key=lambda j: (sites[j] ** 16) << j)


def clock(sites: list[int], t: int) -> int:
    return sum(1 - 2 * (x % 2) for x in sites[:t])


def record(sites: list[int], t: int) -> tuple[int, int, Fraction]:
    product = Fraction(1)
    for x in sites[:t]:
        if x % 2:
            product *= Fraction(3 * x, 3 * x + 1)
    return sites[0], clock(sites, t), product


def normalize(ratio: Fraction) -> Fraction:
    """Reduce an exact ratio modulo powers of four thirds."""
    while ratio < 1:
        ratio *= Fraction(4, 3)
    while ratio >= Fraction(4, 3):
        ratio *= Fraction(3, 4)
    return ratio


def visits(checker: Checker, n: int) -> None:
    """Read stops directly, then reconstruct a clock difference from each ray."""
    first, second = [], []
    suffixes = 0
    for x in range(1, 2**n + 1):
        sites = path(x)
        head = minimum(sites)
        stop = next(i for i in range(len(sites)) if minimum(sites[i:]) == 0)
        if head != stop:
            raise ArithmeticError(f'first minimum at {x}')
        if 5 in sites and 85 in sites:
            raise ArithmeticError(f'both targets at {x}')
        if 5 in sites:
            t = sites.index(5)
            if t < stop:
                suffixes += 1
                if clock(sites, t) + clock(path(5), 4) != clock(sites, len(sites) - 1):
                    raise ArithmeticError(f'suffix from five at {x}')
            if t <= 5 * n and all(
                sites[i] ** 16 > (5**16 << (t - i)) for i in range(t)
            ):
                if t > stop:
                    raise ArithmeticError(f'strict stop at {x}')
                first.append(record(sites, t))
        if 85 in sites:
            t = sites.index(85)
            if t <= 6 * n:
                second.append(record(sites, t))

    groups: dict[tuple[Fraction, Fraction], int] = {}
    pairs = 0
    for x, m, d in first:
        for y, k, e in second:
            pairs += 1
            multiplier = normalize(e / d)
            expected = Fraction(y * 5, x * 85) * Fraction(2) ** (m - k)
            if normalize(expected) != multiplier:
                raise ArithmeticError(f'wrong clock factor at {x}, {y}')
            if groups.setdefault((Fraction(x, y), multiplier), m - k) != m - k:
                raise ArithmeticError(f'two differences at {x}, {y}')
    checker.check(f'nonempty suffixes from five: {suffixes}', suffixes > 0)
    checker.check(f'ordered products: {pairs}', pairs > 0)
    checker.check(
        f'distinct ratio and multiplier pairs: {len(groups)}', 0 < len(groups) < pairs
    )


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    n = 8 if args.quick else 11
    lifted_rows(checker, n)
    visits(checker, n)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
