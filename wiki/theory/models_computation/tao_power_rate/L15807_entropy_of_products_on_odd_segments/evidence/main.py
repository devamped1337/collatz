"""Check the four-product argument and selected return decomposition.

uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15807_entropy_of_products_on_odd_segments/evidence/main.py
The exact tests use integers and fractions. Mixed derivatives are
computed by rational Taylor expansions through degree three. The
full run covers all selections on three nine-site segments and
checks the rank bounds on larger sets. Quick mode uses fewer
selections and quotient values. Both take a few seconds or less.
The tests do not establish any asymptotic entropy bound.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product

from tools import Checker, evidence_parser


def require(truth):
    if not truth:
        raise ValueError('An exact arithmetic identity or bound failed')


def advance(x):
    p = 3 * x + 1
    a = (p & -p).bit_length() - 1
    return a, p >> a


def segment(x, cap):
    out = []
    while x not in out and len(out) < cap:
        out.append(x)
        x = advance(x)[1]
    return out


def reverse_segment(n, minimum):
    vals = [2 ** (6 * n + 2) + 1]
    while len(vals) < n:
        z = vals[-1]
        require(z % 3)
        for a in range(minimum, minimum + 8):
            q, rem = divmod((z << a) - 1, 3)
            if rem == 0 and q % 3:
                require(advance(q) == (a, z))
                vals.append(q)
                break
        else:
            raise ValueError('No inverse')
    return vals[::-1]


def marginal(weight, callback):
    counts = Counter()
    for w, c in weight.items():
        counts[callback(*w)] += c
    return counts


def verify_rank(weight, n, overlap):
    nu = marginal(weight, lambda u, v: u)
    total = sum(nu.values())
    require(max(nu.values()) * n <= total)
    changes = Counter()
    for (u, v), c in weight.items():
        require(u <= v)
        changes[u] += c
        changes[v] -= c
    cumulative = 0
    rank = {}
    cover = 0
    for value in sorted(changes):
        require(0 <= cover * n <= total * overlap)
        cumulative += nu[value]
        rank[value] = n * cumulative // total
        cover += changes[value]
    require(cover == 0)
    require(max(marginal(weight, lambda u, v: rank[u]).values()) * n <= 2 * total)
    expected = sum((rank[v] - rank[u]) * c for (u, v), c in weight.items())
    require(expected <= (overlap + 1) * total)
    return rank


def parse(values):
    n = len(values)
    prefix = next((i for i, x in enumerate(values) if x <= 2 ** (6 * n)), n)
    exps = [advance(x)[0] for x in values[:-1]]
    special = set()
    correction = F(1)
    for i in range(prefix - 1):
        x, y = values[i : i + 2]
        correction *= F(3 * x + 1, 3 * x)
        if correction**3 <= F(3 * y + 1, 3 * y):
            special.add(i)
    return prefix, exps, special


def test_sample(values, data, pos):
    prefix, exps, special = data
    parts = defaultdict(list)
    cost = 0
    rank = 0
    for i, j in zip(pos, pos[1:], strict=False):
        if i < prefix <= j:
            key = 'crossing'
        elif special.intersection(range(i, j)):
            key = rank % 2
            rank += 1
        else:
            key = tuple(exps[i:j])
            cost += sum(key)
        parts[key].append((values[i], values[j]))
    require(cost <= 16 * len(values))
    require(sum(map(len, parts.values())) == len(pos) - 1)
    all_sources = []
    for key, pairs in parts.items():
        if not isinstance(key, tuple):
            for coord in (0, 1):
                sample = [pair[coord] for pair in pairs]
                p = [x * y for x, y in combinations_with_replacement(sample, 2)]
                require(len(set(p)) == len(p))
            continue
        ratio, shift = F(1), F(0)
        for a in key:
            ratio *= F(3, 2**a)
            shift = (3 * shift + 1) / (2**a)
        normalized = []
        for x, y in pairs:
            require(ratio * x + shift == y)
            z = ratio * x / shift
            require(z + 1 == y / shift)
            normalized.append(z)
        normalized.sort()
        require(
            all(
                v - u >= 2 ** len(key)
                for u, v in zip(normalized, normalized[1:], strict=False)
            )
        )
        all_sources.append(normalized)
    return all_sources


UNIT = {(0, 0): F(1)}


def add(p, q):
    r = Counter(p)
    r.update(q)
    return {k: v for k, v in r.items() if v}


def mul(p, q):
    r = Counter()
    for (a, b), x in p.items():
        for (c, d), y in q.items():
            if a + b + c + d <= 3:
                r[a + c, b + d] += x * y
    return {k: v for k, v in r.items() if v}


def scale(p, q):
    return {k: q * v for k, v in p.items()}


def one_plus_power(p, alpha):
    require((0, 0) not in p)
    out, term = UNIT, UNIT
    for k in range(1, 4):
        term = scale(mul(term, p), (alpha - k + 1) / k)
        out = add(out, term)
    return out


def cross_derivative():
    cases = 0
    for lam, base, sigma, tau, mult in product(
        map(F, ('-3', '-2', '-1', '-1/2', '-2/3', '1/2', '2/3', '1', '2', '3')),
        (F(1, 2), F(2)),
        (-1, 1),
        (-1, 1),
        (2, 3, 5),
    ):
        r = base**lam.denominator
        power = base**lam.numerator
        s, t = mult * r, (mult + tau) * r
        if power + sigma <= 0:
            continue
        eps = sigma * tau
        big_d = t + eps * r * power
        big_g = r * power + eps * (tau * r - lam * t)
        u = {(0, 1): tau / r, (1, 0): -tau / r}
        # Expand f(s+ds,t+dt)/f(s,t) using the definition of f.
        shift = add(one_plus_power(u, -lam), scale(UNIT, -1))
        g = one_plus_power(scale(shift, sigma / (power + sigma)), 1 / lam)
        f = Counter(mul(add(UNIT, {(1, 0): 1 / s}), g))
        fs, ft = f[1, 0], f[0, 1]
        require(ft and fs / ft == -big_d / s)
        if not fs:
            require(not big_d)
            continue
        k = 2 * f[2, 1] / fs - 2 * f[2, 0] * f[1, 1] / fs**2
        k -= 2 * f[1, 2] / ft - 2 * f[0, 2] * f[1, 1] / ft**2
        require(k == (lam + 1) * (power / r) * big_g / big_d**2)
        if lam == -1:
            require(k == 0)
        cases += 1
    return cases


def quotient_flips(limit):
    count = 0
    slices = {}
    vals = [F(i, 2) for i in range(1, limit + 1)]
    for x, y, flip_x, flip_y in product(vals, vals, (0, 1), (0, 1)):
        xx, yy = (-1 - x if flip_x else x), (-1 - y if flip_y else y)
        p, u, v, w = xx / yy, (xx + 1) / yy, xx / (yy + 1), (xx + 1) / (yy + 1)
        require((x == y) == (p == 1 or u == -1 or v == -1))
        if x == y:
            continue
        a, b, c, d = p, 1 + u, v / (1 + v), 1 - 1 / w
        require(a * b * c * d and a != b and a != 1 and b != 1)
        require(c == a / b and d == (a - 1) / (b - 1))
        slices.setdefault(a, {})[b] = c, d
        count += 1
    seen = {}
    for pairs in slices.values():
        for left, right in zip(sorted(pairs), sorted(pairs)[1:], strict=False):
            c, d = pairs[left]
            cc, dd = pairs[right]
            l, k = cc / c, dd / d
            require(k != l and (1 - k) / (l - k) == right and l * right == left)
            require(seen.setdefault((l, k), (left, right)) == (left, right))
    return count, len(seen)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    nr = cross_derivative()
    checker.check(
        f'Mixed derivatives for {nr} signed powers and orientations', nr == 168
    )
    flips, pairs = quotient_flips(6 if args.quick else 16)
    checker.check(
        f'Off-diagonal flips {flips} and distinct ratio pairs {pairs}',
        flips == (120 if args.quick else 960) and pairs > 0,
    )
    samples = 0
    cap = 6 if args.quick else 9
    segments = [
        segment(27, cap),
        reverse_segment(cap, 65),
        segment(2 ** (6 * cap + 6) + 1, cap),
    ]
    for vals in segments:
        data = parse(vals)
        for k in range(2, len(vals) + 1):
            for pos in combinations(range(len(vals)), k):
                test_sample(vals, data, pos)
                samples += 1
    checker.check(
        f'Return costs, uniqueness and spacing on {samples} selections',
        samples == 3 * ((1 << cap) - cap - 1),
    )
    full = segment(6171, 34 if args.quick else 80)
    sources = []
    for stride in (1, 2, 3, 4, 7):
        sources.extend(
            test_sample(full, parse(full), tuple(range(0, len(full), stride)))
        )
    groups = [x for x in sources if len(x) > 2]
    groups.append([F(1, 100), F(21, 10), F(7), F(12)])
    tested = 0
    for left, right, lam in product(groups, groups, (-2, -1, 1, 2)):
        w = Counter()
        for x, y in product(left, right):
            u = [(x + i) * (y + j) ** lam for i, j in product((0, 1), repeat=2)]
            require(u[0] * u[3] == u[1] * u[2])
            require(u[2] - u[0] == y**lam)
            w[min(u), max(u)] += 1
        verify_rank(w, min(len(left), len(right)), 2)
        tested += 1
    checker.check(
        f'Endpoint and rank bounds on {tested} pairs of normalized lists and powers',
        tested > 4,
    )
    ok = True
    for c, p, q in product(
        [F(7, 12), F(5, 9)], *[list(F(j, 24) for j in range(25))] * 2
    ):
        lhs = (
            (1 + c) * p * q + F(3, 2) * (p * (1 - q) + q * (1 - p)) + (1 - p) * (1 - q)
        )
        ok &= lhs == 1 + (p + q) / 2 - (1 - c) * p * q
    checker.check('Shortcut parity weights', ok)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
