"""Check the signed shell reductions and numerical factors of L16031.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16031_effective_deadline/evidence/main.py
Both modes use Python integers, 160-bit Arb balls, and the shared harness.
Allow several seconds. The examples test progression lifts at small heights.
They do not reach the thresholds for the stronger prefix bounds.
"""

from __future__ import annotations

from math import gcd

from flint import arb, ctx

from tools import Checker, evidence_parser

# Savings have denominator 10^8. The last column bounds the exponent
# of the all-scale factor for the prime estimate rows.
PRIME = (
    (1000, 5121140, 77727482),
    (2000, 5146938, 78426186),
    (4000, 5159863, 78776895),
    (10000, 5167627, 78988074),
    (10**7, 5172800, 79128295),
    (1000, 5120000, 77191682),
    (10000, 5160000, 75403384),
)
RADICAL = ((158, 5367126), (10**7, 5799320))


def check_constants(check: Checker) -> None:
    """Compute the single-block savings, strip costs, and all-scale factors."""
    theta = arb(3).log_base(2)
    for r, target, bound in (*PRIME, *((r, target, None) for r, target in RADICAL)):
        p = (1 - arb(1) / r) / theta
        d = 1 + p * p.log_base(2) + (1 - p) * (1 - p).log_base(2)
        g = arb(target) / 10**8
        check.check('admissible tilt', 2**24 >= r >= 16 and arb(1) / 2 < p < 1)
        check.check('ordered savings', 1000 * d > 47 and d < g and 1000 * g < 58)
        for power, cap in ((d, 128), (g, 64)):
            check.check(
                'shell factor', 2 ** (1 + 2 * power) < cap * (1 - 2 ** (-power))
            )
        check.check('trivial range', 2 * (4 * r * r) ** d < 2**223)
        if bound is not None:
            cost = 223 + (g - d) * (47 * 10**9 + 1)
            check.check('all-scale ceiling', bound - 1 < cost < bound)
        else:
            check.check('radical cost', 125 * (g - d) < 1)
        print(
            'r, scaled g, first-block saving, cost ceiling',
            r,
            target,
            d.str(12),
            bound,
        )


def word(y: int, q: int, steps: int) -> int:
    """Compute the parity word by direct signed iteration."""
    mask = 0
    for _ in range(steps):
        mask = 2 * mask + y % 2
        y = (3 * y + q if y % 2 else y) // 2
    return mask


def check_shells(check: Checker, limit: int) -> tuple[int, int, int]:
    """Match complete signed progressions against consecutive starts for T."""
    shells = blocks = points = 0
    for q in (-27, -15, -5, -1, 1, 5, 15, 27):
        size = abs(q)
        for h in range(2, limit + 1):
            width = 1 << (h - 1)
            for sign in (-1, 1):
                step = sign * (1 if q > 0 else -1)
                for steps in {45 * (h - 1) // 37, 3 * (h - 1) // 2}:
                    inverse = pow(q, -1, 1 << steps)
                    for d in sorted({gcd(size, 3**j) for j in range(4)}):
                        direct = {
                            sign * y: word(sign * y, q, steps)
                            for y in range(size << h, size << (h + 1), d)
                        }
                        lifted = {}
                        for residue in range(0, size, d):
                            for half in range(2):
                                base = sign * (
                                    (size << h) + residue + half * size * width
                                )
                                c = (inverse * base) % (1 << steps)
                                for i in range(width):
                                    lifted[base + step * q * i] = word(
                                        c + step * i, 1, steps
                                    )
                                blocks += 1
                        check.check('shell and every parity prefix', lifted == direct)
                        shells += 1
                        points += len(direct)
    print('Signed shells, blocks, points', shells, blocks, points)
    return shells, blocks, points


def main() -> int:
    """Check all numerical rows and two possible sizes of the lift grid."""
    args = evidence_parser(__doc__).parse_args()
    ctx.prec = 160
    check = Checker(quiet=True)
    check_constants(check)
    expected = (288, 4752, 64416) if args.quick else (480, 7920, 537504)
    check.check(
        'complete lift grid', check_shells(check, 6 if args.quick else 9) == expected
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
