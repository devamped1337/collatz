"""Check the selected parent reversal and the disjoint refined intervals.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16047_refining_a_neighboring_disagreement/evidence/main.py
Use exact integers and tools. Test inverse paths through k=4 (quick 3)
and grid depths through 11 (quick 8). Allow a few seconds. These finite
checks do not test the arithmetic input or the asymptotic estimates.
"""

from __future__ import annotations

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Take one shortcut step."""
    return (3 * x + 1 if x % 2 else x) // 2


def record(x: int, length: int) -> tuple[int, int]:
    """Return odd count and final site."""
    count = 0
    for _ in range(length):
        count += x % 2
        x = step(x)
    return count, x


def reversal(check: Checker) -> int:
    """Test the prescribed branch on a complete period of lower sites."""
    route = []
    for x in range(64, 128):
        lower, upper = x, 3 * x + 1
        gap = 1
        states = []
        for e in (0, 1, 1, 0, 1, 1):
            if lower % 2 != e:
                break
            gap += upper % 2 - lower % 2
            lower, upper = step(lower), step(upper)
            if gap >= 0:
                states.append((gap, upper - 3**gap * lower))
            else:
                states.append((gap, lower - 3 ** (-gap) * upper))
        else:
            route.append(x)
            check.check(
                'signed gaps and ordered intercepts',
                states == [(2, 2), (2, -1), (1, -2), (1, -1), (0, -1), (-1, 2)],
            )
    check.check('one branch per period', len(route) == 1)
    return len(route)


def offsets(k: int, t: int) -> list[int]:
    """Make the inverse choices and pad with leading even steps."""
    paths = [(3**k - 2**k, t)]
    for _ in range(k):
        paths = [
            (((y << r) - 1) // 3, remaining - r)
            for y, remaining in paths
            for r in range(1, 6 * (t // (6 * k)) + 1)
            if (y << r) % 9 in (4, 7)
        ]
    return sorted(y << remaining for y, remaining in paths)


def intervals(k: int, t: int, check: Checker) -> int:
    """Verify distinct intervals, the parent relation and the added row."""
    points = offsets(k, t)
    check.check(f'multiplicity {k} {t}', len(points) == (2 * (t // (6 * k))) ** k)
    d = 2 * t
    previous = -1
    for i in points:
        left = i << t
        right = left + (1 << t) - 1
        h, c = record(right, d)
        check.check(
            f'interval {k} {t} {i}',
            previous < left < right < 1 << d
            and record(i, t) == (k, 3**k - 2**k)
            and t <= h <= d
            and 0 <= c < 2 * 3**h,
        )
        previous = right
        for w in (4, 7):
            n = (w << k) - 1
            parent = record(n, k)[1]
            check.check(
                f'rows {k} {t} {i} {w}',
                record((n << d) + left, d) == (k, parent << k)
                and record((n << d) + right, d) == (h, 3**h * n + c),
            )
    return len(points)


def grid(top: int, check: Checker) -> int:
    """Compare the finite machine with direct parity counts at every offset."""
    total = 0
    for d in range(top + 1):
        words = []
        for i in range(1 << d):
            j = c = 0
            for bit in range(d):
                w = 3**j * ((i >> bit) % 2) + c
                j += w % 2
                c = step(w)
            words.append((j, c))
        actual = [record(i, d) for i in range(1 << d)]
        check.check(
            f'grid {d}',
            actual == words and all(0 <= c < 2 * 3**j for j, c in words),
        )
        total += len(actual)
    return total


def main() -> int:
    """Run the finite checks."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    end, top = (3, 8) if args.quick else (4, 11)
    print('Selected lower sites in one period', reversal(check))
    total = sum(
        intervals(k, t, check)
        for k in range(1, end + 1)
        for t in (12 * k + 1, 18 * k + 2)
    )
    print('Disjoint intervals over all experiments', total)
    print('Grid words checked', grid(top, check))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
