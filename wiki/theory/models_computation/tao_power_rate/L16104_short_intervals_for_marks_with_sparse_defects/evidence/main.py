"""Check phase groups, strict rows, and scale inequalities for L16104.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16104_short_intervals_for_marks_with_sparse_defects/evidence/main.py
from the root. Python integers and rational arithmetic with tools. Check
pair periods through 10 bits (quick 7) and strict rows through 8 steps
(quick 6) at six targets. A few seconds. No asymptotic tests.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Advance one shortcut step."""
    return (3 * x + 1 if x % 2 else x) // 2


def state(x: int, d: int) -> tuple[int, int]:
    """Return the pair used to select equal phases."""
    odd = 0
    for _ in range(d):
        odd += x % 2
        x = step(x)
    return x, odd


def pairs(check: Checker, limit: int) -> int:
    """Compare direct phase groups with the residue and gap description."""
    total = 0
    for d in range(1, limit + 1):
        period = 1 << d
        groups = defaultdict(list)
        for n in range(1, 3 * period + 1):
            y, j = state(n, d)
            groups[y, j].append(n)
            offset = (y << d) - n * 3**j
            check.check(
                f'offset {d} {n}', 0 <= offset <= period * (Fraction(3, 2) ** j - 1)
            )
        direct = {
            (x, y) for group in groups.values() for x in group for y in group if x < y
        }
        lifted = set()
        for x, y in direct:
            if x > period:
                continue
            _, j = state(x, d)
            check.check(f'gap {d} {x} {y}', y - x < 1 << (d - j))
            for a in range(0, 3 * period - y + 1, period):
                lifted.add((x + a, y + a))
        check.check(f'all lifted pairs {d}', lifted == direct)
        total += len(direct)
    return total


def rows(check: Checker, depth: int) -> tuple[int, int]:
    """Reconcile two strict enumerations and classify failed comparisons."""
    hits = defects = 0
    for y in (20, 21, 22, 25, 29, 32):
        target = y**16
        arrivals = {y: 0}
        layer = {y}
        for i in range(1, depth + 1):
            current = set()
            for v in layer:
                current.add(2 * v)
                if v % 3 == 2:
                    current.add((2 * v - 1) // 3)
            layer = {x for x in current if x**16 > target << i}
            arrivals.update(dict.fromkeys(layer, i))
        direct = {}
        for x in range(1, (y << depth) + 1):
            v = x
            strict = True
            smallest = x**16
            for i in range(depth + 1):
                tilted = v**16 << i
                if v == y:
                    if strict and (i == 0 or tilted < smallest):
                        direct[x] = i
                        end, j = state(x, i)
                        check.check(
                            f'height strip {x} {i}',
                            0 <= (end << i) - x * 3**j < 8 << i,
                        )
                    break
                smallest = min(smallest, tilted)
                strict = v > y
                if not strict:
                    break
                v = step(v)
        check.check(f'strict rows {y}', direct == arrivals)
        hits += len(direct)
        for n in range(1, (y << depth) + 1):
            delay = arrivals.get(step(n), depth)
            if n != y and n not in arrivals and delay < depth:
                defects += 1
                check.check(
                    f'failed first test {n} {y}',
                    n % 2 == 1 and n**16 <= target << (delay + 1) and 2 * n >= y,
                )
    return hits, defects


def margins(check: Checker) -> None:
    """Verify the worst-case exponent bounds in the comparison."""
    lower, upper = Fraction(1584, 1000), Fraction(1585, 1000)
    check.check('theta bracket', 2**1584 < 3**1000 < 2**1585)
    eps = Fraction(105, 1000)
    zeta = eps / 10000
    p = Fraction(55, 100) * (1 - Fraction(501, 1000) * upper)
    gap = Fraction(1, 1000) + Fraction(55, 100) * (1 - Fraction(499, 1000) * lower)
    check.check('pair exponents', p > Fraction(113, 1000) and gap < Fraction(117, 1000))
    check.check('diagonal', -p + eps + zeta + Fraction(4, 1000) < 0)
    check.check('off diagonal', -p + gap - Fraction(225, 1000) + 2 * (eps + zeta) < 0)
    check.check('defect bumps', 1001 * (eps - 3 * zeta) > 1000 * (eps + zeta))


def main() -> int:
    """Run exact checks and require both nontrivial pairs and failed inequalities."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    margins(check)
    count = pairs(check, 7 if args.quick else 10)
    hits, defects = rows(check, 6 if args.quick else 8)
    print('Pairs, strict hits, and failed comparisons', count, hits, defects)
    check.check('nonempty cases', min(count, hits, defects) > 0)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
