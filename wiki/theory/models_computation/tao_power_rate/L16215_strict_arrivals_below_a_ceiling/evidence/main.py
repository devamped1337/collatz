"""Check first visits between two exponential bounds by forward and inverse paths.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16215_strict_arrivals_below_a_ceiling/evidence/main.py
Allow one second. All inequalities on heights use sixteenth powers.
"""

from __future__ import annotations

from tools import Checker, collatz_t, evidence_parser


def arrivals(y: int, h: int, n: int) -> set[int]:
    """Work backward from y using the lower bound, then impose the upper one."""
    paths = [(y,)]
    for b in range(1, h + 1):
        longer = []
        for path in paths:
            last = path[-1]
            parents = [2 * last]
            if last % 3 == 2:
                parents.append((2 * last - 1) // 3)
            for v in parents:
                if v**16 > y**16 << b:
                    longer.append((*path, v))
        paths = longer
    result = set()
    for path in paths:
        x = path[-1]
        if x % 4 != 1 or x % 3 == 0 or sum(v % 2 for v in path[1:]) != n:
            continue
        if not (4 * y - 1) << h < 4 * 3**n * x < (4 * y) << h:
            continue
        if all(v**16 << (h - j) < x**16 for j, v in enumerate(path[:-2])):
            result.add(x)
    return result


def forward(y: int, h: int, n: int) -> set[int]:
    """Enumerate every start in the offset interval and follow its forward path."""
    result = set()
    lo = ((4 * y - 1) << h) // (4 * 3**n) + 1
    hi = ((y << h) - 1) // 3**n
    for x in range(lo, hi + 1):
        if x % 4 != 1 or not x % 3:
            continue
        v, count = x, 0
        for t in range(h):
            if v**16 <= y**16 << (h - t):
                break
            count += v % 2
            v = collatz_t(v)
            if t >= 1 and v**16 << (t + 1) >= x**16:
                break
        else:
            if v == y and count == n:
                result.add(x)
    return result


def main() -> int:
    """Compare visit sets at fixed targets, dates, and counts."""
    evidence_parser(__doc__ or 'Check visits.', quick=False).parse_args()
    checker = Checker()
    for y in (1, 2, 5, 7, 11, 13):
        hits = 0
        equal = True
        for n in range(1, 10):
            for h in range(2 * n, 2 * n + 5):
                actual = arrivals(y, h, n)
                hits += len(actual)
                equal &= actual == forward(y, h, n)
        checker.check(f'Two-sided visits to {y} ({hits} paths)', equal and hits > 0)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
