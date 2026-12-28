"""Check prefix costs, signed masses, reflection and binary recovery.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15796_hausdorff_measure_of_a_split/evidence/main.py
from the repository root. Allow a few seconds with Python and tools.
Use --quick for shorter horizons. The tests use integer counts only.
They do not prove an asymptotic gauge or a conull assertion.
"""

from __future__ import annotations

from math import comb, isqrt

from tools import Checker, evidence_parser


def step(site: int) -> int:
    """Apply T to a site represented by nine times its value."""
    return (3 * site + 9) // 2 if site & 1 else site // 2


def stopping(checker: Checker, depth: int) -> None:
    """Compare sums on the leaves and first high-gap cylinders."""
    size = 1 << depth
    for a, z in ((0, 9), (0, -27), (-2, 5), (1, 0), (2, -7)):
        # Track x and 3^a x + z/9. Stop at the first test passed.
        stops: dict[tuple[int, int], int] = {}
        remaining: list[int] = []
        sums = [0] * size
        for x in range(size):
            u, v, gap = 9 * x, 3 ** (a + 2) * x + z, a
            stopped = False
            for t in range(1, depth + 1):
                gap += (v & 1) - (u & 1)
                u, v = step(u), step(v)
                if not stopped and t >= 4 and gap**2 >= t:
                    key = (t, x % (1 << t))
                    if stops.setdefault(key, gap) != gap:
                        raise ArithmeticError((a, z, key, gap))
                    stopped = True
            sums[x] = gap
            if not stopped and (u != v or gap):
                remaining.append(x)
        leaves = set(remaining)
        cost = 0
        for (t, w), gap in stops.items():
            stride = 1 << t
            lifts = range(w, size, stride)
            if not leaves.isdisjoint(lifts) or sum(sums[w::stride]) != len(lifts) * gap:
                raise ArithmeticError((a, z, t, w, gap))
            leaves.update(lifts)
            cost += len(lifts) * (isqrt(t - 1) + 1)
        checker.check(
            f'disjoint cover and terminal masses for {(a, z)}',
            bool(stops)
            and all(x in leaves or not gap for x, gap in enumerate(sums))
            and 0 < cost <= sum(map(abs, sums))
            and sum(sums) == a * size,
        )


def paths(n: int, shift: int) -> int:
    """Unrestricted walks ending at shift."""
    if abs(shift) > n or (n + shift) % 2:
        return 0
    return comb(n, (n + shift) // 2)


def reflection(checker: Checker, horizon: int) -> None:
    """Propagate killed walks and compare exact differences and ratios."""
    for g in range(1, 9):
        row = [0] * (horizon + g + 2)
        row[g] = 1
        ratios = 0
        for n in range(1, horizon + 1):
            row = [0] + [row[y - 1] + row[y + 1] for y in range(1, len(row) - 1)] + [0]
            for y in range(1, g + n + 1):
                direct = paths(n, y - g)
                mirror = paths(n, y + g)
                if row[y] != direct - mirror:
                    raise ArithmeticError((n, g, y))
                if y >= g and mirror:
                    lhs, rhs = direct, mirror
                    for i in range(1, g + 1):
                        lhs *= n - y + g - 2 * i + 2
                        rhs *= n + y - g + 2 * i
                    if lhs != rhs:
                        raise ArithmeticError((n, g, y, lhs, rhs))
                    ratios += 1
        checker.check(f'reflection at gap {g}', ratios > 0)


def recovery(checker: Checker, depth: int) -> None:
    """Check F witnesses and even preimages of the two branch maps."""
    for a in (-2, -1, 0, 1, 2):
        switches = 0
        for z in (-8, 1, 9):
            for x in range(1 << depth):
                v, i = divmod(x, 2)
                m = 3 ** (a + 2)
                u = m * x + z
                # F has degree one, so matching adjusted counts needs u odd.
                w = 3 * u + 9
                merged = step(u) == step(w) and (u & 1) == 1 + (w & 1)
                if not merged:
                    if (z & 1) != i:
                        raise ArithmeticError((a, z, x, u, w))
                    switches += 1
                lift = m * x + 2 * z - m * i
                if (lift & 1) or step(lift) != m * v + z:
                    raise ArithmeticError((a, z, x, lift))
        checker.check(
            f'binary recovery at degree {a}', switches == 3 * (1 << (depth - 1))
        )


def main() -> int:
    """Run all three families with deterministic ranges."""
    quick = evidence_parser(__doc__).parse_args().quick
    depth = 8 if quick else 12
    checker = Checker()
    stopping(checker, depth)
    reflection(checker, 20 if quick else 72)
    recovery(checker, depth)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
