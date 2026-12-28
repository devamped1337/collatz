"""Check the integer coverage and omission calculations in L15336.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15336_sharp_band_coverage_in_eighteen_returns/evidence/main.py

Both modes use only exact integer and fraction arithmetic, the standard
library and the repository checker. They enumerate bounded inverse paths,
check the affine order of endpoints and verify the claimed progression
counts, margins and exceptional band. Expect a few CPU seconds. The proof
explains why this finite test covers all the stated cutoffs and depths.
"""

from collections import defaultdict
from fractions import Fraction
from math import gcd, lcm

from tools import Checker, evidence_parser


def need(condition, *details):
    if not condition:
        raise ArithmeticError(details)


def ancestors(y, k, budget):
    """All k-return ancestors with at most budget binary steps."""
    if not k:
        yield y, 0
        return
    g = 1 + (y % 3 == 1)
    x = ((y << g) - 1) // 3
    while g + k - 1 <= budget:
        if x % 3:
            for source, h in ancestors(x, k - 1, budget - g):
                yield source, h + g
        x = 4 * x + 1
        g += 2


def intervals(y, k, p, cap):
    """Represent cutoffs at y+p*q by (increment, initial value)."""
    for x, h in ancestors(y, k, 2 * k + cap):
        z = x
        steps = 0
        for _ in range(k):
            z = 3 * z + 1
            while not z % 2:
                steps += 1
                z //= 2
        need(z == y and h == steps and gcd(x, 6) == 1, x, y, k)
        increment, rem = divmod(p << h, 3**k)
        need(not rem and increment % 6 == 0)
        yield ((2 * increment // 3, 2 * x // 3 + 1), (increment, x + 1))


def sweep(holes, sources):
    events = defaultdict(int)
    for left, right in holes:
        events[left] += 1
        events[right] -= 1
    for left, right in sources:
        events[left] -= 1
        events[right] += 1
    out = []
    level = 0
    previous = None
    for current in sorted(events):
        if previous:
            need(previous[1] <= current[1], previous, current)
        new = level + events[current]
        need(new <= 1)
        if level < 1 and new == 1:
            left = current
        if level == 1 and new < 1:
            out.append((left, current))
        previous = current
        level = new
    need(level == 0)
    return out


def lift(line, i):
    a, b = line
    return 3 * a, b + i * a


def census():
    p = 18
    live = {}
    for y in range(1, 29 + p):
        if gcd(y, 6) == 1:
            m = 0 if y < 29 else p
            live[y] = [
                ((128 * m // 9, (128 * y - 5) // 9 + 1), (1024 * m, 1024 * y + 1))
            ]
    for k in range(1, 19):
        missing = {}
        for y, holes in live.items():
            m = 0 if y < 29 else p
            residual = sweep(holes, intervals(y, k, m, 10 if k <= 10 else 5))
            if residual:
                missing[y] = residual
        if k == 10:
            for y, gaps in missing.items():
                m = 0 if y < 29 else p
                need(all(t <= 40 * m and d <= 40 * y for _, (t, d) in gaps))
        if k >= 12:
            need(all(29 <= y < p and len(gaps) == 1 for y, gaps in missing.items()))
            yield k, p, {y: gaps[0] for y, gaps in missing.items()}
        live = {
            y + i * p: [(lift(l, i), lift(r, i)) for l, r in gaps]
            for y, gaps in missing.items()
            for i in range(1 if y < 29 else 3)
        }
        p *= 3


# Each row gives y0, X0, increment in X, then the allowed q modulo
# 3, 9, 27, 81 at depths 14, 15, 16, 17. Depth 13 allows all q >= 0.
BASE = (
    (1241233, 31383270, 241864704, (), (), (), ()),
    (1807333, 68544774, 362797056, (), (), (), ()),
    (2467573, 55457766, 214990848, (), (), (), ()),
    (3655463, 61616358, 161243136, (0, 1, 2), (5,), (), ()),
    (4429879, 112004838, 241864704, (2,), (), (), ()),
    (5138971, 153995238, 286654464, (0, 1, 2), (3,), (3, 12, 21), (21,)),
    (5494973, 82331622, 143327232, (0, 1, 2), (2,), (2, 11, 20), (2,)),
    (5656219, 127121382, 214990848, (0,), (0, 3, 6), (18,), ()),
    (7618525, 192626406, 241864704, (), (), (), ()),
    (8397635, 159244038, 181398528, (), (), (), ()),
    (8844865, 198784998, 214990848, (), (), (), ()),
    (9002185, 303481062, 322486272, (0, 1, 2), (4,), (), ()),
)
# k: (slope numerator in X/y, denominator, margin, cells, cutoff residues)
TARGETS = {
    12: (1024, 27, 40, 24, None),
    13: (1024, 27, 40, 12, 3789),
    14: (8192, 243, 968, 14, 1581),
    15: (8192, 243, 968, 7, 261),
    16: (65536, 2187, 13576, 7, 93),
    17: (65536, 2187, 13576, 2, 9),
}
PERIOD = 23219011584


def compare(k, p, missing):
    if k == 18:
        need(not missing)
        print('18  No remaining cutoffs')
        return set()
    a, b, c, count, total = TARGETS[k]
    need(len(missing) == count)
    need(a * 9 >= 128 * b and 9 * (a - c) >= (128 - 5) * b)
    # The endpoints are half-open. Test the last missing X, not the endpoint.
    extremal = []
    for y, ((s, u), (t, v)) in missing.items():
        need(0 < u < v and 0 < s <= t)
        need(a * p >= b * t and a * y - b * (v - 1) >= c)
        if a * p == b * t and a * y - b * (v - 1) == c:
            extremal.append(y)
    need(extremal)
    if k == 12:
        rate = sum(
            Fraction(1, s) - Fraction(1, t) for (s, _), (t, _) in missing.values()
        )
        need(rate == Fraction(6487, 990677827584))
        need(sum(s < t for (s, _), (t, _) in missing.values()) == 6)
        need(all(s != t or v - u == 3 for (s, u), (t, v) in missing.values()))
        y = 1214035
        (s, u), (t, v) = missing[y]
        need(s <= 29 * p and t >= 31 * p and u <= 29 * y and v > 31 * y)
        print(k, 'linear rate', rate, 'margin witnesses', sorted(extremal))
        return None
    f = 3 ** (k - 13)
    need(p == 9565938 * f)
    expected = {}
    for y, x, d, *classes in BASE:
        for q in (0,) if k == 13 else classes[k - 14]:
            expected[y + 9565938 * q] = ((f * d, x + d * q), (f * d, x + d * q + 3))
    need(missing == expected, k, missing)
    residues = set()
    need(lcm(*(s for (s, _), _ in missing.values())) == PERIOD)
    for y, ((s, u), (t, v)) in missing.items():
        need(0 < u and v <= s and 9 * u >= 128 * y and 9 * s >= 128 * p)
        need(t == s and v - u == 3)
        for x in range(u, v):
            for r in range(x, PERIOD, s):
                need(r not in residues, k, r)
                residues.add(r)
    need(len(residues) == total)
    print(
        k,
        'residues',
        total,
        'density',
        Fraction(total, PERIOD),
        'margin witnesses',
        sorted(extremal),
    )
    return residues


def boundary():
    p = 2 * 3**19
    y, x = 223, 3171
    dx = 128 * p // 9
    need(9 * x == 128 * y - 5 and 9 * dx == 128 * p and y < x < 40 * y)
    for k in range(1, 19):
        for u, h in ancestors(y, k, 2 * k + 5):
            du, rem = divmod(p << h, 3**k)
            need(rem == 0 and du % 6 == 0)
            need((u < x and du <= dx) or (2 * u >= 3 * x and 2 * du >= 3 * dx), k, u, h)
    counts = []
    for u in range(x, (3 * x + 1) // 2):
        if gcd(u, 6) == 1:
            z = u
            for n in range(79):
                need(z != 223)
                if z == 1:
                    counts.append(n)
                    break
                z = 3 * z + 1
                while not z % 2:
                    z //= 2
            need(z == 1)
    return counts


def depth17(missing):
    """Recover the simple two-row description at depth seventeen."""
    result = {}
    for r, a in ((206023669, 65536), (24626849, 32768)):
        start, rem = divmod(a * r - 17950, 2187)
        stride, extra = divmod(a * 2 * 3**18, 2187)
        need(rem == extra == 0)
        result[r] = ((stride, start), (stride, start + 3))
    return result == missing


def main():
    evidence_parser('Check odd returns from the band of units.').parse_args()
    checker = Checker()
    previous = None
    lower = {14: 2208, 15: 1320, 16: 168, 17: 84, 18: 9}
    seen = []
    for k, p, missing in census():
        current = compare(k, p, missing)
        seen.append(k)
        if k == 12:
            checker.check(
                'Depth 12 has six growing intervals and eighteen fixed widths',
                len(missing) == 24,
            )
        elif k <= 17:
            checker.check(
                f'Depth {k} has the specified disjoint cutoff classes',
                len(current) == TARGETS[k][4],
            )
        if k == 17:
            checker.check(
                'Two explicit families require the eighteenth return', depth17(missing)
            )
        if previous is not None:
            checker.check(
                f'Exact number of classes requiring return {k}',
                current < previous and len(previous - current) == lower[k],
            )
        previous = current
    checker.check(
        'All required depths checked and no misses at depth 18',
        seen == list(range(12, 19)) and previous == set(),
    )
    value = 546029461
    for _ in range(18):
        value = 3 * value + 1
        value //= value & -value
    checker.check(
        'Individual sources at the two cutoffs',
        368986086 <= 546029461
        and 2 * 546029461 < 3 * 368986086
        and gcd(546029461, 6) == 1
        and value == 24626849
        and 3172 <= 4757
        and 2 * 4757 < 3 * 3172
        and gcd(4757, 6) == 1
        and 3 * 4757 + 1 == 64 * 223,
    )
    counts = boundary()
    checker.check(
        'The entire band at 3171 reaches 1 without visiting 223',
        len(counts) == 528 and max(counts) == 78,
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
