"""Check finite class projections, Fourier squares and affine prefixes.

Run uv run --no-sync python and the path of this file from the repository root.
Use Python integers and the shared evidence harness. In a few seconds the full
run checks moduli Dq with q through 24 and every positive offset through D
for six choices of D. The quick run stops at q=8. The prefix checks use D
through 32 or 8. Neither run certifies any asymptotic estimate.
"""

from __future__ import annotations

from functools import cache
from math import lcm

from tools import Checker, evidence_parser


@cache
def primitive_sum(s: int, shift: int) -> int:
    """Sum the characters of exact order s at one integer."""
    total = s if shift % s == 0 else 0
    return total - sum(primitive_sum(d, shift) for d in range(1, s) if s % d == 0)


def projection(step: int, q: int, a: int) -> tuple[bool, bool]:
    """Check one finite block of the discrepancy for f(x)=1/(x+1)."""
    modulus = step * q
    lo, hi = 2 * modulus + 1, 4 * modulus + 1
    scale = lcm(*range(lo + 1, hi + 2))
    ordinary = scale // (lo + 1) - scale // (hi + 1)

    def discrepancy(period: int, residue: int) -> int:
        first = lo + 1 + (residue - lo - 1) % period
        total = sum(scale // (x * (x + 1)) for x in range(first, hi + 1, period))
        return period * total - ordinary

    binary = q & -q
    full = [discrepancy(modulus, a + step * r) for r in range(q)]
    projected = [discrepancy(step * binary, a + step * r) for r in range(binary)]
    agrees = all(
        sum(full[r::binary]) == (q // binary) * projected[r] for r in range(binary)
    )
    square = sum((value - projected[r % binary]) ** 2 for r, value in enumerate(full))

    # Form Fourier coefficients from the unrestricted sequence in n.
    weights = []
    for n in range(2 * q - 1, 4 * q + 2):
        x = a + step * n
        if lo < x <= hi:
            weights.append(step * (scale // (x * (x + 1))))
    correlations = [
        sum(left * right for left, right in zip(weights, weights[shift:]))
        for shift in range(len(weights))
    ]
    spectrum = 0
    for s in range(1, q + 1):
        if q % s == 0 and binary % s:
            spectrum += primitive_sum(s, 0) * correlations[0]
            spectrum += 2 * sum(
                primitive_sum(s, shift) * correlations[shift]
                for shift in range(1, len(weights))
            )
    return agrees, square == q * spectrum and (square == 0) == (q == binary)


def endpoint(x: int, h: int) -> tuple[int, int]:
    """Return shortcut site and odd count at time h."""
    count = 0
    for _ in range(h):
        count += x % 2
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return x, count


def main() -> int:
    """Check all specified parameters including a=D and q a power of two."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    limit = 8 if args.quick else 24
    for step in (1, 2, 3, 4, 6, 12):
        tests = [
            projection(step, q, a)
            for q in range(1, limit + 1)
            for a in range(1, step + 1)
        ]
        check.check(f'D={step} class projections', all(ok for ok, _ in tests))
        check.check(f'D={step} residual squares', all(ok for _, ok in tests))

    # Also allow a>D, as in the exact representative test.
    bound = 8 if args.quick else 32
    mismatches = []
    for step in range(1, bound + 1):
        h = (step & -step).bit_length() - 1
        for a in range(1, 2 * step + 1):
            site, count = endpoint(a, h)
            slope = (step >> h) * 3**count
            for n in range(bound + 1):
                if endpoint(a + step * n, h) != (site + slope * n, count):
                    mismatches.append((step, a, n))
    check.check('prefix sites and counts', not mismatches, str(mismatches[:1]))
    print(f'Projection q through {limit}, prefix D and n through {bound}')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
