"""Check disjoint cuts, prescribed paths, and ternary cylinder averages.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16130_small_side_masses_on_prescribed_paths/evidence/main.py
Use repository tools, integers, and fractions. The full checks take a
few seconds over starts through 2048, radii through five, and four trits of the gap law.
Quick mode uses 512, three, and three. Counts in a finite sample do not
test the asymptotic densities, almost sure assertion, or escape.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction as Q
from itertools import pairwise, product

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Return the next shortcut site."""
    return (3 * x + 1 if x % 2 else x) // 2


def parents(y: int) -> list[int]:
    """Return even and, when present, odd predecessors."""
    return [2 * y] + ([(2 * y - 1) // 3] if y % 3 == 2 else [])


def cuts(check: Checker, bound: int) -> None:
    """Compare selected terminal cuts with the exact finite visitor sets."""
    visitors = defaultdict(set)
    strict = defaultdict(set)
    suffix = {}
    for x in range(1, bound + 1):
        chain = [x]
        while chain[-1] not in (1, 5) and len(chain) < 1000:
            chain.append(step(chain[-1]))
        check.check(f'reached one or five from {x}', chain[-1] in (1, 5))
        if chain[-1] != 5:
            continue
        minimum = None
        for i, y in enumerate(chain):
            visitors[y].add(x)
            suffix[y] = chain[i:]
            score = y**128 << i
            if minimum is None or score < minimum:
                strict[y].add(x)
                minimum = score

    kept = 0
    for word in product((0, 1), repeat=3):
        candidates = {}
        for x, path in suffix.items():
            if len(path) <= 4 or path[3] % 2 == 0:
                continue
            if tuple(v % 2 for v in path[:3]) == word:
                candidates[path[3]] = x

        terminals = {
            y for y in candidates if candidates.keys().isdisjoint(suffix[y][1:])
        }
        kept += len(terminals)
        covered = set()
        for y in terminals:
            check.check(f'disjoint terminal {y}', covered.isdisjoint(visitors[y]))
            covered.update(visitors[y])

            x = candidates[y]
            path = suffix[x][:4]
            extra = set()
            for v, z in pairwise(path):
                if z <= bound:
                    extra.add(z)
                for parent in parents(z):
                    if parent != v:
                        extra.update(visitors.get(parent, set()))
            check.check(f'side branches at {y}', visitors[y] - visitors[x] == extra)

            by_minimum = defaultdict(set)
            for u in visitors[y]:
                sites = suffix[u][: suffix[u].index(y) + 1]
                j = min(range(len(sites)), key=lambda i: sites[i] ** 128 << i)
                by_minimum[sites[j]].add(u)
            check.check(
                f'strict partition at {y}',
                all(z % 2 and strict[z] == group for z, group in by_minimum.items()),
            )
        check.check(
            f'coverage for {word}',
            covered == set().union(*(visitors[y] for y in candidates)),
        )
    check.check('retained path count', kept == {512: 29, 2048: 55}[bound])
    print(
        'Visitor sample through, starts reaching five, retained paths',
        bound,
        len(visitors[5]),
        kept,
    )


def graph(check: Checker, u: int, radius: int) -> None:
    """Construct the prescribed prefix and copy an entire marked graph ball."""
    start = u
    prefix = 0
    for _ in range(2 * radius):
        gap = next(g for g in range(1, 5) if (start << g) % 9 in (4, 7))
        start = ((start << gap) - 1) // 3
        prefix += gap
    copy = start + 2 ** (prefix + 3 * radius)
    for _ in range(prefix):
        copy = step(copy)
    left, right = [u], [copy]
    for _ in range(2 * radius):
        left.append(step(left[-1]))
        right.append(step(right[-1]))
    match = {left[radius]: right[radius]}
    frontier = set(match)
    for _ in range(radius):
        following = set()
        for x in frontier:
            y = match[x]
            near = [step(x), *parents(x)]
            far = [step(y), *parents(y)]
            check.check(f'neighbor types at {x}', len(near) == len(far))
            for a, b in zip(near, far, strict=True):
                if a not in match:
                    following.add(a)
                check.check(f'arrows at {a}', match.setdefault(a, b) == b)
        frontier = following
    check.check(
        f'marked ball about {left[radius]}',
        len(set(match.values())) == len(match)
        and all((x - y) % 6**radius == 0 for x, y in match.items())
        and [match[x] for x in left] == right,
    )


def lifts(check: Checker, q: int) -> None:
    """Compare valuations at side predecessors of lifted rational paths."""
    for word in ((1,), (1, 1, 0, 1), (1, 0, 1, 1, 1, 0)):
        offset = Q()
        for bit in word:
            offset = (3**bit * offset + bit) / 2
        seed = offset / (1 - Q(3 ** sum(word), 2 ** len(word)))
        u = seed
        length = 3 * len(word)
        modulus = 2**length * 3**q
        first = u.numerator * pow(u.denominator, -1, modulus) % modulus
        x = first + modulus
        if (x - u).numerator % 3 ** (q + 1) == 0:
            x += modulus
        depth = q
        for i, bit in enumerate(3 * word):
            check.check(f'forced bit {i} of {word}', x % 2 == u.numerator % 2 == bit)
            x = step(x)
            u = (3**bit * u + bit) / 2
            depth += bit
            if bit:
                diff = 2 * x - 2 * u
            elif (2 * u - 1).numerator % 3 == 0:
                check.check(f'odd side edge {i} of {word}', x % 3 == 2)
                diff = (2 * x - 1) // 3 - (2 * u - 1) / 3
            else:
                check.check(f'no side edge {i} of {word}', x % 3 != 2)
                continue
            power = 3 ** (depth - (1 - bit))
            check.check(
                f'side valuation {i} of {word}',
                diff.numerator % power == 0 and diff.numerator % (3 * power) != 0,
            )
        check.check(f'periodic seed {word}', u == seed < 0)


def trits(check: Checker, depth: int) -> None:
    """Sum positive gaps modulo their exact period, then split a single bit."""
    row = [Q(1)]
    for j in range(1, depth + 1):
        period = 2 * 3 ** (j - 1)
        modulus = 3**j
        prev = row
        row = []
        for z in range(modulus):
            weight = Q()
            for g in range(1, period + 1):
                v, rem = divmod((z << g) - 1, 3)
                if not rem:
                    weight += Q(3 << (period - g), 2**period - 1) * prev[v % len(prev)]
            row.append(weight)
        for z in range(modulus):
            total = row[2 * z % modulus] / 2
            if z % 3 == 2:
                total += Q(3, 2) * prev[(2 * z - 1) // 3 % len(prev)]
            check.check(f'inverse bits {j}, {z}', row[z] == total)
        for z, value in enumerate(prev):
            check.check(f'cylinder {j}, {z}', sum(row[z :: len(prev)]) == 3 * value)
    check.check('the sibling of the all-one orbit', row[-2] > 0)


def main() -> int:
    """Run the finite visitor, copy, and cylinder checks."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    cuts(check, 512 if args.quick else 2048)
    for u in (31, 41, 97):
        for radius in range(1, 4 if args.quick else 6):
            graph(check, u, radius)
    for q in (1,) if args.quick else (1, 3, 5):
        lifts(check, q)
    trits(check, 3 if args.quick else 4)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
