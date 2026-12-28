"""Test the divisor windows, discard sets, and recovery of two periods.

From the repository root with the repository tools installed, run
uv run --no-sync python wiki/theory/g0_cycles/L15562_counting_lengths_of_sparse_mixed_words/evidence/main.py
Both modes take a few seconds or less. Add --quick to reduce the
heights. All tests use exact integer arithmetic. The finite sets
test the operations in the proof, not Ford's estimates or a limit.
"""

from math import gcd, isqrt, lcm

from tools import Checker, evidence_parser


def multiples(x, width, scale, d):
    """Enumerate the scaled window by the multiples of each divisor."""
    lower, upper = (x - width) // d**2, x // d**2
    first, last = isqrt(x) // d + 1, isqrt(scale * x) // d
    for u in range(first, last + 1):
        for m in range((lower // u + 1) * u, upper + 1, u):
            yield m * d**2


def direct(x, width, scale):
    """Enumerate each product by its smaller factor and test squared endpoints."""
    for m in range(x - width + 1, x + 1):
        for v in range(1, isqrt(m) + 1):
            u, remainder = divmod(m, v)
            if not remainder and x < u * u <= scale * x:
                yield m, u, v


def check_window(check, x, width, scale, seen):
    label = f'x={x}, width={width}, multiplier={scale}'
    pairs = list(direct(x, width, scale))
    products = {m for m, _, _ in pairs}
    check.check(f'{label}, products', products == set(multiples(x, width, scale, 1)))
    squarefree = {m for m in products if all(m % j**2 for j in range(2, isqrt(m) + 1))}
    if len(pairs) > len(products):
        seen.add('repeated products')
    if any(u * u == scale * x for _, u, _ in pairs):
        seen.add('included upper endpoint')
    for limit in (1, 2, 3):
        bad = {m for m, u, v in pairs if gcd(u, v) > limit}
        by_scale = {
            m
            for d in range(limit + 1, isqrt(x) + 1)
            for m in multiples(x, width, scale, d)
        }
        check.check(
            f'{label}, discard above {limit}',
            bad == by_scale and not (bad & squarefree),
            str(sorted(bad ^ by_scale)[:5]),
        )
        if bad:
            seen.add('discarded products')
        accepted = set()
        for m, u, v in pairs:
            if m in bad:
                continue
            e = gcd(u, v)
            if e > 1:
                seen.add('retained common factors')
            a, b = e * u, e * v
            if m % a or m % b or lcm(a, b) != m or e > limit:
                raise ArithmeticError((label, m, u, v, a, b))
            accepted.add(scale * m)
        check.check(
            f'{label}, recovered lengths at {limit}',
            len(accepted) == len(products - bad)
            and all(scale * (x - width) < n <= scale * x for n in accepted),
        )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    seen = set()
    heights = (64, 256, 513, 1024, 2025, 4097)
    for x in heights[:3] if args.quick else heights:
        for scale in (16, 30, 48):
            for width in (x // 2, x // 7):
                check_window(check, x, width, scale, seen)
    for event in (
        'repeated products',
        'included upper endpoint',
        'discarded products',
        'retained common factors',
    ):
        check.check(event, event in seen)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
