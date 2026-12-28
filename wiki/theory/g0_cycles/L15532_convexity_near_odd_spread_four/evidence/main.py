"""Sign cases and the difference decoder for L15532.

Run from the repository root with
uv run --no-sync python \
    wiki/theory/g0_cycles/L15532_convexity_near_odd_spread_four/evidence/main.py

Use the repository tools and exact integer and rational arithmetic.
Both modes take a few seconds or less. The local column tests use seven
steps, four with --quick. No nontrivial positive integer cycle is known,
so these tests cover proof steps and no instance of the asymptotic claim.
"""

from fractions import Fraction as Q
from itertools import combinations, pairwise, product

from tools import Checker, evidence_parser


def signs(check):
    """Test the last two negative values and ordinary zeros."""
    for wrap in (False, True):
        marks = ((2, 4), (2, 4, 8), (2, 4, 8)) if wrap else ((1, 2, 4),) * 3
        divisor = 4 if wrap else 2
        cases = 0
        for a, b, c in product(*marks):
            forcing = a - 2 * b + c
            for d in (-2, -1):
                numerator = 3 * d + forcing
                if (d - forcing) % 2 or numerator % divisor:
                    continue
                cases += 1
                if numerator > 0:
                    raise ArithmeticError((wrap, a, b, c, d))
        check.check(f'negative differences, wrap={wrap}', cases == (9 if wrap else 27))

    zeros = 0
    for x, y, z in product((2, 4, 6), repeat=3):
        if (x - 2 * y + z) % 8:
            continue
        zeros += 1
        a, b, c = (u & -u for u in (x, y, z))
        if a - 2 * b + c > 0:
            raise ArithmeticError((x, y, z))
    check.check('ordinary zero residues modulo eight', zeros == 7)
    predecessors = [
        (a, b, c) for a, b, c in product((2, 4), repeat=3) if (a - 2 * b + c) % 3 == 0
    ]
    check.check(
        'ordinary predecessors of a zero', predecessors == [(2, 2, 2), (4, 4, 4)]
    )


def columns(check, quick):
    """Recover the initial difference on short integral paths."""
    length = 4 if quick else 7
    paths = pairs = records = 0
    for steps in product((1, 2), repeat=length):
        if any(a == b == 1 for a, b in pairwise(steps)):
            continue
        paths += 1
        rows = []
        for start in range(2, (1 << sum(steps)) + 1, 2):
            x = start
            word = []
            for f in steps:
                a = x & -x
                if a not in (2, 4):
                    break
                word.append(a)
                x, remainder = divmod(3 * x + a, 1 << f)
                if remainder:
                    raise ArithmeticError((start, steps))
            else:
                rows.append((start, word))

        seen = {}
        for (x, a), (y, b) in combinations(rows, 2):
            pairs += 1
            key = tuple(v - u for u, v in zip(a, b, strict=True))
            if seen.setdefault(key, y - x) != y - x:
                raise ArithmeticError((steps, x, y, key))
        records += len(seen)
    expected = (8, 193, 152) if quick else (34, 41888, 19800)
    check.check(
        'paths, column pairs and difference records',
        (paths, pairs, records) == expected,
    )


def logs(x):
    """Enclose ln(x) for x equal to two or three."""
    t = Q(x - 1, x + 1)
    lower = 2 * sum(t**i / i for i in range(1, 32, 2))
    return lower, lower + 2 * t**33 / (33 * (1 - t * t))


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    signs(check)
    columns(check, args.quick)

    l2, u2 = logs(2)
    l3, u3 = logs(3)
    lo, hi = l3 / u2, u3 / l2
    lower = (2 - hi) * 5 * lo / 3 + (2 * lo - 3) * 3 / 2
    upper = (2 - lo) * 5 * hi / 3 + (2 * hi - 3) * 3 / 2
    check.check(
        'height exponent',
        Q(3, 2) < lo < hi < 2
        and Q('2.172958') < 1 + lo / upper < 1 + hi / lower < Q('2.172959'),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
