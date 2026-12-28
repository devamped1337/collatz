"""Check the two odd-count bounds and the formal predecessor comparison.

At the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L15558_meetings_across_one_even_step/evidence/main.py
Both modes use integer and rational arithmetic and the repository tools.
They take a few seconds or less. The ranges are finite in both modes.
"""

from __future__ import annotations

from fractions import Fraction as Q

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Take one shortcut step."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def parents(layer: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """Keep both inverse branches wherever possible and count odd departures."""
    return [(2 * x, q) for x, q in layer] + [
        ((2 * x - 1) // 3, q + 1) for x, q in layer if x % 3 == 2
    ]


def formal(
    check: Checker, runs: range, dates: range, depth: int, expected: int
) -> None:
    """Compare every formal inverse layer with an ordinary realization."""
    count = 0
    for r in runs:
        u = -1 - Q(2, 3) ** r
        m = max(depth, max(dates) + 1)
        binary = 2**m
        ternary = 3**m
        n = 1 + ternary * (
            (u.numerator - u.denominator)
            * pow(ternary * u.denominator, -1, binary)
            % binary
        )
        a = b = Q(1)
        y = n
        for j in dates:
            if y % 2 != (j != r):
                raise ArithmeticError((r, n, j, y))
            layer = [(a, b, 0)]
            ordinary = [(y, 0)]
            for ell in range(depth + 1):
                values = []
                previous = []
                for slope, offset, q in layer:
                    at_two = slope * (u - 1) + offset
                    if not (
                        at_two.denominator % 2
                        and offset > 0
                        and (slope > 1 or (slope, offset) == (1, 1))
                    ):
                        raise ArithmeticError((r, j, ell, slope, offset))
                    if slope.denominator == 1 and slope.numerator.bit_count() == 1:
                        if offset == slope - 1:
                            raise ArithmeticError(('lower', r, j, ell, slope))
                    values.append((slope * (n - 1) + offset, q))
                    previous.append((2 * slope, 2 * offset, q))
                    odd = (2 * offset - 1) / 3
                    if odd.denominator.bit_count() == 1:
                        previous.append((2 * slope / 3, odd, q + 1))
                if sorted(values) != sorted(ordinary):
                    raise ArithmeticError(('specialization', r, n, j, ell))
                count += len(layer)
                layer = previous
                ordinary = parents(ordinary)
            if j == r:
                a, b = a / 2, b / 2
            else:
                a, b = 3 * a / 2, (3 * b + 1) / 2
            y = step(y)
    print('formal visits', count)
    check.check('formal inverse layers', count == expected)


def ordinary(
    check: Checker,
    limit: int,
    depth: int,
    max_k: int,
    steps: int,
    expected: tuple[int, int, int, int],
) -> None:
    """Visit every prefix ending by the second even departure."""
    visits = smaller = multiples = lower = 0
    witnesses = set()
    for n in range(7, limit, 12):
        d = 0
        while (n - 1) % 3 ** (d + 1) == 0:
            d += 1
        y = n
        j = p = 0
        targets = {}
        while True:
            targets.setdefault(y, []).append((j, p))
            layer = [(y, 0)]
            for ell in range(depth + 1):
                visits += len(layer)
                for x, q in layer:
                    if x < n:
                        if q - p <= d:
                            raise ArithmeticError(('smaller', n, x, j, ell, p, q))
                        smaller += 1
                        multiples += x % 3 == 0
                        if (n, x, j, ell, p, q) == (31, 27, 7, 10, 6, 8):
                            witnesses.add('sharp')
                layer = parents(layer)
            if j > p and y % 2 == 0:
                break
            p += y % 2
            j += 1
            y = step(y)

        for k in range(max_k + 1):
            x = (n << k) - 1
            q = 0
            for ell in range(steps + 1):
                for j, p in targets.get(x, ()):
                    if abs(q - p) <= d:
                        raise ArithmeticError(('lower', n, k, j, ell, p, q))
                    lower += 1
                    if (n, k, j, ell, p, q) == (7, 1, 4, 0, 3, 0):
                        witnesses.add('negative')
                    if (n, k, j, ell, p, q) == (7, 2, 5, 64, 4, 40):
                        witnesses.add('positive')
                q += x % 2
                x = step(x)
    counts = (visits, smaller, multiples, lower)
    print(
        'visits, smaller visitors, multiples of three among them, lower visits', counts
    )
    check.check('ordinary inverse and forward counts', counts == expected)
    check.check('sharp smaller visit and both lower signs', len(witnesses) == 3)


def main() -> int:
    """Run the two checks on the selected ranges."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    if args.quick:
        formal(check, range(2, 5), range(8), 8, 1636)
        ordinary(check, 240, 10, 4, 64, (14377, 78, 19, 38))
    else:
        formal(check, range(2, 7), range(12), 12, 15588)
        ordinary(check, 2400, 12, 12, 96, (277100, 1070, 351, 198))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
