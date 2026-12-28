"""Check post-cut lengths, support, and the two orders of lag summation.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16116_early_and_separated_products/evidence/main.py
Use --quick for smaller integer samples. Allow a few seconds.
Only Python integers and the shared evidence tools are needed.
No check estimates a limit or assumes the existence of another basin.
"""

from __future__ import annotations

from itertools import accumulate

from tools import Checker, evidence_parser


def record(y: int, t: int) -> tuple[int, int]:
    """Compute the shortcut site and odd count after t steps."""
    count = 0
    for _ in range(t):
        if y % 2:
            y = 3 * y + 1
            count += 1
        y //= 2
    return y, count


def lengths(y: int, n: int) -> list[int]:
    """Compute lift log floors at all odd counts through n."""
    result = [y.bit_length() - 1]
    for _ in range(n):
        y = 3 * y + (y & -y)
        result.append(y.bit_length() - 1)
    return result


def check_support(check: Checker, depth: int) -> None:
    """Verify residual odd dates and support on all prefixes of one octave."""
    events = set()
    for x in range(1 << depth, 2 << depth):
        left = record(x, depth)
        right = record(x + 1, depth)
        events.add(left == right)
        length_rows = []
        for y, (z, j) in ((x, left), (x + 1, right)):
            row = lengths(y, 3 * depth)
            tail = [depth + a for a in lengths(z, 3 * depth - j)]
            check.check(f'tail {x},{y}', row[j:] == tail)
            length_rows.append(row)
        if left == right:
            u, v = length_rows
            check.check(f'support {x}', u[depth:] == v[depth:])
    check.check('both outcomes', events == {True, False})


def check_windows(check: Checker, x: int, n: int) -> None:
    """Compare the exact sums with direct counts on ordered index pairs."""
    r = 2
    m = n // 2
    d = [b - a for a, b in zip(lengths(x, n), lengths(x + 1, n), strict=True)]
    v = [d[j + 1] - d[j] for j in range(n)]
    prefixes = list(accumulate(v, initial=0))
    for h in range(n + 1):
        late = sum(
            v[i] * v[j] for i in range(m, n) for j in range(m, n) if abs(i - j) >= h
        )
        if h:
            count = sum(2 * v[i] * (d[n] - d[i + h]) for i in range(m, n - h))
            check.check(f'late {x},{h}', late == count)
        for width in (1, 2, 5, n + 1):
            direct = sum(
                v[i] * v[i + lag]
                for i in range(r, n)
                for lag in range(h, min(h + width, n - i))
            )
            reverse = sum(
                v[k] * (prefixes[k - h + 1] - prefixes[max(r, k - h - width + 1)])
                for k in range(r + h, n)
            )
            check.check(f'window {x},{h},{width}', direct == reverse)


def main() -> int:
    """Run the integer comparisons in the requested mode."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    depth = 5 if args.quick else 9
    check_support(check, depth)
    for n in (8, 16, 32):
        area = sum(max(n // 2 - j, 0) for j in range(n))
        check.check(f'whole width {n}', 8 * area == n * (n + 2))
    size = 8 if args.quick else 64
    for x in range(24, 24 + size):
        for n in (31, 32):
            check_windows(check, x, n)
    print('Octave exponent, number of additional pairs', depth, size)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
