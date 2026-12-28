"""Check exact posterior projections on shortcut and fair-prefix samples.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15637_recovering_initial_parity_from_late_sites/evidence/main.py
The default uses all starts through 1024 for 160 steps and prefixes through
12 bits. Quick mode uses 128, 100 and 8. Integer and rational calculations
require only the repository tools and take seconds. No limit is tested.
"""

from collections import Counter, defaultdict
from fractions import Fraction

from tools import Checker, evidence_parser


def step(y):
    return (3 * y + 1 if y % 2 else y) // 2


def posterior(labels, signs):
    totals = Counter(labels)
    signed = Counter()
    for label, sign in zip(labels, signs, strict=True):
        signed[label] += sign
    return {z: Fraction(signed[z], totals[z]) for z in totals}


def compare_projection(check, old, new, signs, label):
    """Compute the two conditional means separately and test the tower law."""
    means = posterior(old, signs)
    projected = posterior(new, [means[z] for z in old])
    check.check(label, projected == posterior(new, signs))


def partitions(check, size, horizon):
    starts = list(range(1, size + 1))
    signs = [(-1) ** x for x in starts]
    sites = starts
    pairs = [(0, x) for x in starts]
    arrivals = {}
    mixed = 0
    for t in range(horizon):
        for x, (d, y) in enumerate(pairs, 1):
            if y == 1:
                arrivals.setdefault(x, (t % 2, d))
        later = [(d + 2 * (y % 2) - 1, step(y)) for d, y in pairs]
        outputs = [y for _, y in later]
        compare_projection(check, sites, outputs, signs, f'site projection at {t}')
        compare_projection(check, pairs, later, signs, f'pair projection at {t}')
        compare_projection(check, later, outputs, signs, f'count removal at {t}')
        mixed += len(set(later)) > len(set(outputs))
        sites, pairs = outputs, later
    check.check('observed every first visit to one', len(arrivals) == size)
    if len(arrivals) < size:
        return
    check.check('site and pair genuinely differ', mixed > 0)
    for x, (d, y) in enumerate(pairs, 1):
        phase, excess = arrivals[x]
        at_two = (horizon - phase) % 2
        check.check(
            f'phase and excess from {x}', (d, y) == (excess + at_two, 1 + at_two)
        )
    print('Starts, dates, dates with extra count information', size, horizon, mixed)


def fair_prefix(check, width):
    """Group a finite restart by its final pair, erasing the prefix height."""
    groups = defaultdict(Counter)
    for word in range(1 << width):
        h = width - 2 * word.bit_count()
        sign = 1 - 2 * (word & 1)
        for y in range(1, 3 + (width - h) // 2):
            d = -h
            for _ in range(3):
                d += 2 * (y % 2) - 1
                y = step(y)
            groups[d, y][h, sign] += 1
    mixed = 0
    for z, counts in groups.items():
        total = counts.total()
        signed = sum(e * count for (_, e), count in counts.items())
        heights = sum(h * count for (h, _), count in counts.items())
        check.check(f'prefix projection at {z}', signed * width == heights)
        check.check(
            f'remaining three steps at {z}', abs(heights + z[0] * total) <= 3 * total
        )
        mixed += len({h for h, _ in counts}) > 1
    return len(groups), mixed


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    size, horizon, width = (128, 100, 8) if args.quick else (1024, 160, 12)
    partitions(check, size, horizon)
    totals = [fair_prefix(check, r) for r in range(1, width + 1)]
    count, mixed = map(sum, zip(*totals, strict=True))
    check.check('restart labels combine prefix heights', mixed > 0)
    print('Restart labels, mixed heights', count, mixed)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
