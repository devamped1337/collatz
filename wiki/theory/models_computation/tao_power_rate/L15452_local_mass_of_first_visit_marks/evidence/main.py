"""Check first-visit concatenation and the two-coordinate shift in L15452.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/evidence/main.py
Add --quick for the smaller sample. Both use only Python and tools.
Use exact integers and fractions. Both modes take a few seconds or less.
No finite calculation estimates the limiting distributions.
"""

from __future__ import annotations

from fractions import Fraction
from functools import cache
from itertools import product

from tools import Checker, evidence_parser


@cache
def path(x: int) -> tuple[int, ...]:
    """List the simple path before the first repetition in this sample."""
    sites = []
    seen = set()
    for _ in range(1024):
        if x in seen:
            return tuple(sites)
        seen.add(x)
        sites.append(x)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    raise ValueError('sample exceeded the path budget')


@cache
def minimum(x: int) -> int:
    """Compare the sixteenth powers of all tilted values."""
    return min((u**16 << t, t) for t, u in enumerate(path(x)))[1]


def mark(sites: tuple[int, ...]) -> Fraction:
    """Compute the correction from the endpoints and count."""
    odd = sum(u % 2 for u in sites[:-1])
    return Fraction(sites[0] * 3**odd, sites[-1] << (len(sites) - 1))


def concatenation(limit: int, targets: list[int], check: Checker) -> None:
    """Compare the two orders of a visit and the minimum exactly."""
    valid_stops = True
    valid_marks = True
    counts = [0, 0, 0]
    for x in range(1, limit + 1):
        sites = path(x)
        h = minimum(x)
        for y in targets:
            j = next(t for t, z in enumerate(sites) if z == y or not minimum(z))
            z = sites[j]
            valid_stops &= j + minimum(z) == h
            if y not in sites:
                continue
            t = sites.index(y)
            counts[(t > h) - (t < h) + 1] += 1
            valid_stops &= j == min(t, h)
            full = mark(sites[: t + 1])
            at_minimum = mark(sites[: h + 1])
            if t < h:
                valid_marks &= full * mark(sites[t : h + 1]) == at_minimum
            else:
                valid_marks &= at_minimum * mark(sites[h : t + 1]) == full
    check.check('first minimum on every stopped suffix', valid_stops)
    check.check('first-visit marks on both sides of the minimum', valid_marks)
    check.check('all three possible orderings occur', all(counts), str(counts))
    print('Visits before, at, after the minimum', counts)


def normalize(x: Fraction) -> tuple[Fraction, int]:
    """Return the representative in [1,2) and the exponent added."""
    exponent = 0
    while x < 1:
        x *= 2
        exponent += 1
    while x >= 2:
        x /= 2
        exponent -= 1
    return x, exponent


def output(
    height: int, r: Fraction, q: int, offset: int, y: int
) -> tuple[int, tuple[int, int, Fraction] | None]:
    """Attach an adjusted count, time and continuous mark to a visit."""
    point, shift = normalize(r * Fraction(3) ** -q)
    point *= 1 << height
    x = int(point) + offset
    sites = path(x)
    if y not in sites:
        return x, None
    t = sites.index(y)
    odd = sum(u % 2 for u in sites[:t])
    return x, (odd - q, t - shift, mark(sites[: t + 1]) * point / x)


def stationarity(height: int, width: int, targets: list[int], check: Checker) -> None:
    """Check translations with both signs and octave wrap."""
    valid = True
    weights = True
    hits = misses = 0
    # Include r=1 and r=3/2 to exercise exact octave boundaries.
    sampled = [Fraction(j, 8) for j in range(8, 16)]
    for r, q, offset, y in product(
        sampled, range(-width, width + 1), range(-1, 2), targets
    ):
        x, record = output(height, r, q, offset, y)
        if record is not None:
            p, t, weight = record
            weights &= weight == r * Fraction(2) ** (height - t) * Fraction(3) ** p / y
            hits += 1
        else:
            misses += 1
        for k in [-5, -1, 1, 4]:
            translated, shift = normalize(r * Fraction(3) ** k)
            start, moved = output(height, translated, q + k, offset, y)
            expected = None if record is None else (p - k, t + shift, weight)
            valid &= start == x and moved == expected
    check.check('both visits and omissions occur', bool(hits and misses))
    check.check('continuous output computed from both coordinates', weights)
    check.check('both coordinates translate and the weight is fixed', valid)
    print('Output hits and misses', hits, misses)


def main() -> int:
    """Run both comparisons with the selected bounds."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    targets = [1, 2, 3, 5, 7, 16, 41]
    limit, height, width = (256, 7, 3) if args.quick else (4096, 10, 9)
    concatenation(limit, targets, check)
    stationarity(height, width, targets, check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
