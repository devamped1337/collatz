"""Exact whole-progression certificates and small graph comparisons for L15338."""

from collections import Counter
from math import gcd

from tools import Checker

D = 20736
FIRST = 8
LIMIT = 18
EXCESS = 14


def covers(x, dx, y, dy, steps):
    """Certify a source in [x,3x/2) at every parameter, within steps."""
    if x <= y and 2 * y < 3 * x and dx <= dy and 2 * dy <= 3 * dx:
        return True
    if steps == 0:
        return False
    for g in range(1 if y % 3 == 2 else 2, 48, 2):
        p, rem = divmod((y << g) - 1, 3)
        dp, drem = divmod(dy << g, 3)
        if rem or drem or dp % 6 or p <= 0 or p % 2 == 0:
            raise ArithmeticError((y, dy, p, dp))
        if (p + 1) << steps > 3 ** (steps - 1) * (3 * x + 2):
            break
        if p % 3 and covers(x, dx, p, dp, steps - 1):
            return True
    return False


def census():
    stats = Counter()
    retained = Counter()
    cut = Counter()

    def inspect(x, dx, y, dy, j, h, d):
        if h > j + EXCESS or d <= -(1 << (j + EXCESS)):
            return
        stats['nodes'] += 1
        if (y << h) != 3**j * x + d or (dy << h) != 3**j * dx:
            raise ArithmeticError(('affine', x, dx, y, dy, j, h, d))
        if dy % 2:
            inspect(x + dx, 2 * dx, y + dy, 2 * dy, j, h, d)
            dx *= 2
            dy *= 2
        if y % 2 == 0:
            inspect(x, dx, y // 2, dy // 2, j, h + 1, d)
            return
        if y % 3 == 0 or dy % (2 * 3 ** (j + 1)):
            raise ArithmeticError(('unit', y, dy, j))
        if j and covers(x, dx, y, dy, j):
            cut[j] += 1
            return
        retained[j] += 1
        if d >= 0 and (9 << h) <= 128 * 3**j:
            raise ArithmeticError(('possible hole', x, dx, y, dy, j, h, d))
        if j < LIMIT:
            inspect(
                x, dx, (3 * y + 1) // 2, 3 * dy // 2, j + 1, h + 1, 3 * d + (1 << h)
            )

    x = 3171 + D * FIRST
    for s in range(1, 1 << (EXCESS - 1)):
        if s % 3:
            inspect(x, D, x - 2 * s, D, 0, 0, -2 * s)
    return (
        stats['nodes'],
        [retained[i] for i in range(LIMIT + 1)],
        [cut[i] for i in range(LIMIT + 1)],
    )


def odd_step(v: int) -> int:
    r = 3 * v + 1
    return r // (r & -r)


def tail_set(x: int, depth: int) -> set[int]:
    """Draw arrows, reusing a path only at equal or larger remaining depth."""
    table = {}
    for v in range(x | 1, (3 * x + 1) // 2, 2):
        if gcd(v, 6) == 1:
            for k in range(depth, 0, -1):
                if table.get(v, 0) >= k:
                    break
                table[v] = k
                v = odd_step(v)
    return set(table)


def covers_one(tails: set[int], v: int) -> bool:
    seen = set()
    while v in tails and v not in seen:
        if v == 1:
            return True
        seen.add(v)
        v = odd_step(v)
    return False


def check_intervals(checker: Checker, quick: bool) -> None:
    checker.check(
        'At most fourteen even steps on the short words', 128 * 3**18 < 9 * 2**33
    )
    n, retained, removed = census()
    checker.check('All 47671 progression nodes', n == 47671)
    checker.check(
        'No unaccounted lower endpoint through eighteen returns',
        retained
        == [5461, 2024, 1932, 633, 278, 216, 169, 121, 58, 33, 20, 14] + [0] * 7
        and removed
        == [0, 1820, 906, 4923, 2743, 1565, 1281, 1024, 597, 369, 244, 116, 16]
        + [0] * 6,
    )
    checker.check(
        'All twelve depth-thirteen exceptions avoid these cutoffs',
        D % 256 == 0
        and 3171 % 256 == 99
        and all(
            d % 256 == 0 and b % 256 in (6, 230)
            for b, d in (
                (31383270, 241864704),
                (68544774, 362797056),
                (55457766, 214990848),
                (61616358, 161243136),
                (112004838, 241864704),
                (153995238, 286654464),
                (82331622, 143327232),
                (127121382, 214990848),
                (192626406, 241864704),
                (159244038, 181398528),
                (198784998, 214990848),
                (303481062, 322486272),
            )
        ),
    )
    if quick:
        return
    a, b, c = (tail_set(3171 + D * i, 19) for i in (2, 3, 4))
    checker.check(
        'A path can disappear and return',
        covers_one(a, 5083)
        and 5083 not in b
        and not covers_one(b, 5083)
        and covers_one(c, 5083),
    )
    v, peak = 5083, 5083
    for _ in range(500):
        if v == 1:
            break
        v = (3 * v + 1) // 2 if v % 2 else v // 2
        peak = max(v, peak)
    checker.check('The peak from 5083', v == 1 and peak == 19304)
    checker.check(
        'A different cutoff admits a hole after two returns',
        odd_step(odd_step(100021)) == 7033
        and 128 * 7033 > 9 * 100023
        and 7033 not in tail_set(100023, 3)
        and 7033 in tail_set(100023, 4),
    )
