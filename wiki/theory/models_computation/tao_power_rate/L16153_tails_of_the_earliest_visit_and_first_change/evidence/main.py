"""Check half-line voids, marking and Gaussian constants.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16153_tails_of_the_earliest_visit_and_first_change/evidence/main.py
Use --quick for fewer lattice sizes and shorter Gaussian sums.
Both modes check integer path counts and floating point quadrature
with the standard library, taking a few seconds or less. These
tests supply no error bound on either limiting law.
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Callable
from functools import cache
from itertools import combinations, product
from math import comb, erfc, exp, fsum, log, pi, sqrt

from tools import Checker, evidence_parser


def forward(n: int) -> Counter[int]:
    """Count occupied cell masks by independent arrows at the live sites."""
    states = Counter({tuple(range(-2 * n, 1, 2)): 1})
    for _ in range(n):
        following: Counter[tuple[int, ...]] = Counter()
        for sites, count in states.items():
            weight = count << (n + 1 - len(sites))
            for jumps in product((-1, 1), repeat=len(sites)):
                outputs = {s + j for s, j in zip(sites, jumps, strict=True)}
                following[tuple(sorted(outputs))] += weight
        states = following
    masks: Counter[int] = Counter()
    for sites, count in states.items():
        mask = sum(1 << ((x + n - 2) // 2) for x in sites if x > 1 - n)
        masks[mask] += count
    return masks


def check_lattice(check: Checker, n: int) -> None:
    """Recover every void probability by opposite cuts with reflection."""
    counts = forward(n)
    paths = 1 << (n * (n + 1))
    check.check(
        'live-site weights', sum(counts.values()) == paths and max(counts) < 1 << n
    )
    cuts = list(range(1 - n, n + 2, 2))
    landing = [{y + 2 * j - n: comb(n, j) for j in range(n + 1)} for y in cuts]
    levels = range(1 - 2 * n, 2 * n + 2, 2)
    scale = 4**n

    @cache
    def pair(i: int, j: int) -> int:
        a, b = landing[i], landing[j]
        return scale - sum(
            a.get(s, 0) * b.get(t, 0) - a.get(t, 0) * b.get(s, 0)
            for s, t in combinations(levels, 2)
            if s < 0
        )

    @cache
    def pf(ends: tuple[int, ...]) -> int:
        if not ends:
            return 1
        return sum(
            (-1) ** (j - 1) * pair(ends[0], ends[j]) * pf(ends[1:j] + ends[j + 1 :])
            for j in range(1, len(ends))
        )

    voids = []
    for mask in range(1 << n):
        ends = tuple(k for i in range(n) if mask >> i & 1 for k in (i, i + 1))
        empty = sum(count for occupied, count in counts.items() if not occupied & mask)
        check.check(
            f'{n} steps, mask {mask}',
            pf(ends) * paths == empty * scale ** mask.bit_count(),
        )
        voids.append(empty)

    for keep in (1, 2, 3):
        delete = 4 - keep
        from_cells = sum(
            empty * keep ** mask.bit_count() * delete ** (n - mask.bit_count())
            for mask, empty in enumerate(voids)
        )
        from_sites = sum(
            count * delete ** mask.bit_count() * 4 ** (n - mask.bit_count())
            for mask, count in counts.items()
        )
        check.check(f'{n} steps, retention {keep}/4', from_cells == from_sites)
    print('Steps, void events, weighted histories', n, len(voids), paths)


def integral(f: Callable[[float], float], a: float, b: float) -> float:
    """Apply composite Simpson quadrature to a smooth integral on a finite interval."""
    pieces = 2048
    h = (b - a) / pieces
    odd = fsum(f(a + i * h) for i in range(1, pieces, 2))
    even = fsum(f(a + i * h) for i in range(2, pieces, 2))
    return h * (f(a) + 4 * odd + 2 * even + f(b)) / 3


def gaussian(x: float, variance: int) -> float:
    """Use a variance, not a standard deviation, as the second argument."""
    return exp(-(x * x) / (2 * variance)) / sqrt(2 * pi * variance)


@cache
def product_integral(j: int, k: int) -> float:
    """Integrate one grouped convolution term."""

    def term(x: float) -> float:
        return x * gaussian(x, 2 * j) * gaussian(x, 2 * k) / (j * k)

    return integral(term, 0, 12 * sqrt(2 * min(j, k)))


def check_constant(check: Checker, p: float, cutoff: int) -> None:
    """Compare equal finite truncations using Theorem 3 and Corollary 7."""
    z = 4 * p * (1 - p)
    d = sqrt(-log(z))
    edge = bulk = 0.0
    for n in range(2, cutoff + 1):
        h = fsum(1 / sqrt(j * (n - j)) for j in range(1, n))
        total = fsum(product_integral(j, n - j) for j in range(1, n))
        check.check('Gaussian convolution', abs(total - h / (2 * pi * n)) < 1e-9)
        edge += z**n * (total - (0.5 / n if p == 0.5 else 0)) / 2
        bulk += z**n * (h - (pi if p == 0.5 else 0)) / (4 * pi * n)
    if p < 0.5:
        edge += 0.5 * log((1 - 2 * p) / (1 - p))
        bulk += log(sqrt(1 - 2 * p) / (1 - p))
    elif p == 0.5:
        edge += 0.5 * log(2) - 0.25
        bulk += log(2) - 0.25
    else:
        moment = integral(lambda x: exp(d * x) * gaussian(x, 1), -12, 12)
        weighted = integral(lambda x: x * exp(d * x) * gaussian(x, 2), -20, 20)
        edge += log(sqrt(2 * p - 1) / (16 * p**1.5 * (1 - p) ** 2)) - log(
            d * weighted * moment
        )
        bulk += log(sqrt(2 * p - 1) / (4 * (1 - p) * d * d))
        for n in range(1, cutoff + 1):
            tilted = integral(
                lambda x, k=n: exp(d * x) * gaussian(x, 2 * k), -12 * sqrt(2 * n), 0
            )
            edge -= 2 * z**n * tilted / n
            bulk -= erfc(d * sqrt(n)) / n
    ratio = exp(edge - bulk)
    check.check('half-line to interval', abs(ratio - sqrt(1 - p)) < 1e-8)
    print('Retention, truncation, ratio', p, cutoff, round(ratio, 9))


def main() -> int:
    """Check exact voids and retention, then numerical constant differences."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    for n in range(1, 4 if args.quick else 6):
        check_lattice(check, n)
    for p in (0.25, 0.5, 0.75) if args.quick else (0.125, 0.25, 0.5, 0.75, 0.875):
        check_constant(check, p, 4 if args.quick else 12)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
