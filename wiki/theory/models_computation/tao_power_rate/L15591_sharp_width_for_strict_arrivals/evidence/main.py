"""Compare signed strict rows with first visits and locate close resonances.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15591_sharp_width_for_strict_arrivals/evidence/main.py
from the repository root. Only Python and the repository tools are needed.
Exact rational examples for Sections 1, 2 and 5 take a few seconds at most.
Quick mode tests times through seven and frequencies through 24 instead
of times through thirteen and frequencies through 512. These examples
do not establish the uniform estimates or the asymptotic criterion.
"""

from __future__ import annotations

from bisect import bisect_right
from collections import defaultdict
from fractions import Fraction as Q
from itertools import pairwise
from math import comb

from tools import Checker, evidence_parser

EDGES = (1, 2, 3, 4, 6, 8, 12, 16, 24, 32)


def rows(z: int, depth: int) -> list[dict[tuple[int, Q], Q]]:
    """Grow the strict rows backwards, keeping the offset and count."""
    sites = [(z, 0)]
    result = []
    for t in range(depth + 1):
        row = {}
        pending = []
        for x, h in sites:
            weight = Q(3**h, 2**t)
            row[h, z - weight * x] = weight
            parents = [(2 * x, h)]
            if x % 3 == 2:
                parents.append(((2 * x - 1) // 3, h + 1))
            pending.extend((v, k) for v, k in parents if v**16 > 2 ** (t + 1) * z**16)
        result.append(row)
        sites = pending
    return result


def expansion(z: int, depth: int, cut: int) -> tuple[dict, dict, bool]:
    """Test every final row against the bins after propagating signed errors."""
    starts = rows(z, depth)
    mass = defaultdict(Q)
    count = defaultdict(Q)
    negative = False
    for j in range(cut, depth + 1):
        source = defaultdict(Q, starts[j])
        if j > cut:
            for (h, offset), weight in starts[j - 1].items():
                source[h, offset] -= weight / 2
                source[h + 1, offset] -= weight / 2
        for (h, offset), weight in source.items():
            negative |= weight < 0
            d = 1 - offset / z
            for m in range(depth - j + 1):
                for k in range(m + 1):
                    ratio = Q(2 ** (j + m), 3 ** (h + k)) * d
                    if not EDGES[0] <= ratio < EDGES[-1]:
                        continue
                    key = (j + m, h + k, bisect_right(EDGES, ratio) - 1)
                    value = Q(comb(m, k), 2**m) * weight / d
                    mass[key] += value
                    count[key] += value * ratio
    return (
        {key: v for key, v in mass.items() if v},
        {key: v for key, v in count.items() if v},
        negative,
    )


def first_visit(x: int, z: int, depth: int) -> tuple[int, int] | None:
    """Stop at the first visit, then check the entire preceding path."""
    sites = []
    for t in range(depth + 1):
        if x == z:
            if all(v**16 > 2 ** (t - i) * z**16 for i, v in enumerate(sites)):
                return t, sum(v % 2 for v in sites)
            return None
        sites.append(x)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return None


def forward(z: int, depth: int, cut: int) -> tuple[dict, dict]:
    """Enumerate starts in each bin independently of the reverse tree."""
    mass = defaultdict(Q)
    count = defaultdict(int)
    for i, (left, right) in enumerate(pairwise(EDGES)):
        for x in range(left * z, right * z):
            visit = first_visit(x, z, depth)
            if visit is not None and visit[0] >= cut:
                key = (*visit, i)
                mass[key] += Q(z, x)
                count[key] += 1
    return mass, count


def frequencies(checker: Checker, limit: int) -> None:
    """Compare 2 raised to the distance to the nearest integer exactly."""
    best = Q(2)
    records = []
    for k in range(1, limit + 1):
        value = 3**k
        lower = 2 ** (value.bit_length() - 1)
        ratio = min(Q(value, lower), Q(2 * lower, value))
        if ratio < best:
            best = ratio
            records.append((k, ratio))
    expected = [1, 2, 5, 12, 41, 53, 306]
    checker.check(
        'spacing records',
        [k for k, _ in records] == [k for k in expected if k <= limit],
    )
    checker.check(
        'scaled distance below one at L=k^2', all(q**k < 2 for k, q in records)
    )


def main() -> int:
    """Compare both observations and check the small spacing examples."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    depth = 7 if args.quick else 13
    checker.check(
        'strictness at target five',
        first_visit(12, 5, 3) is None and first_visit(13, 5, 3) == (3, 1),
    )
    for z in (1, 2, 3, 5, 8, 17):
        for cut in (0, depth // 2):
            mass, count, negative = expansion(z, depth, cut)
            direct_mass, direct_count = forward(z, depth, cut)
            checker.check(
                f'target {z} after cut {cut}: signed harmonic rows and counts',
                negative and mass == direct_mass and count == direct_count,
            )
    frequencies(checker, 24 if args.quick else 512)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
