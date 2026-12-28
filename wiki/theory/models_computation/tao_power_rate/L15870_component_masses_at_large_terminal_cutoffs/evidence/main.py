"""Check the two cutoff conventions, early crossings and reflected mass.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15870_component_masses_at_large_terminal_cutoffs/evidence/main.py
Full uses starts through 1024, lengths through 12 and allowances through 4.
Quick uses 128, 6 and 2. Both take seconds or less with Python integers and
the repository tools. No asymptotic comparison or component density is tested.
"""

from collections import Counter
from math import comb

from tools import Checker, evidence_parser


def terminal(x):
    while x % 2 == 0 and x & (x - 1):
        x = (3 * x + (x & -x)) // 4
    return x


def triples(x, depth):
    excess = peak = 0
    for _ in range(depth):
        if x % 2:
            x = (3 * x + 1) // 2
            excess += 1
        else:
            x //= 2
            excess -= 1
        peak = max(peak, excess)
        yield excess, peak, x


def reflected(depth, check):
    alive = Counter({0: 1})
    for i in range(1, depth + 1):
        alive = Counter(
            {h: alive[h + 1] + alive[h - 1] for h in range(i % 2, i + 1, 2)}
        )
        for h, count in alive.items():
            j = (i + h) // 2
            check.check(f'reflection {i}, {h}', count == comb(i, j) - comb(i, j + 1))
        check.check(f'live total at {i}', sum(alive.values()) == comb(i, i // 2))


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    limit, depth, maximum = (128, 6, 2) if args.quick else (1024, 12, 4)
    reflected(depth, check)
    ties = crossings = survivors = 0
    for x in range(1, limit + 1):
        roots = [terminal(x << h) for h in range(maximum + 1)]
        for k, (d, peak, site) in enumerate(triples(x, depth), 1):
            for h, root in enumerate(roots):
                label = f'{x}, {k}, {h}'
                if peak > h:
                    crossings += 1
                    check.check(
                        f'early crossing {label}', root % 2 == 1 and x <= root << k
                    )
                    continue
                survivors += 1
                represented = site << (h - d)
                check.check(f'continuation {label}', terminal(represented) == root)
                check.check(f'size {label}', root <= represented <= x << h)
        for h, root in enumerate(roots):
            if x % 2 and h == 0:
                image = x
            elif x % 2:
                image = terminal(((3 * x + 1) // 2) << (h - 1))
            else:
                image = terminal((x // 2) << (h + 1))
            for cutoff in (2, 3, 8, 11, 32, 64):
                ties += root == cutoff
                check.check(
                    f'cutoff {x}, {h}, {cutoff}',
                    (image < cutoff, image <= cutoff)
                    == (root < cutoff, root <= cutoff),
                )
    check.check('both branches and ties', min(ties, crossings, survivors) > 0)
    print(
        'Starts, cutoff ties, crossings, survivors', (limit, ties, crossings, survivors)
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
