"""Check the crossing expansion and reversed probabilities for L15878.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15878_fixed_ballot_heights_at_the_critical_size/evidence/main.py
Exact integers and fractions, a few seconds. Add --quick for the first two
dates on each parity. No asymptotic estimate or infinite sum is tested.
"""

from collections import Counter
from fractions import Fraction
from functools import cache

from tools import Checker, evidence_parser


def expansion(anchor, offsets, check):
    """Choose the log offset to put (anchor, 1) exactly on V=0."""

    @cache
    def cutoff(s, height):
        return Fraction(
            2 ** (12 + s) * 3 ** ((anchor + 1) // 2),
            2**anchor * 3 ** ((s + height) // 2),
        )

    def interior(s, height):
        return cutoff(s, height) >= 2 ** (11 + height)

    @cache
    def masses(s, height):
        size = cutoff(s, height)
        counts = Counter()
        for y in range(1, int(size) + 1):
            excess = peak = 0
            for _ in range(s):
                if y % 2:
                    excess += 1
                    y = (3 * y + 1) // 2
                else:
                    excess -= 1
                    y //= 2
                peak = max(peak, excess)
                if peak > height:
                    break
            if peak <= height:
                h = height - excess
                counts[h, 'all'] += 1
                if y in (1, 4, 5, 7):
                    counts[h, 'selected'] += 1
        return Counter({k: n / size for k, n in counts.items()})

    def reverse(p, s, height):
        states = Counter({height: Fraction(1)})
        for i in range(s + 1, p + 1):
            earlier = Counter()
            for k, mass in states.items():
                for j in (k - 1, k + 1):
                    if j >= 0 and interior(i, j):
                        earlier[j] += mass * Fraction(j + 1, 2 * (k + 1))
            states = earlier
        return states[0] * (height + 1) * 2 ** (p - s)

    cells = stops = 0
    for offset in offsets:
        p = anchor + offset
        paths = Counter({0: 1})
        total = Counter()
        for s in range(p, -1, -1):
            children = Counter()
            for height, n in paths.items():
                cells += 1
                check.check(
                    f'reversal at {p}, {s}, {height}', n == reverse(p, s, height)
                )
                row = masses(s, height).copy()
                if interior(s, height):
                    for k in (height - 1, height + 1):
                        if k >= 0:
                            children[k] += n
                            for key, weight in masses(s - 1, k).items():
                                row[key] -= weight / 2
                else:
                    stops += 1
                    check.check(
                        f'boundary at {p}, {s}, {height}',
                        height > 0 and cutoff(s, height) >= 2 ** (9 + height),
                    )
                for key, weight in row.items():
                    total[key] += n * weight / 2 ** (p - s)
            paths = children
        check.check(f'counts at {p}', total == masses(p, 0))
    return cells, stops


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    offsets = (1, 5) if args.quick else (1, 5, 9)
    rows = [expansion(anchor, offsets, check) for anchor in (61, 62)]
    expected = (16, 6) if args.quick else (33, 12)
    check.check('crossing grid', rows == [expected, expected])
    print('Cells and stops on each parity', rows)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
