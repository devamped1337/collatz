"""Check L16207 on traffic and labelled routes.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16207_bridges_and_integer_routes/evidence/main.py

Allow tens of seconds. Enumerate rings of size two and six, check
native records through start 199, the seven gaps from 27 and altered
laps. Use --quick for smaller enumerations and starts through 29.
A histogram alone cannot recover an arbitrary prescribed matching.
Use exact Python integers and fractions, the repository checker and
the local gap_records helper in L16206. No external files are needed.
"""

from __future__ import annotations

import sys
from collections import Counter
from collections.abc import Iterator, Sequence
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from math import comb, prod
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(
    0,
    str(
        Path(__file__)
        .resolve()
        .parents[2]
        .joinpath('L16206_contraction_for_random_gaps', 'evidence', 'util')
    ),
)
from gap_records import check, odd, phases, probabilities, record, step, v2


def flow(
    entries: Sequence[int], ends: Sequence[int], total: int
) -> tuple[tuple[int, ...] | None, str]:
    """Solve the cyclic balance with an integral common shift."""
    length = len(entries)
    check(sum(entries) == sum(ends) > 0, 'wrong mass')
    # First solve relative to the unknown load at the last position.
    acc = 0
    base = []
    for t in range(length):
        acc += entries[t] - ends[t - 1]
        base.append(acc)
    check(acc == 0, 'unbalanced ring')
    lift, rem = divmod(total - sum(base), length)
    if rem:
        return None, 'nonintegral'
    traffic = tuple(z + lift for z in base)
    if any(c < d for c, d in zip(traffic, ends)):
        return None, 'deficit'
    return traffic, 'ok'


def count(traffic: tuple[int, ...] | None, ends: Sequence[int]) -> int:
    """Remove one source-free turn from the binomial count."""
    if traffic is None:
        return 0
    main = prod(comb(c, d) for c, d in zip(traffic, ends))
    ghost = prod(comb(c - 1, d) for c, d in zip(traffic, ends)) if min(traffic) else 0
    check(main > ghost, 'no route')
    return main - ghost


def bridge(
    xs: Sequence[int], ys: Sequence[int], total: int, k: int
) -> tuple[tuple[int, ...] | None, str, tuple[int, ...], tuple[int, ...]]:
    """Compute traffic and the two erased marginals."""
    if any(y % 3 == 0 for y in ys):
        return None, 'nonunit', (), ()
    pos = phases(k)
    mod = 3**k
    entries = [0] * len(pos)
    ends = [0] * len(pos)
    for x in xs:
        entries[pos[((3 * x + 1) >> 1) % mod]] += 1
    for y in ys:
        ends[pos[y % mod]] += 1
    traffic, why = flow(entries, ends, total)
    return traffic, why, tuple(entries), tuple(ends)


def first_failure(xs: Sequence[int], ys: Sequence[int], total: int) -> tuple[int, str]:
    """Find the first rejected precision and its obstruction."""
    for k in range(1, 10):
        c, why, _, _ = bridge(xs, ys, total, k)
        if c is None:
            return k, why
    raise RuntimeError('missed histogram rejection')


def compositions(total: int, n: int) -> Iterator[tuple[int, ...]]:
    """Generate ordered positive gap lists."""
    if n == 1:
        yield (total,)
    else:
        for j in range(1, total - n + 2):
            for rest in compositions(total - j, n - 1):
                yield (j,) + rest


def hist(word: Sequence[int], length: int) -> tuple[int, ...]:
    """Count each position around the phase circle."""
    ctr = Counter(word)
    return tuple(ctr[j] for j in range(length))


def exhaustive(chk: Checker, quick: bool) -> None:
    """Compare histogram counts with direct gap enumeration."""
    sizes = ((2, 3, 7), (6, 2, 8)) if quick else ((2, 5, 12), (6, 4, 10))
    for length, max_n, limit in sizes:
        tests = feasible = routes = wraps = 0
        for n in range(1, max_n + 1):
            starts = list(combinations_with_replacement(range(1, length, 2), n))
            targets = [
                hist(z, length) for z in combinations_with_replacement(range(length), n)
            ]
            for src in starts:
                inputs = hist(src, length)
                for total in range(n, limit + 1):
                    direct = Counter()
                    for gaps in compositions(total, n):
                        dest = [(u + g - 1) % length for u, g in zip(src, gaps)]
                        direct[hist(dest, length)] += 1
                        routes += 1
                    for ends in targets:
                        c, _ = flow(inputs, ends, total)
                        value = count(c, ends)
                        check(value == direct[ends], 'count mismatch')
                        tests += 1
                        if value:
                            feasible += 1
                            wraps += all(i > j for i, j in zip(c, ends))
        expected = (190, 83, 63, 1585) if length == 2 else (19024, 1323, 85, 4650)
        chk.check(
            f'circle {length}, at most {max_n} tokens, duration through {limit}, {tests} cases',
            0 < wraps <= feasible <= tests
            if quick
            else (tests, feasible, wraps, routes) == expected,
        )
    for n in range(1, 81):
        for j in range(n + 1):
            w = j**j * (n - j) ** (n - j)
            check(comb(n, j) ** 2 * w >= n**n >= comb(n, j) * w, 'entropy sandwich')
    chk.check('binomial bounds through 80', n == 80)


def pressure(chk: Checker) -> None:
    """Bracket the unconstrained shift for seven gaps from 27."""
    x = 27
    xs, ys, gaps = [], [], []
    for _ in range(7):
        xs.append(x)
        x, g = odd(x)
        gaps.append(g)
        ys.append(x)
    c, why, entries, ends = bridge(xs, ys, sum(gaps), 2)
    check(why == 'ok', 'sample')
    length = len(c)

    def sign(t: F) -> F:
        return (1 << length) * prod(v + t - d for v, d in zip(c, ends) if d) - prod(
            v + t for v, d in zip(c, ends) if d
        )

    low = max(d - v for d, v in zip(ends, c))
    scale = 1 << 30
    left = low * scale
    right = (max(ends) + 2) * scale
    check(sign(F(left, scale)) < 0 < sign(F(right, scale)), 'dual endpoints')
    while right - left > 1:
        center = (left + right) // 2
        if sign(F(center, scale)) < 0:
            left = center
        else:
            right = center
    check(sign(F(left, scale)) < 0 < sign(F(right, scale)), 'dual root')
    chk.check(
        'seven gaps from 27 and ten labelled routes',
        gaps == [1, 2, 1, 1, 1, 1, 2]
        and entries == (0, 1, 0, 5, 0, 1)
        and ends == (0, 1, 0, 3, 2, 1)
        and c == (0, 1, 0, 5, 2, 1)
        and count(c, ends) == 10,
    )
    chk.check('dual shift scaled by 2^30', (left, right) == (655297269, 655297270))


def control_cycles(chk: Checker) -> None:
    """Check the first rejected precision including its reason."""
    expected = {
        ('minus', 1): (1, 'nonintegral'),
        ('minus', 5): (2, 'deficit'),
        ('minus', 17): (1, 'nonintegral'),
        ('plus5', 19): (1, 'nonintegral'),
        ('plus7', 5): (2, 'nonintegral'),
        ('rational', F(1, 17)): (3, 'nonintegral'),
        ('rational', F(19, 5)): (1, 'nonintegral'),
        ('five', 1): (1, 'nonunit'),
        ('five', 13): (1, 'nonunit'),
        ('five', 17): (1, 'nonunit'),
    }
    for title, a, adder, rows in (
        ('minus', 3, -1, ((1, '1'), (5, '12'), (17, '1112114'))),
        ('plus5', 3, 5, ((19, '113'),)),
        ('plus7', 3, 7, ((5, '13'),)),
        ('rational', 3, 1, ((F(1, 17), '25'), (F(19, 5), '113'))),
        ('five', 5, 1, ((1, '14'), (13, '115'), (17, '133'))),
        ('native', 3, 1, ((1, '2'),)),
    ):
        for start, word in rows:
            x = F(start)
            xs = []
            total = 0
            denom = x.denominator
            for char in word:
                check(x.denominator == denom and x > 0 and x.numerator & 1, 'domain')
                xs.append(x.numerator)
                t = a * x + adder
                g = v2(t.numerator)
                total += g
                check(g == int(char), 'control gap')
                x = t * F(1, 1 << g)
            check(x == start and len(set(xs)) == len(xs), 'control period')
            if denom > 1:
                for k in range(1, 7):
                    mod = 3**k
                    lifts = [u * pow(denom, -1, mod) % mod for u in xs]
                    lifts = [u if u & 1 else u + mod for u in lifts]
                    check(bridge(lifts, lifts, total, k)[1] == 'ok', 'rational raw')
                check(min(lifts) > max(xs), 'rational height')
            if title == 'native':
                for k in range(1, 8):
                    c, why, _, ends = bridge(xs, xs, total, k)
                    check(why == 'ok' and count(c, ends) == 1, 'native return')
                chk.check('one native route through precision seven', total == 2)
            else:
                chk.check(
                    f'{title} from {start}, gaps {word}',
                    first_failure(xs, xs, total) == expected[title, start],
                )
    x = 7
    xs, ys = [], []
    total = 0
    for _ in range(512):
        xs.append(x)
        x, g = odd(x, 5, 1)
        ys.append(x)
        total += g
    check(len(set(xs + [x])) == 513 and x.bit_length() == 161, 'finite five trace')
    chk.check(
        'multiplier five from 7',
        total == 1031 and first_failure(xs, ys, total) == (1, 'nonunit'),
    )
    check(odd(445) == (167, 3) and (167 - 1) // 2 == 83 and (83 - 1) // 2 == 41, '445')
    for target, gap, defect in ((167, 3, -2), (83, 4, -8), (41, 5, -24)):
        xs, errors = [], []
        x, total = 445, 0
        for _ in range(17):
            xs.append(x)
            if x == 445:
                y, g = target, gap
            elif x == 167:
                y, g = 125, 2
            else:
                y, g = odd(x)
            if (y << g) != 3 * x + 1:
                errors.append((y << g) - 3 * x - 1)
            x, total = y, total + g
        check(x == 445 and len(set(xs)) == 17 and total - 17 == 10, '445 lap')
        check(errors == [defect], '445 residual')
        chk.check(
            f'445 via {target}',
            first_failure(xs, xs, total) == (2 if target == 41 else 1, 'nonintegral'),
        )
    trap = 10**12 + 3

    def edited(x: int) -> int:
        return trap if x == trap else step(x)

    check(edited(trap) == trap and edited(27) == 41, 'tamper')
    x = trap
    for _ in range(162):
        check(x != 1, 'early one')
        x = step(x)
    check(x == 1, 'unedited chain')
    chk.check('one-point trap', first_failure([trap], [trap], 1) == (1, 'nonintegral'))
    check(prod(3 * x + 1 for x in (3, 7)) == 4 * 55, 'scalar product')
    chk.check('balanced product', first_failure([3, 7], [1, 55], 2) == (1, 'deficit'))


def check_covers(chk: Checker) -> None:
    """Compare closure with the actual permutation and duration at k=4."""
    chk.check(
        'uncapped singleton at modulus nine',
        bridge([1], [1], 8, 2)[1] == 'ok' and odd(1) == (1, 2),
    )
    accepted = []
    for n in range(1, 4):
        for labels in combinations(range(1, 16, 2), n):
            outputs = [odd(x) for x in labels]
            total = n
            while 1 << total < 2 * 3**n:
                feasible = bridge(labels, labels, total, 4)[1] == 'ok'
                cover = (
                    sorted(y for y, _ in outputs) == list(labels)
                    and sum(g for _, g in outputs) == total
                )
                check(feasible == cover, 'duration-capped cycle cover')
                if feasible:
                    accepted.append((labels, total))
                total += 1
    chk.check(
        'odd label sets of sizes one to three through 15', accepted == [((1,), 2)]
    )


def native(chk: Checker, quick: bool) -> None:
    """Compare native traffic and counts at successive precisions."""
    routes = (
        6648918088649181840,
        51073674331680000,
        8645180544000,
        635040000,
        691200,
        768,
        12,
        1,
    )
    mistakes = (29, 27, 24, 18, 13, 8, 3, 0)
    limit = 29 if quick else 199
    tests = 0
    for x0 in range(1, limit + 1, 2):
        xs, ys, gaps, arrivals = record(x0)
        n = len(xs)
        prev = None
        prev_mass = None
        for k in range(1, 9 if x0 == 27 else 8):
            c, why, _, d = bridge(xs, ys, sum(gaps), k)
            check(why == 'ok', 'native bridge')
            pos = phases(k)
            check(c == hist([pos[a % (3**k)] for a in arrivals], len(pos)), 'traffic')
            r = count(c, d)
            check(prev is None or prev >= r, 'nested counts')
            prev = r
            mass = prod(F(j**j * (i - j) ** (i - j), i**i) for i, j in zip(c, d))
            check(prev_mass is None or mass >= prev_mass, 'bridge entropy decreases')
            prev_mass = mass
            prob = probabilities(xs, gaps, k)
            check(mass <= prod(prob) <= 1, 'gap entropy')
            check(
                r * mass <= 1 and r**2 * mass * (n + sum(gaps)) ** 2 >= n**2,
                'route bounds',
            )
            if 3**k > max(arrivals):
                check(r == 1 and all(j in (0, i) for i, j in zip(c, d)), 'sharp data')
            tests += 1
            if x0 == 27:
                errors = sum(min(j, i - j) for i, j in zip(c, d))
                chk.check(
                    f'27 at precision {k}, {r} routes, {errors} errors',
                    n == 41
                    and len(arrivals) == 70
                    and ys[-1] == 1
                    and r == routes[k - 1]
                    and errors == mistakes[k - 1],
                )
    chk.check(
        f'native odd starts through {limit}, {tests} traffic checks',
        tests == (106 if quick else 701),
    )


def main() -> int:
    """Run the selected finite checks."""
    args = evidence_parser(__doc__ or 'Check gap records.').parse_args()
    chk = Checker()
    pressure(chk)
    exhaustive(chk, args.quick)
    control_cycles(chk)
    check_covers(chk)
    native(chk, args.quick)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
