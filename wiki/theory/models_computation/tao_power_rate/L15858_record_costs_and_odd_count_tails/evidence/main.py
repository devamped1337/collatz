"""Check loss crossings, rotated classes, and record cuts for small inputs.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15858_record_costs_and_odd_count_tails/evidence/main.py
Uses exact Python integers and the shared evidence tools. Allow a few seconds.
The finite checks do not bound any asymptotic error or verify the inputs.
"""

from collections import Counter

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1 if x % 2 else x) // 2


def check_cutoffs(m, phase, width, check):
    """Compare U with the first crossing in shortcut time, then double."""
    # The mantissa is phase/8. The three intervals include their left ends.
    length, deficit = (5, 3) if phase < 9 else (3, 2) if phase < 12 else (1, 1)
    moduli = (1, 3, 5, 9, 15)
    previous = Counter()
    crossings = pivots = classes = 0
    for b in range(m, m + width + 1):
        n = m + b
        top, bottom = phase << n, 8 * 3**m
        losses = Counter()
        signed = Counter()
        initial = Counter()
        even = Counter()
        for x in range(1, top // bottom + 1):
            u = x
            for _ in range(m):
                u = (3 * u + (u & -u)) // 2
            removed = 8 * u > phase << b
            y, j, cross = x, 0, None
            record_top, record_bottom, site = 1, 1, x
            for i in range(n + 1):
                power = 3**j
                if (record_bottom << i) > record_top * power:
                    record_top, record_bottom, site = 1 << i, power, y
                if y % 2 and j < m and cross is None:
                    if (bottom * (3 * y + 1) << i) > 3 * top * power:
                        cross = i
                        scaled = top * record_bottom
                        unit = bottom * record_top
                        check.check(
                            f'crossing record {m}, {b}, {phase}, {x}',
                            (bottom * y << i) <= top * power
                            and site * unit <= scaled <= (site + n + 1) * unit,
                        )
                        crossings += 1
                if i == n - length and j == m - deficit and y == 1:
                    check.check(
                        f'arrival pivot {m}, {b}, {phase}, {x}',
                        removed and cross == i,
                    )
                    pivots += 1
                j += y % 2
                y = step(y)
            check.check(f'loss {m}, {b}, {phase}, {x}', removed == (cross is not None))
            sign = 1 if x % 2 else -1
            for q in moduli:
                key = q, x % q
                initial[key] += sign
                if removed:
                    losses[key] += 1
                    even[key] += x % 2 == 0
                else:
                    signed[key] += sign
        if b > m:
            for q in moduli:
                for a in range(q):
                    key = q, (2 * a) % q
                    before = previous[q, a]
                    check.check(
                        f'doubling {m}, {b}, {phase}, {q}, {a}',
                        even[key] == before
                        and signed[key] == initial[key] + 2 * before - losses[key]
                        and abs(initial[key]) <= 1,
                    )
                    classes += 1
        previous = losses
    return crossings, pivots, classes


def check_tail(h, check):
    """Take the smallest dyadic cutoff containing x and test both record cuts."""
    rows = first = penalties = 0
    for x in range(1, (1 << h) + 1):
        sites, counts = [x], [0]
        for _ in range(h):
            counts.append(counts[-1] + sites[-1] % 2)
            sites.append(step(sites[-1]))
        if 2 * counts[-1] >= h:
            continue
        bound = 1 << (x - 1).bit_length()
        powers = [3**j for j in counts]
        cut = next((i for i in range(h + 1) if 1 << i >= bound * powers[i]), None)
        end = sites.index(1) if 1 in sites else h
        # Test the penalty at every pre-visit cut, even if the first
        # record reaching the cutoff is itself on the cycle.
        for r in range(end):
            w = counts[end] - counts[r]
            if w:
                remaining = counts[-1] - counts[r]
                check.check(
                    f'penalty {h}, {x}, {r}',
                    (1 << (end - r)) <= sites[r] << (2 * w)
                    and (6**w << (h - r)) <= (sites[r] * 5**w << (2 * remaining)),
                )
                penalties += 1
        for j in range(max(1, counts[-1]), (h - 1) // 2 + 1):
            label = h, j, x
            check.check(f'lower edge {label}', x >= 1 << (h - 2 * j))
            rows += 1
            if cut is None:
                # The last record before the cutoff stays above the final height.
                r = max(range(h + 1), key=lambda i: powers[h] // powers[i] << i)
                unit = 1 << r
                check.check(
                    f'maximum {label}',
                    (3**j << r) >= powers[r] << h,
                )
                check.check(
                    f'maximum site {label}',
                    3 * sites[r] * unit <= 3 * bound * powers[r] + h * unit,
                )
                continue
            r = cut
            k = counts[r]
            check.check(
                f'first attainment {label}',
                (1 << r) < 2 * bound * powers[r]
                and 3 * sites[r] <= 3 + h
                and 1 << (h - r) <= sites[r] << (2 * (j - k)),
            )
            first += 1
    for j in range(1, (h + 1) // 2):
        y = 1 << (h - 2 * j)
        count = 0
        for _ in range(h):
            count += y % 2
            y = step(y)
        check.check(f'edge attained {h}, {j}', y == 1 and count == j)
    return rows, first, penalties


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    width, depth = (4, 8) if args.quick else (7, 13)
    cutoffs = [
        check_cutoffs(m, phase, width, check)
        for m in (4, 5, 7)
        for phase in (8, 9, 11, 12, 15)
    ]
    tails = [check_tail(h, check) for h in range(3, depth + 1)]
    counts = tuple(
        sum(col) for data in (cutoffs, tails) for col in zip(*data, strict=True)
    )
    print('Crossings, pivots, classes, tail rows, first records, penalties', counts)
    expected = (
        (1046, 534, 1980, 300, 55, 874)
        if args.quick
        else (3188, 1728, 3465, 14092, 428, 78013)
    )
    check.check('complete grid and controls', counts == expected)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
