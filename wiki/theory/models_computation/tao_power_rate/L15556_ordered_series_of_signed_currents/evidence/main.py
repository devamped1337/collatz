"""Check strict edge loads and the residue transitions of sparse inverse paths.

Run from the repository root with uv run --no-sync python and this file.
The default takes a few seconds or less, with a smaller cutoff and fewer
moduli under --quick. All checks use integers or rationals. No limit is tested.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from math import gcd, lcm

from tools import Checker, evidence_parser


def step(x, sign=1):
    return (3 * x + sign) // 2 if x % 2 else x // 2


def strict_counts(limit):
    """Count every new strict minimum, including the start itself."""
    counts = Counter()
    for x in range(1, limit + 1):
        best = x**16 + 1
        y = x
        i = 0
        while 1 << i < best:
            value = y**16 << i
            if value < best:
                best = value
                counts[y] += 1
            y = step(y)
            i += 1
    return counts


def strict_path(x, z):
    """Read the departure sites to z, testing strictness back from arrival."""
    path = []
    y = x
    while y != z:
        if y < z or x**16 <= z**16 << (len(path) + 1):
            return None
        path.append(y)
        y = step(y)
    if any(v**16 <= z**16 << i for i, v in enumerate(reversed(path), 1)):
        return None
    return path


def check_root(z, limit, counts, check):
    loads = Counter()
    starts = set()
    for x in range(1, limit + 1):
        path = strict_path(x, z)
        if path is not None:
            starts.add(x)
            loads.update(path)
    check.check(f'root {z} strict visitor count', len(starts) == counts[z])
    divergence = loads.copy()
    for x, mass in loads.items():
        divergence[step(x)] -= mass
    expected = Counter(starts)
    expected[z] -= len(starts)
    check.check(f'root {z} divergence', divergence == expected)

    # At a first minimum w every strict prefix to w has the same continuation.
    cut = Counter()
    for w, number in counts.items():
        path = strict_path(w, z)
        if path is not None:
            for i, y in enumerate(path):
                if y**16 << i < w**16:
                    break
                cut[y] += number
    check.check(f'root {z} loads by the minimum cut', cut == loads and not loads[z])
    if z in (5, 85):
        check.check(f'root {z} uses no arrow out of five', loads[5] == 0)


def transitions(q, sign):
    """Compare all lifts and the translations from two-step loops."""
    order = 1
    while pow(2, order, q) != 1 % q:
        order += 1
    m = 9
    while order % m == 0:
        m *= 3
    period = lcm(2 * m, order)
    actions = defaultdict(set)
    units = [x for x in range(m) if x % 3]
    powers = [sign * pow(2, -h, 3 * m) for h in range(period)]
    for a in units:
        laws = []
        for lift in range(3):
            choices = Counter()
            for h, power in enumerate(powers):
                delta = (a + lift * m - power) % (3 * m)
                if delta % 9 in (3, 6):
                    choices[delta // 3, h % order] += 1
            laws.append(choices)
        if not laws[0] == laws[1] == laws[2] or laws[0].total() != period // 3:
            return False
        if len(set(laws[0].values())) != 1:
            return False
        for b, h in laws[0]:
            actions[a, b].add(pow(2, -h, q))
        if len({len(actions[a, b]) for b in units}) != 1:
            return False

    inverse = pow(3, -1, q)
    for a in units:
        offsets = set()
        for b in units:
            for u in actions[a, b]:
                middle = (-sign * u * inverse) % q
                for v in actions[b, a]:
                    end = ((middle - sign * v) * inverse) % q
                    offset = (u + 3 * v) % q
                    if (9 * end + sign * offset) % q:
                        return False
                    offsets.add(offset)
        base = min(offsets)
        if gcd(q, *(x - base for x in offsets)) != 1:
            return False
    return True


def dates(z, sign):
    """Take six odd steps backward, alternating the two rounding directions."""
    y = z
    date = 0
    u = Fraction(z)
    for i in range(1, 7):
        target = Fraction(1700 * i * i, 13)
        allowed = [
            r for r in range(6) if (pow(2, r - date, 9) * y - sign) % 9 in (3, 6)
        ]
        if len(allowed) != 2:
            return False
        residue = allowed[i % 2]
        low = residue + 6 * ((target - residue) // 6)
        high = low + 6
        p = (target - low) / 6
        if not 0 <= p <= 1 or (1 - p) * low + p * high != target:
            return False
        next_date = low if i % 2 else high
        gap = next_date - date
        x = ((y << gap) - sign) // 3
        u = (u - Fraction(sign, 1 << next_date)) / 3
        if step(x, sign) != y << (gap - 1) or u != Fraction(x, 1 << next_date):
            return False
        if x < 5 * y or gcd(x, 6) != 1:
            return False
        y, date = x, next_date
    return True


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    limit = 256 if args.quick else 1024
    roots = (1, 5, 7, 19, 85)
    counts = strict_counts(limit)
    observed = [counts[z] for z in roots]
    print('Strict counts', observed)
    expected = [256, 188, 39, 44, 4] if args.quick else [1024, 774, 165, 170, 23]
    check.check('counts at the five roots', observed == expected, str(observed))
    for z in (*roots, 3, 9):
        check_root(z, limit, counts, check)
    moduli = (1, 5, 7, 19, 35)
    if not args.quick:
        moduli += (11, 13, 17, 25, 49, 65, 73, 91, 95, 125, 163, 1387)
    for sign in (-1, 1):
        for q in moduli:
            check.check(f'transitions at sign {sign} and q={q}', transitions(q, sign))
        for z in (1, 5, 7, 85):
            check.check(f'inverse dates at sign {sign} and root {z}', dates(z, sign))
    check.check(
        'negative cycles', [step(x, -1) for x in (1, 5, 7, 10)] == [1, 7, 10, 5]
    )
    path = [85, 128, 64, 32, 16, 8, 4, 2, 1]
    check.check('path avoiding five', [step(x) for x in path[:-1]] == path[1:])
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
