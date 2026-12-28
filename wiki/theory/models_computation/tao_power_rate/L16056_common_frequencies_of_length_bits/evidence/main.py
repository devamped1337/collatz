"""Check length bits, counted agreement, and circular lag two on short rows.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16056_common_frequencies_of_length_bits/evidence/main.py
Uses tools and integer polynomials. Allow a few seconds in either mode.
The sample does not test asymptotic projection or survival estimates.
"""

from __future__ import annotations

from tools import Checker, evidence_parser


def row(x: int, n: int, check: Checker) -> tuple[list[int], tuple[int, int]]:
    """Compare two lift constructions and return the shortcut record at n."""
    v = []
    y = x
    for _ in range(2 * n):
        z = 3 * y + (y & -y)
        v.append(2 + y.bit_length() - z.bit_length())
        y = z
    y = x
    odd = 0
    lift = x
    for i in range(n):
        check.check(f'lift {x},{i}', lift == y << i)
        if y % 2:
            odd += 1
            lift = 3 * lift + (lift & -lift)
            y = 3 * y + 1
        y //= 2
    check.check(f'final lift {x}', lift == y << n)
    check.check(f'bits {x}', set(v) <= {0, 1})
    return v, (y, odd)


def circular(v: list[int], check: Checker) -> None:
    """Compute the Fourier sum in the ring with X^(n/2) = -1."""
    n = len(v)
    half = n // 2
    support = [(i, x) for i, x in enumerate(v) if x]
    total = [0] * half
    for k in range(n):
        for i, x in support:
            for j, y in support:
                r = (k * (j - i + 2)) % n
                total[r % half] += x * y if r < half else -x * y
    direct = sum(x * v[(i + 2) % n] for i, x in enumerate(v))
    check.check('lag two from full transform', total == [n * direct] + [0] * (half - 1))


def main() -> int:
    """Exercise both equal and unequal records on neighboring starts."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    limit = 64 if args.quick else 512
    sizes = (8, 16) if args.quick else (8, 16, 32)
    for n in sizes:
        a, first = row(1, n, check)
        equal = 0
        live = 0
        for x in range(1, limit + 1):
            b, second = row(x + 1, n, check)
            v = [p - q for p, q in zip(a, b, strict=True)]
            if first == second:
                equal += 1
                check.check(f'common tail {x},{n}', not any(v[n:]))
            if any(v[:n]):
                live += 1
            circular(v[:n], check)
            a, first = b, second
        check.check(f'both outcomes {n}', 0 < equal < limit and live > 0)
        print('Length, pairs, equal records, nonzero contrasts', n, limit, equal, live)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
