"""Check exact ranks in a distant interval and the residue of low weights.

From the repository root run
uv run --no-sync python \
wiki/theory/models_computation/tao_power_rate/L15450_ordinary_iterates_from_modular_ranks/evidence/main.py
The only dependencies are the standard library and the repository tools.
Both modes use rational arithmetic and take a few seconds or less.
The quick mode shortens the interval and the largest total precision.
No finite check tests an asymptotic, a missed orbit, or a limiting density.
"""

from collections import defaultdict
from fractions import Fraction as Q

from tools import Checker, evidence_parser

B = 1 << 52
V = 52


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def weight(d, costs):
    """Unroll the hit formula with a shared table of exact continuation costs."""
    x = d
    path = []
    while x not in costs:
        if len(path) >= 256:
            raise ArithmeticError(f'no recorded suffix within 256 steps at {d}')
        path.append(x)
        x = step(x)
    value = costs[x]
    for x in reversed(path):
        if x % 2:
            value = Q(B, B + x - 1) + 2 * value
        else:
            value = Q(4 * B, B + 3 * x) + value / 2
        costs[x] = value
    return min(Q(B, d), value)


def interval(limit, depth, check):
    """Use one ordering throughout, including all restrictions to subclasses."""
    costs = {1: Q(1)}
    weights = {d: weight(d, costs) for d in range(limit // 2 + 1, limit + 1)}
    ordered = sorted(weights, key=lambda d: (weights[d], d))
    counts = [0, 0, 0]
    ranks = 0
    groups = defaultdict(list)
    for d in ordered:
        x = d
        base = 8
        power = Q(1)
        for k in range(depth):
            groups[k, d % (1 << k)].append(d)
            for s in range(1, depth - k + 1):
                for i, t in enumerate((1, 9, 17)):
                    if weights[d] < base + t * power / (1 << s):
                        counts[i] += 1
                        if x % (1 << s):
                            raise ArithmeticError(('wrong residue', d, k, s, t))
            if x % 2:
                base += 9 * power
                power *= 2
            else:
                power /= 2
            x = step(x)

    for (k, residue), labels in groups.items():
        x = residue or (1 << k)
        a = x
        odd = 0
        for _ in range(k):
            odd += x % 2
            x = step(x)
        for s in range(1, depth - k + 1):
            modulus = 1 << s
            forced = -pow(3**odd, -1, modulus) * x % modulus
            size = limit // (V << (k + s))
            for d in labels[:size]:
                ranks += 1
                if ((d - a) >> k) % modulus != forced:
                    raise ArithmeticError(('rank outside residue', d, k, s))

    check.check('all binary classes covered', len(groups) == (1 << depth) - 1)
    print('Totals by threshold', counts, 'rank tests', ranks)
    return groups, counts, ranks


def recover(limit, groups, check):
    """Read sites and changes of rank sets without inspecting weight values."""
    depth = 2
    modulus = 1 << (2 * depth)
    size = limit // (V << (3 * depth))
    check.check('nonempty common rank sets', size > 0)
    changes = []
    for a in range(1, (1 << depth) + 1):
        x = a
        odd = 0
        changed = 0
        for k in range(depth + 1):
            labels = groups[k, a % (1 << k)]
            n = limit // (V << (k + 2 * depth))
            sites = {(-(3**odd) * ((d - a) >> k)) % modulus for d in labels[:n]}
            check.check(f'start {a}, date {k}, every rank reads the site', sites == {x})
            if k < depth:
                chosen = set(labels[:size])
                child = set(groups[k + 1, a % (2 << k)][:size])
                ok = chosen.isdisjoint(child) if x % 2 else chosen == child
                check.check(f'start {a}, date {k}, all or no ranks survive', ok)
                changed += chosen != child
            odd += ((labels[0] - a) >> k) % 2
            x = step(x)
        changes.append(changed)
    check.check('changes over two steps', changes == [1, 1, 2, 0])


def density_bounds(check):
    """Check the rational envelope in the run sum and the slope contradiction."""
    r = Q(141, 250)
    check.check('run bound', (3 / r + 1) ** 2 < 40)
    total = r**2 * (1 + 1 / (2 - r) ** 2 + 1 / ((1 - r) * (2 - r)))
    check.check('square sum below one', total < 1)
    slopes = [Q(1)]
    for n in range(1, 17):
        slopes.append(slopes[n // 2] - slopes[(n - 1) // 4] / 4)
    check.check('negative slope from a constant ratio', slopes[16] == -Q(1, 16))


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    limit, depth = (4096, 6) if args.quick else (8192, 8)
    print('Interval upper endpoint', limit, 'total precision through', depth)
    groups, counts, ranks = interval(limit, depth, check)
    expected = ([218, 1182, 1926], 344) if args.quick else ([541, 2989, 4942], 840)
    check.check('exact threshold and rank totals', (counts, ranks) == expected)
    recover(limit, groups, check)
    witness = (2**14 - 1) // 3
    value = weight(witness, {1: Q(1)})
    check.check('the endpoint 18 admits an odd label', witness % 2 == 1 and value < 17)
    check.check('the same label fails the narrower test', value >= 8 + Q(17, 2))
    density_bounds(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
