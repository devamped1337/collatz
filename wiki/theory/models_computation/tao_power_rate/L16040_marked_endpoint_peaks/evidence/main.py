"""Test strict arrivals, changes of rank, and progressions on a cycle.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16040_marked_endpoint_peaks/evidence/main.py
Use --quick for fewer ranks, periods, and incoming lengths. Both modes
use integers, the standard library, and tools. Allow a few seconds.
No asymptotic bound or instance of escape is tested.
"""

from __future__ import annotations

from math import comb

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Apply the changed shortcut."""
    if x % 2 == 0:
        return x // 2
    return 1819 if x == 1201 else (3 * x + 1) // 2


def head(x: int) -> bool:
    """Compare the sixteenth powers up to a sufficient horizon."""
    y = x
    for t in range(1, 16 * x.bit_length() + 1):
        y = step(y)
        if y**16 << t < x**16:
            return False
    return True


def check_arrivals(check: Checker, depth: int) -> None:
    """Invert to 1201, then walk forward testing the position of the cut."""
    v = 1201
    y = v
    cycle = []
    for _ in range(41):
        cycle.append(y)
        y = step(y)
        y //= y & -y
    check.check('cycle under the change', y == v and len(set(cycle)) == 41)
    check.check('head count on the cycle', head(v) and sum(map(head, cycle)) == 8)

    active = [v]
    arrivals = set()
    for length in range(1, depth + 1):
        parents = []
        for y in active:
            parents.append(2 * y)
            if y % 3 == 2 and (2 * y - 1) // 3 != v:
                parents.append((2 * y - 1) // 3)
            if y == 1819:
                parents.append(v)
        active = [x for x in parents if x**16 > v**16 << length]
        for x in active:
            if x % 2:
                y, count = x, 0
                clean = True
                for _ in range(length):
                    if y % 2:
                        clean &= not head(y)
                        count += 1
                    y = step(y)
                check.check(
                    f'cut and size at {x}',
                    clean and y == v and x * 3**count <= v << length,
                )
                arrivals.add(x)
    check.check('incoming class', len(arrivals) == (152 if depth == 18 else 28))


def kernel(r: int, end: int) -> list[int]:
    """Index of success r, scaled by 8**end for the initial end indices."""
    return [0] * (r - 1) + [
        (comb(t, r - 1) * 7 ** (t - r + 1)) << (3 * (end - t - 1))
        for t in range(r - 1, end)
    ]


def residues(r: int, d: int) -> tuple[list[int], int]:
    """Add r independent geometric waits modulo d. Return index residues."""
    den = 8**d - 7**d
    weights = [7**k * 8 ** (d - 1 - k) for k in range(d)]
    values = [0] * (d - 1) + [1]
    for _ in range(r):
        row = [0] * d
        for i, x in enumerate(values):
            for k, w in enumerate(weights, 1):
                row[(i + k) % d] += x * w
        values = row
    return values, den**r


def check_kernels(check: Checker, j: int, periods: tuple[int, ...]) -> None:
    """Test finite differences and the mass on infinite progressions."""
    end = 16 * j
    unit = 8**end
    gap = next(k for k in range(j + 1) if (k + 1) ** 3 > j**2)
    low = kernel(j, end)
    near = kernel(j + 1, end)
    grad = [a - b for a, b in zip(low, near, strict=True)]
    check.check('index of a mode', max(low) == low[8 * (j - 1)])
    check.check('positive sum', sum(max(x, 0) for x in grad) == 8 * near[8 * j])
    for t in range(j - 1, end - 1):
        z = 8 * j - t - 1
        diff = grad[t + 1] - grad[t]
        check.check('gradient', 7 * j * grad[t] == z * low[t])
        check.check(
            'change of gradient',
            diff * (t - j + 2) * 56 * j == (z * z - 8 * z - 7 * (t + 1)) * low[t],
        )
    for k in (j + 1, j + gap):
        high = kernel(k, end)
        bound = (
            2 * (max(grad) - min(grad)) if k == j + 1 else 2 * (max(low) + max(high))
        )
        for d in periods:
            left, a = residues(j, d)
            right, b = residues(k, d)
            sums = [unit * (x * b - y * a) for x, y in zip(left, right, strict=True)]
            check.check('residue totals', sum(left) == a and sum(right) == b)
            for t in range(end):
                # Subtract all earlier indices on this residue.
                value = sums[t % d]
                check.check('one-sided progression bound', value <= bound * a * b)
                if (d, j, k, t) == (1, 64, 80, 576):
                    check.check('absolute version fails', -value > bound * a * b)
                sums[t % d] -= (low[t] - high[t]) * a * b


def main() -> int:
    """Run the incoming and kernel checks."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    depth = 12 if args.quick else 18
    ranks = (4, 64) if args.quick else (4, 16, 64)
    periods = (1, 8) if args.quick else (1, 2, 8, 13)
    print(f'Incoming lengths through {depth}, ranks {ranks}, periods {periods}.')
    check_arrivals(check, depth)
    for j in ranks:
        check_kernels(check, j, periods)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
