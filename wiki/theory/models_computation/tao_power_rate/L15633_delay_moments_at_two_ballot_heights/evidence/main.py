"""Check the first-head split and one-step kernel ratios.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15633_delay_moments_at_two_ballot_heights/evidence/main.py
Use rational arithmetic. Split dates through 22 and kernel dates
through 64 reduce to 12 and 20 with --quick. Expect a few seconds
or less. Auxiliary cut sets test the split, not the true head law.
No moment or asymptotic bound is tested.
"""

from collections import Counter
from fractions import Fraction as Q
from math import comb

from tools import Checker, evidence_parser


def shortcut(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def marks(x, steps):
    excess = maximum = 0
    for _ in range(steps):
        excess += 1 if x % 2 else -1
        maximum = max(maximum, excess)
        x = shortcut(x)
    return excess, maximum


def first_rows(cuts, horizon):
    """Reach the cut set for the first time. Retain the site."""
    rows = Counter()
    states = [(z, z) for z in cuts]
    for t in range(horizon + 1):
        children = []
        for z, x in states:
            excess, maximum = marks(x, t)
            if not maximum:
                rows[z, t, -excess] += Q(1, x)
            if 2 * x not in cuts:
                children.append((z, 2 * x))
            if x % 3 == 2 and (2 * x - 1) // 3 not in cuts:
                children.append((z, (2 * x - 1) // 3))
        states = children
    return rows


def split(check, horizon):
    cuts = (1, 5, 7, 11, 13, 15, 17, 21, 27, 85)
    exact = first_rows((1,), horizon)
    rows = first_rows(cuts, horizon)
    combined = Counter()
    allowed = omitted = cells = 0
    for z in cuts:
        x = z
        for r in range(horizon + 1):
            if x == 1:
                break
            x = shortcut(x)
        else:
            continue
        excess, maximum = marks(z, r)
        d = -excess
        for (target, k, j), mass in rows.items():
            if target != z or k + r > horizon:
                continue
            h = j + d
            if maximum + d <= h:
                combined[k + r, h] += mass
                allowed += z != 1
            else:
                omitted += 1
    for t in range(horizon + 1):
        for h in range(t + 1):
            check.check(f'split at {t}, {h}', exact[1, t, h] == combined[t, h])
            cells += 1
    return cells, allowed, omitted


def kernel(t, h):
    if h < 0 or h > t or (t - h) % 2:
        return 0
    j = (t - h) // 2
    return Q(comb(t, j) - (comb(t, j - 1) if j else 0), 2**t)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    horizon, limit = (12, 20) if args.quick else (22, 64)
    cells, allowed, omitted = split(check, horizon)
    ratios = 0
    for t in range(1, limit + 1):
        for h in range(t % 2, t + 1, 2):
            base = kernel(t, h)
            for sign in (-1, 1):
                difference = Q(sign * (t - h * (h + 2)), t * (h + 1))
                check.check(
                    f'ratio at {t}, {h}, {sign}',
                    base > 0 and kernel(t - 1, h + sign) == base * (1 + difference),
                )
                ratios += 1
    totals = cells, allowed, omitted, ratios
    print('Cells, allowed cuts beyond one, omitted cuts, ratios', totals)
    expected = (91, 37, 11, 240) if args.quick else (276, 271, 17, 2176)
    check.check('cut and ratio grids', totals == expected)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
