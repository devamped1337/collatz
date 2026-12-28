"""Check direct visits, lifted progressions, and delayed classes for L16103.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16103_first_visits_across_the_square_root_threshold/evidence/main.py
from the root. Check positive starts through y times 2^11 (quick 2^8)
for four targets and a signed lift on nine classes for 1,024 consecutive
parameters (quick 256). A few seconds with Python integers and tools.
"""

from __future__ import annotations

from tools import Checker, evidence_parser


def state(x: int, length: int) -> tuple[int, int]:
    """Return the shortcut state and odd count for signed inputs."""
    k = 0
    for _ in range(length):
        k += x % 2
        x = (3 * x + 1 if x % 2 else x) // 2
    return x, k


def inverse(y: int, length: int) -> dict[int, tuple[int, bool, bool]]:
    """Build a row backwards with first and strict flags."""
    current = {y: (0, True, True)}
    for b in range(1, length + 1):
        row = {}
        for v, (k, first, strict) in current.items():
            for x in (2 * v, (2 * v - 1) // 3) if v % 3 == 2 else (2 * v,):
                row[x] = (k + x % 2, first and x != y, strict and x**16 > y**16 << b)
        current = row
    return current


def visits(check: Checker, depth: int) -> tuple[int, int, int]:
    """Compare rows to forward iteration and check prefix and period identities."""
    hits = firsts = stricts = 0
    for y in (1, 4, 5, 7):
        direct = {}
        for x in range(1, (y << depth) + 1):
            v, k = state(x, depth)
            if v != y:
                continue
            path = [state(x, i)[0] for i in range(depth)]
            first = y not in path
            strict = all(site**16 > y**16 << (depth - i) for i, site in enumerate(path))
            direct[x] = k, first, strict
            hits += 1
            firsts += first
            stricts += strict
            offset = (y << depth) - 3**k * x
            if strict:
                check.check(f'strict {y} {x}', first and 0 <= offset < 8 << depth)
            for j, q in ((0, 5), (3, 9), (4, 35)):
                z, i = state(x, j)
                check.check(
                    f'lift {y} {x} {j}',
                    state(x + (q << j), j) == (z + 3**i * q, i),
                )
                tail = (y << (depth - j)) - 3 ** (k - i) * z
                head = (z << j) - 3**i * x
                check.check(
                    f'offset {y} {x} {j}', offset == (tail << j) + 3 ** (k - i) * head
                )
        check.check(f'inverse row {y}', direct == inverse(y, depth))
        if y == 1:
            earlier = inverse(y, depth - 2)
            check.check(
                'period subtraction',
                {x: k - 1 for x, (k, first, _) in direct.items() if not first}
                == {x: k for x, (k, _, _) in earlier.items()},
            )
    return hits, firsts, stricts


def delayed(check: Checker, size: int) -> tuple[int, int]:
    """Test a constructed modulus, retaining the sign throughout both lifts."""
    n, a, b, t = 16, 6, 14, 20
    power = 3**a
    m = 5 * power + pow(2, -t, power)
    if m % 2 == 0:
        m += power
    q, remainder = divmod((m << t) - 1, power)
    check.check('odd modulus', q % 2 == 1 and remainder == 0 and q > 3 << t)
    admissible = negative = 0
    for v in (0, 1, 2):
        for w in (0, 1, 4):
            for z in range((1 << n) + 1, (1 << n) + size + 1):
                x = q * z + (v << t) + w
                y, i = state(x, b)
                if i < a:
                    continue
                admissible += 1
                signed = y - ((m * 3 ** (i - a) * z + 3**i * v) << (t - b))
                offset = (y << b) - 3**i * x
                check.check(
                    f'first lift {x}',
                    signed << b == offset - 3 ** (i - a) * (z - power * w),
                )
                if signed >= 0:
                    continue
                negative += 1
                end, j = state(x, t)
                residual, extra = state(signed, t - b)
                check.check(f'signed path {x}', residual < 0 and extra + i == j)
                check.check(
                    f'second lift {x}',
                    end == m * 3 ** (j - a) * z + 3**j * v + residual,
                )
                check.check(f'size {x}', -residual << t <= 3 ** (j - a) * z)
    return admissible, negative


def main() -> int:
    """Run the finite comparisons, requiring both selected and excluded starts."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    hits, firsts, stricts = visits(check, 8 if args.quick else 11)
    size = 256 if args.quick else 1024
    admissible, negative = delayed(check, size)
    print('Visits, first, strict', hits, firsts, stricts)
    print('First lifts, negative remainders', admissible, negative)
    check.check('strict and repeated visits', 0 < stricts <= firsts < hits)
    check.check('delay cases', 0 < negative < admissible < 9 * size)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
