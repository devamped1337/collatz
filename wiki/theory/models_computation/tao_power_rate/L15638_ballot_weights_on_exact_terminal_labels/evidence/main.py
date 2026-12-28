"""Check the two ends of a ballot bridge and future terminal classes.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15638_ballot_weights_on_exact_terminal_labels/evidence/main.py
Check all words of lengths 6 through 15 and starts through 1024 for 120
steps. Quick mode uses lengths 6 through 10, 128 starts and 90 steps.
Integer arithmetic and repository tools only. Both runs take seconds.
The comparison in the limit is not tested.
"""

from collections import defaultdict
from math import comb

from tools import Checker, evidence_parser


def bridges(check, t):
    """Keep the last two bits and enumerate the remaining prefixes."""
    groups = defaultdict(list)
    for word in range(1 << t):
        h = low = 0
        for i in range(t):
            h += 1 - 2 * ((word >> i) & 1)
            low = min(low, h)
            if i == 1:
                first = h
        if h <= 4:
            continue
        last = word >> (t - 2)
        # Require both reverse sums to exceed log2(5/4).
        if last & 2 or 4 * 4 <= 5 * 3 ** last.bit_count():
            continue
        groups[h, last].append((first, low))
    length = t - 2
    for (h, last), entries in groups.items():
        height = h - 2 + 2 * last.bit_count()
        count = len(entries)
        first = sum(a for a, _ in entries)
        alive = sum(b >= 0 for _, b in entries)
        check.check(
            f'prefix count at {t}, {h}, {last}',
            count == comb(length, (length + height) // 2),
        )
        check.check(
            f'first two bits at {t}, {h}, {last}', first * length == 2 * height * count
        )
        check.check(
            f'reflection at {t}, {h}, {last}',
            alive * (length + height + 2) == 2 * (height + 1) * count,
        )
    return len(groups)


def label_test(check, size, horizon, m):
    """Replay each path, then recompute later survival from the label alone."""
    classes = defaultdict(list)
    for x in range(1, size + 1):
        d = high = 0
        y = x
        for _ in range(m):
            d += 2 * (y % 2) - 1
            high = max(high, d)
            y = (3 * y + 1 if y % 2 else y) // 2
        classes[d, y].append((x, high == 0))

    def discrepancy(x):
        y = x
        d = high = 0
        for t in range(horizon + 1):
            if t >= m:
                yield (1 - d) * (high == 0) - 2 * (-1) ** x * max(1 - d, 0)
            d += 2 * (y % 2) - 1
            high = max(high, d)
            y = (3 * y + 1 if y % 2 else y) // 2

    mixed = 0
    for (d, y), group in classes.items():
        alive = sum(flag for _, flag in group)
        mixed += 0 < alive < len(group)
        sign = sum((-1) ** x for x, _ in group)
        rows = [discrepancy(x) for x, _ in group]
        high = d
        actual = []
        expected = []
        for values in zip(*rows, strict=True):
            actual.append(sum(values))
            expected.append(max(1 - d, 0) * (alive * (high <= 0) - 2 * sign))
            d += 2 * (y % 2) - 1
            high = max(high, d)
            y = (3 * y + 1 if y % 2 else y) // 2
        check.check(f'future row at {m} from {group[0][0]}', actual == expected)
    return len(classes), mixed


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    size, horizon, depth = (128, 90, 10) if args.quick else (1024, 120, 15)
    count = sum(bridges(check, t) for t in range(6, depth + 1))
    check.check('nonempty bridge sample', count > 0)
    rows = [label_test(check, size, horizon, m) for m in (4, 12, 30, 60)]
    classes, mixed = map(sum, zip(*rows, strict=True))
    check.check('classes combine survival statuses', mixed > 0)
    print('Bridges, classes, mixed classes', count, classes, mixed)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
