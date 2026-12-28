"""Check exact-depth inverse minima, triple tests, and a fourth-return exclusion.

Run from the repository root with the shared tools package.
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/evidence/main.py
Exact integer arithmetic and fractions. Both modes take a few seconds or less.
Full mode scans q through 1200 to depth 9. Quick mode stops at depth 4.
A separate dyadic scan goes to depths 11 and 8 respectively.
Both modes check the rational cycle lists and their transfer.
No instance of an escape or an additional cycle is known to these checks.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser
from util.check_products import check_products
from util.windows import check_windows


def step(x):
    n = 3 * x + 1
    g = (n & -n).bit_length() - 1
    return n >> g, g


def walk(x, d):
    path, time = [x], 0
    for _ in range(d):
        x, gap = step(x)
        time += gap
        path.append(x)
    return path, time


def cost(pair):
    x, h = pair
    return Fraction(x, 1 << h)


def winners(y, d):
    """Use the adjacent duration bound and check candidates forward."""
    rows = [(y, 0)]
    for i in range(1, d + 1):
        z, h = rows[-1]
        candidates = []
        for ell in range(i - h, 5):
            x = ((z << ell) if ell >= 0 else (z >> -ell)) // 3
            if x % 6 in (1, 5):
                path, time = walk(x, i)
                if path[-1] == y and time == h + ell:
                    candidates.append((x, time))
        rows.append(min(candidates, key=cost))
    return rows


def inverse(y, d):
    """Independently recurse over last gaps by the offset bound."""
    if d == 0:
        return (y, 0)
    rows = []
    for g in range(1, d + 4):
        if (y << g) % 9 in (4, 7):
            x, h = inverse(((y << g) - 1) // 3, d - 1)
            rows.append((x, h + g))
    return min(rows, key=cost)


def tests(q, d):
    u = (q - 1) // 12
    p = 64 * u + 5 if u % 3 == 2 else 16 * u + 1
    path, _ = walk(q, d)
    z, y = path[1], path[-2]
    rows = winners(y, d)
    (a, h), (b, k), (c, t) = rows[:-4:-1]
    direct = (a, b, c) == (p, q, z) and step(q)[1] in (2, 3, 4)
    by_time = b == q and h - k in (2, 4) and k - t in (2, 3, 4)
    if direct != by_time or step(p) not in ((q, 2), (q, 4)):
        raise ValueError((q, d, rows))
    basic = direct and y > 1
    return basic, basic and len(set(path)) == d + 1


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    end = 4 if args.quick else 9
    print(f'Checking q through 1200 to depth {end}.')
    depth = 3 if args.quick else 6
    check.check(
        'last gaps versus duration search',
        all(
            winners(y, depth) == [inverse(y, d) for d in range(depth + 1)]
            for y in range(1, 64)
            if y % 6 in (1, 5)
        ),
    )
    check.check(
        'all repeated visits to one',
        winners(1, end) == [(1, 2 * d) for d in range(end + 1)],
    )
    check.check(
        'three fours ending at the terminal',
        winners(187, 3) == [(187, 0), (997, 4), (5317, 8), (28357, 12)],
    )
    for a, u in ((2, 187), (4, 443)):
        x = ((12 * u + 1) * (1 << a) - 1) // 3
        path, h = walk(x, 4)
        other, t = walk(u, 4)
        check.check(
            f'fourth return after {a},4,4',
            [step(v)[1] for v in path[:3]] == [a, 4, 4]
            and [step(v)[1] for v in other[:3]] == [1, 2, 1]
            and path[-1] == other[-1]
            and h == t + a + 2
            and cost((u, t)) < cost((x, h)),
        )
    counts = (87, 77, 62, 52, 42, 36, 31, 28)
    minima = (13, 25, 37, 37, 37, 49, 109, 109)
    previous = (set(range(13, 1201, 12)),) * 2
    for d in range(2, end + 1):
        passes = {q: tests(q, d) for q in range(13, 1201, 12)}
        current = tuple({q for q in passes if passes[q][i]} for i in range(2))
        check.check(
            f'depth {d} nesting',
            all(new <= old for new, old in zip(current, previous, strict=True)),
        )
        check.check(
            f'depth {d} counts and minima',
            all(len(s) == counts[d - 2] and min(s) == minima[d - 2] for s in current),
        )
        check.check(f'depth {d} witness', all(tests(1 + 6 * 4 ** (d - 1), d)))
        previous = current
    check_windows(check, winners)
    check_products(check, tests, args.quick)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
