"""Compare the decreasing forest and the shortcut ballot events.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15635_deep_vertices_in_the_decreasing_forest/evidence/main.py
Full checks 1..8192 through 40 steps, quick 1..512 through 20 steps.
Both take a few seconds or less in integer arithmetic. No limit is tested.
"""

from math import comb

from tools import Checker, evidence_parser


def forest(limit):
    roots = [0]
    depths = [0]
    degrees = [0] * (limit + 1)
    for x in range(1, limit + 1):
        parent = x if x % 2 else (3 * x + (x & -x)) // 4
        if parent == x:
            roots.append(x)
            depths.append(0)
        else:
            roots.append(roots[parent])
            depths.append(depths[parent] + 1)
            degrees[parent] += 1
    return roots, depths, degrees


def path(x, length, check):
    """Keep odd departures through the first visit and the observation date."""
    sites = [x]
    odds = [0]
    for _ in range(512):
        if sites[-1] == 1:
            break
        v = sites[-1]
        sites.append((3 * v + 1 if v % 2 else v) // 2)
        odds.append(odds[-1] + v % 2)
    check.check(f'first visit from {x}', sites[-1] == 1)
    first = odds[-1]
    while len(sites) <= length:
        v = sites[-1]
        sites.append(3 - v)
        odds.append(odds[-1] + v % 2)
    return sites, odds, first


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    limit, length = (512, 20) if args.quick else (8192, 40)
    roots, depths, degrees = forest(limit)
    survival = [0] * (length + 1)
    early = deep = 0
    for x in range(1, limit + 1):
        sites, odds, first = path(x, length, check)
        v = roots[x]
        crossing = next((t for t, j in enumerate(odds) if 2 * j > t), None)
        if v % 2:
            check.check(f'odd terminal date {x}', crossing == 2 * depths[x] + 1)
            check.check(f'odd terminal site {x}', sites[2 * depths[x]] == v)
        else:
            check.check(
                f'power terminal depth {x}', crossing is None and first == depths[x]
            )
        for m in range(2, length + 1, 2):
            live = crossing is None or crossing > m
            survival[m] += live
            n = m // 2
            if depths[x] >= n:
                deep += 1
                check.check(f'deep survival {x}, {m}', live)
            elif live:
                early += 1
                future = max(0, first - odds[m])
                check.check(
                    f'early budget {x}, {m}', v % 2 == 0 and odds[m] + future <= n
                )
    for m in range(2, length + 1, 2):
        if 2**m <= limit:
            expected = (limit >> m) * comb(m, m // 2)
            check.check(f'complete parity blocks at {m}', survival[m] == expected)
    branch = single = 0
    for v in sorted(set(roots[1:])):
        if not degrees[v] or 4 * v > 3 * limit:
            continue
        if v % 2:
            single += 1
            check.check(f'odd root degree {v}', degrees[v] == 1)
        else:
            branch += 1
            s = v.bit_length() - 1
            check.check(f'power root degree {v}', degrees[v] == (s - 1) // 2)
    check.check(
        'both root families and early discrepancies',
        min(single, branch, deep, early) > 0,
    )
    check.check('lower length margin', 2**11 < 3**7)
    check.check('upper length margin', 3**46 < 2**73)
    check.check('entropy bound', 354**354 < 2**245 * 65**65 * 289**289)
    print(
        'Starts, deep pairs, early pairs, odd roots, power roots',
        (limit, deep, early, single, branch),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
