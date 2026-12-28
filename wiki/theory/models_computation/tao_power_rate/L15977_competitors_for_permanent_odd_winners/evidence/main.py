"""Check competing paths, arbitrary tails and the endpoint search.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15977_competitors_for_permanent_odd_winners/evidence/main.py
from the repository root with the shared tools. Allow several seconds.
Use --quick for fewer suffixes and smaller search intervals.
Exact examples and identities do not decide permanence.
"""

from fractions import Fraction
from itertools import combinations, product

from tools import Checker, evidence_parser


def step(x):
    y = 3 * x + 1
    g = (y & -y).bit_length() - 1
    return y >> g, g


def walk(x, d):
    sites, gaps = [x], []
    for _ in range(d):
        x, g = step(x)
        sites.append(x)
        gaps.append(g)
    return sites, gaps


def winners(y, d):
    """Reconstruct one row at a time using the adjacent duration bound."""
    rows = [(y, 0)]
    for i in range(1, d + 1):
        z, duration = rows[-1]
        choices = []
        for e in range(i - duration, 5):
            x = ((z << e) if e >= 0 else (z >> -e)) // 3
            if x % 6 in (1, 5):
                sites, gaps = walk(x, i)
                if sites[-1] == y and sum(gaps) == duration + e:
                    choices.append((x, duration + e))
        rows.append(min(choices, key=lambda pair: Fraction(pair[0], 1 << pair[1])))
    return rows


def membership(x, d):
    """Return membership in the three lists at d, d+1 and d+1."""
    sites, gaps = walk(x, d + 1)
    y = sites[d]
    rows = winners(y, d + 1)
    win = rows[d][0] == x
    u, residue = divmod(x, 12)
    parent = 64 * u + 5 if u % 3 == 2 else 16 * u + 1
    basic = (
        win and residue == 1 and y > 1 and gaps[0] in (2, 3, 4)
        and rows[d + 1][0] == parent and rows[d - 1][0] == sites[1]
    )
    return win, basic, basic and len(set(sites)) == len(sites)


def rivals(checker):
    first = {2: (-2, 3), 3: (-4, 3), 4: (-3, 3)}
    second = {1: (-2, 1), 2: (-1, 1), 3: (-1, 1), 4: (-1, 1)}
    loop, final = (1, 1), (2, 1)
    edges = []
    for a in (2, 4):
        initial = (-a - 2, -((1 << a) - 1) // 3)
        edges.extend((initial, a, first[b]) for b in (3, 4))
    for b in first:
        targets = first if b < 4 else second
        edges.extend((first[b], b, target) for target in set(targets.values()))
    edges.extend((second[1], 1, target) for target in first.values())
    edges.extend((second[2], 2, target) for target in set(second.values()))
    for b, target in ((1, loop), (2, final)):
        edges.extend([(loop, b, target), (second[b + 2], b + 2, target)])
    edges.extend((final, b, (0, 0)) for b in range(1, 13))
    for (r, c), b, (s, v) in edges:
        t = r + b - s
        num, den = 1 << max(r, 0), 1 << max(-r, 0)
        if t < 1 or 3 * c + den - num != v * min(num << b, den << t):
            raise ArithmeticError((r, c, b, s, v))
    checker.check('state transitions', len(edges) == 33)
    p = Fraction(1, 16) / (1 - Fraction(3, 8))
    a = Fraction(1, 8) / (1 - Fraction(1, 4) - p / 2)
    w = (Fraction(1, 16) + p / 8) * a
    checker.check('density among parameters', w * 2 * Fraction(2, 3) == Fraction(1, 56))
    u = 32441
    q, parent = 12 * u + 1, 64 * u + 5
    sites, gaps = walk(parent, 7)
    others, times = walk(u, 7)
    checker.check('gap prefix', gaps[1:6] == [3, 2, 2, 4, 4])
    checker.check('six returns', membership(q, 5) == (True, True, True))
    checker.check('seven returns', membership(q, 6) == (True, False, False))
    checker.check('shorter path still wins', winners(4331, 5)[5][0] == sites[2])
    checker.check('meeting', sites[-1] == others[-1] == 4331)
    checker.check('strict loss', (sum(gaps), sum(times)) == (20, 14) and 64 * u < parent)


def tails(checker, limit):
    count = 0
    for k in range(limit + 1):
        for word in product(range(1, 5), repeat=k):
            excess = 1 + sum(word) - k
            m = 1 + 2 * excess + k
            n = m + excess - 1 + 5 * excess + 8
            gaps = [1] * (n - m) + [2] + [1] * (2 * excess) + list(word) + [1]
            modulus = 2 << sum(gaps)
            x = 1
            for g in reversed(gaps):
                x = ((x << g) - 1) * pow(3, -1, modulus) % modulus
            x += modulus * ((1 - x) * pow(modulus, -1, 27) % 27 + 27)
            q = (4 * x - 1) // 3
            if walk(x, n + 1)[1] != gaps or membership(q, n + 1) != (True, True, True):
                raise ArithmeticError(word)
            count += 1
    checker.check('constructed tails', count == (4 ** (limit + 1) - 1) // 3)
    checker.check(
        'offset margin',
        Fraction(1, 2) + Fraction(256, 2187) < Fraction(23, 36) - Fraction(2, 3) ** 10,
    )


def budget(m):
    caps = [0]
    for n in range(1, m + 1):
        b = m - n + 1
        j = 0
        while (3 ** (j + 1) << (b + 1)) < 1 << n:
            j += 1
        caps.append(max(caps[-1], j + caps[n - b] if j else 0))
    return caps[-1]


def stop(y, m):
    elapsed = 0
    while True:
        n = y.bit_length()
        b = m - n + 1
        z, j = y, 0
        for _ in range(n):
            if z % 2:
                j += 1
                z = 3 * z + 1
            z //= 2
        if (3 ** j << (b + 1)) >= 1 << n:
            return y, elapsed
        z //= z & -z
        if z << b >= y or z != walk(y, j)[0][-1]:
            raise ArithmeticError((y, z, b))
        y = z
        elapsed += j


def endpoints(m):
    for n in range(1, m + 1):
        for j in range(1, n + 1):
            if (3 ** j << (m - n + 2)) < 1 << n:
                continue
            for positions in combinations(range(1, n), j - 1):
                y, x, power = 0, 0, 1
                for k in range(n):
                    if y % 2 != (k == 0 or k in positions):
                        x += 1 << k
                        y += power
                    if y % 2:
                        y = 3 * y + 1
                        power *= 3
                    y //= 2
                if x.bit_length() == n and x % 3:
                    yield x


def search(checker, limit):
    for m in range(2, limit + 1):
        cap = budget(m)
        d = cap + 2
        direct, found = [], []
        for x in range(1, 1 << m, 2):
            if x % 3:
                if stop(x, m)[1] > cap:
                    raise ArithmeticError((x, cap))
                flags = membership(x, d)
                if flags[0]:
                    direct.append((x, flags))
        for y in endpoints(m):
            for i, (x, _) in enumerate(winners(y, cap)):
                if x < 1 << m and stop(x, m) == (y, i):
                    flags = membership(x, d)
                    if flags[0]:
                        found.append((x, flags))
        checker.check(f'three lists below 2^{m}', sorted(found) == direct and bool(direct))


def logs(x):
    v = Fraction(x - 1, x + 1)
    value = 2 * sum(v ** (2 * k + 1) / (2 * k + 1) for k in range(32))
    return value, value + 2 * v ** 65 / (65 * (1 - v * v))


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    rivals(checker)
    tails(checker, 1 if args.quick else 2)
    search(checker, 7 if args.quick else 10)
    lower = logs(2)[0]
    p = lower / logs(3)[1]
    bound = (p * logs(1 / p)[1] + (1 - p) * logs(1 / (1 - p))[1]) / lower
    checker.check('entropy upper bound', p > Fraction(1, 2) and bound < Fraction(949956, 10**6))
    checker.check('reserve exponent', 2 * 49**40 < 50**40)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
