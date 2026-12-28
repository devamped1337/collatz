"""Test displayed denominators, tied paths and two arithmetic identities.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15794_joint_first_integers_on_ternary_grids/evidence/main.py
at repository root. Allow several seconds for exact fractions and integers
through depth seven, five with --quick. No asymptotic bound is tested.
"""

from fractions import Fraction
from itertools import combinations

from tools import Checker, evidence_parser


def path(x: Fraction) -> list[tuple[Fraction, int]]:
    """Stop at the first integer, retaining even sites."""
    j = 0
    states = [(x, j)]
    while x.denominator > 1:
        if x.numerator % 2:
            x = 3 * x + 1
            j += 1
        x /= 2
        states.append((x, j))
    return states


def grids(checker: Checker, depth: int) -> None:
    """Compare reduced paths with identities on a shared base."""
    starts = even = cuts = ties = runs = 0
    rows = [(-2, -7), (0, 0), (1, 9), (3, 0)]
    for d in range(1, depth + 1):
        q = 3**d
        for a in range(q):
            paths = []
            for u, b in rows:
                x = Fraction((pow(2, -u, q) * (a + b)) % q or q, q)
                states = path(x)
                w, count = states[-1]
                if x.denominator != 3**count or (count and w % 3 == 2):
                    raise ArithmeticError((x, states))
                starts += 1
                even += w % 2 == 0
                cuts += count
                paths.append((u, b, states))
                for t, (y, j) in enumerate(states):
                    r = 3 ** (d - j)
                    if r * y % r != pow(2, -u - t, r) * (a + b) % r:
                        raise ArithmeticError((d, a, u, b, t, y))
            for left, right in combinations(paths, 2):
                u, b, first = left
                v, c, second = right
                last = None
                for t in range(v, min(u + len(first), v + len(second))):
                    x, i = first[t - u]
                    y, j = second[t - v]
                    if i != j:
                        last = None
                        continue
                    record = (x - y) * 2**t / 3**i
                    if ((record - Fraction(b - c, q)) * 3**i).denominator != 1:
                        raise ArithmeticError((d, a, t, record))
                    ties += 1
                    if last is not None:
                        if last != record:
                            raise ArithmeticError((last, record))
                        runs += 1
                    last = record
    checker.check('all starts', starts == len(rows) * (3 ** (depth + 1) - 3) // 2)
    checker.check('even first integers', 0 < even < starts)
    checker.check('odd departures', cuts > starts)
    checker.check('constant records', 0 < runs < ties)
    print(f'{starts=}, {even=}, {cuts=}, {ties=}, {runs=}')


def arithmetic(checker: Checker, depth: int) -> None:
    """Check Hankel divisibility and the grouped frequency recurrence."""
    tables = nonsingular = phases = 0
    for m in range(1, depth + 1):
        q = 3**m
        for b in range(1, q):
            if b % 3 == 0:
                continue
            a, c, e, g, h = (
                (b * pow(2, m * i, q) + q // 2) % q - q // 2 for i in range(5)
            )
            det = a * (e * h - g * g) - c * (c * h - g * e) + e * (c * g - e * e)
            if det % (q * q):
                raise ArithmeticError((m, b, det))
            nonsingular += det != 0
            tables += 1
        for s in range(-q, q + 1):
            words = [round(Fraction(s * 3**i, 4**i)) for i in range(m, -1, -1)]
            total = 4**m * words[0]
            for i in range(m):
                digit = 3 * words[i + 1] - 4 * words[i]
                if abs(digit) > 3:
                    raise ArithmeticError((m, s, digit))
                total += 4 ** (m - 1 - i) * 3**i * digit
            if total != q * words[-1]:
                raise ArithmeticError((m, s, total))
            phases += 1
    checker.check('ternary tables', tables == 3**depth - 1)
    checker.check('nonzero determinants', 0 < nonsingular < tables)
    checker.check('signed frequencies', phases == 3 ** (depth + 1) - 3 + depth)
    print(f'{tables=}, {nonsingular=}, {phases=}')


def main() -> int:
    """Test every depth through the requested cutoff."""
    depth = 5 if evidence_parser(__doc__).parse_args().quick else 7
    checker = Checker()
    grids(checker, depth)
    arithmetic(checker, depth)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
