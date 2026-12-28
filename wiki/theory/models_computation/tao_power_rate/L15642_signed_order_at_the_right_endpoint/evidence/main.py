"""Check the endpoint identities and first crossings by integer iteration.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15642_signed_order_at_the_right_endpoint/evidence/main.py
Both modes take a few seconds or less. Finite dates cannot check the
asymptotic inverse-word estimates or the eventual sign on larger intervals.
"""

from collections import Counter
from functools import cache

from tools import Checker, evidence_parser


@cache
def arrivals(y, d, j):
    """From y undo one halving and every permitted odd run in turn."""
    if not d:
        return 1
    v = 2 * y - 1
    total = arrivals(v + 1, d - 1, j)
    while j and v % 3 == 0:
        j -= 1
        v = 2 * v // 3
        total += arrivals(v + 1, d - 1, j)
    return total


def row(check, p):
    """Use the scaled distance from one as the key, before shifting."""
    weights = Counter()
    paths = []
    grid = 3**p
    for x in range(1, 2**p + 1):
        z = 2**p - x
        y, v = x, z
        j = k = 0
        path = [(v, k)]
        for _ in range(p):
            j += y % 2
            k += v % 2
            y = (3 * y + 1 if y % 2 else y) // 2
            v = (3 * v - 1 if v % 2 else v) // 2
            path.append((v, k))
        check.check(f'translation {p}, {x}', j == k and y + v == 3**j)
        check.check(f'reduction {p}, {x}', not j or (y % 3 and v % 3))
        distance = grid - y * 3 ** (p - j)
        weights[distance] += 1 if x % 2 else -1
        if v >= 2:
            check.check(f'nonarrival {p}, {z}', distance**3 > 8 * grid)
            paths.append(path)
    return weights, paths


def jumps(check, weights, p):
    """Sum the full signed row before displacing any of its atoms."""
    ordinary, shifted = Counter(), Counter()
    for distance, weight in weights.items():
        step = 1
        while step < 3**p and distance % (3 * step) == 0:
            step *= 3
        ordinary[distance] -= weight
        shifted[distance - step * (weight > 0)] -= weight
    check.check(f'total at {p}', sum(ordinary.values()) == sum(shifted.values()) == 0)
    check.check(
        f'endpoint at {p}', weights[0] == -1 and weights[1] == 1 and shifted[0] == 0
    )
    margin = Counter()
    for d in range(1, p):
        j = p - d
        value = 2 * arrivals(1, d - 1, j) - arrivals(1, d, j)
        check.check(f'atom {p}, {d}', weights[3**d] == -value)
        check.check(f'sign {p}, {d}', value >= 0 and (value == 0) == (d == 2))
        margin[3**d] = value
    # A jump at a is included exactly when the distance Y is greater than a.
    for a in ordinary.keys() | shifted.keys() | margin.keys():
        if a**3 < 3**p:
            check.check(
                f'ordinary jump {p}, {a}',
                ordinary[a] == margin[a] + (a == 0) - (a == 1),
            )
            check.check(f'shifted jump {p}, {a}', shifted[a] == margin[a])
    return ordinary, shifted, margin


def crossings(check, paths, p, twice_y):
    """Evaluate nonarrivals alone on both sides of a moving threshold."""
    start = 2**p * twice_y
    signed = crossed = 0
    loss = Counter()
    for path in paths:
        z = path[0][0]
        v, j = path[-1]
        sign = 1 if z % 2 == 0 else -1
        end = 2 * v * 3 ** (p - j)
        if end >= twice_y:
            if end - 2 * 3 ** (p - j) < twice_y:
                loss[end] -= sign
            continue
        signed += sign
        if 2 * z * 3**p < start:
            continue
        crossed += 1
        for i, (v, j) in enumerate(path):
            step = 2 ** (i + 1) * 3 ** (p - j)
            gap = v * step - start
            if v % 2 and 0 <= 3 * gap < step:
                break
        else:
            check.check(f'missing crossing {p}, {z}, {twice_y}', False)
    return signed, sum(max(0, value) for value in loss.values()), crossed


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    limit = 8 if args.quick else 14
    check.check('step bound', 13**3 > 3 * 9**3 and 3**3 > 3 * 2**3)
    check.check('two exceptional factors', (3 * 16) ** 3 > 9 * (2 * 9) ** 3)
    check.check(
        'entropy comparison',
        3**12 > 2**19 and 5**10 > 2**7 * 3**10 and 15**10 < 2 * 14**10,
    )
    cases = crossed = lost = 0
    for p in range(1, limit + 1):
        weights, paths = row(check, p)
        ordinary, shifted, margin = jumps(check, weights, p)
        if p < 3:
            continue
        for delta in (-1, 0, 1):
            twice_y = 2 * 3 ** (2 * p // 3) + delta
            signed, loss, count = crossings(check, paths, p, twice_y)
            cases += 1
            crossed += count
            lost += loss

            def total(jumps):
                return sum(weight for a, weight in jumps.items() if 2 * a < twice_y)

            check.check(
                f'ordinary split {p}, {delta}',
                total(ordinary) == total(margin) + signed,
            )
            check.check(
                f'shifted split {p}, {delta}',
                total(shifted) == total(margin) + signed - loss,
            )
    print('Last date, cuts, crossings, shifted losses', limit, cases, crossed, lost)
    check.check('both effects represented', crossed > 0 and lost > 0)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
