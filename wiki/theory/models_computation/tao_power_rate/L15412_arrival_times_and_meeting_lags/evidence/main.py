"""Compare first meetings and check the stopped count processes on fair bits.

Use uv run --no-sync python and this file from the repository root.
The full run checks starts through 2048 and 12 fair bits. Add --quick
for starts through 128 and 10 bits. Both take a few seconds or less.
These exact checks give no test of a Brownian limit or of escape.
"""

from collections import Counter

from tools import Checker, evidence_parser


def shortcut(y):
    return (3 * y + 1) // 2 if y % 2 else y // 2


def ordinary(y):
    return 3 * y + 1 if y % 2 else y // 2


def first_site(rows, step):
    for t in range(401):
        if len(set(rows)) == 1:
            return t
        rows = [step(y) for y in rows]
    return None


def check_meetings(limit, check):
    totals = []
    errors = []
    for shifts in [(0, 1), (0, 1, 2), (0, 2, 7)]:
        total = 0
        for x in range(1, limit + 1):
            starts = [x + k for k in shifts]
            rows = [(y, 0) for y in starts]
            for t in range(201):
                if len(set(rows)) == 1:
                    total += 1
                    j = rows[0][1]
                    if (
                        first_site(starts, shortcut) != t
                        or first_site(starts, ordinary) != t + j - 1
                    ):
                        errors.append((x, shifts, t, j))
                    break
                rows = [(shortcut(y), j + y % 2) for y, j in rows]
        totals.append(total)
    expected = [43, 12, 4] if limit == 128 else [777, 279, 92]
    check.check(
        'families with counted agreement by 200', totals == expected, str(totals)
    )
    check.check('first simultaneous dates on both clocks', not errors, str(errors[:1]))


def check_signs(k, depth, check):
    # The starts x and x+2^a agree through the first a low bits.
    # At date a the two choices must give opposite signs on the same axis.
    signs = {}
    errors = []
    move = hold = absorbed = 0
    gap_sq = sum_sq = mixed = 0
    for x in range(1, 2**depth + 1):
        y, z = x, x + k
        gap = centered = 0
        for a in range(depth):
            if gap == 0 and y == z:
                absorbed += 1
                break
            delta = z % 2 - y % 2
            increment = z % 2 + y % 2 - 1
            key = a, x % 2**a
            signs.setdefault(key, Counter())[delta, increment] += 1
            gap += delta
            centered += increment
            move += delta != 0
            hold += increment != 0
            y, z = shortcut(y), shortcut(z)
        gap_sq += gap**2
        sum_sq += centered**2
        mixed += gap * centered

    for key, pair in signs.items():
        if set(pair) not in ({(-1, 0), (1, 0)}, {(0, -1), (0, 1)}) or set(
            pair.values()
        ) != {2 ** (depth - key[0] - 1)}:
            errors.append((key, pair))
    check.check(
        f'predictable axis and two signs at shift {k}', not errors, str(errors[:1])
    )
    check.check(
        f'stopped variances and cross moment at shift {k}',
        (gap_sq, sum_sq, mixed) == (move, hold, 0) and min(move, hold, absorbed) > 0,
        str((gap_sq, sum_sq, mixed, move, hold, absorbed)),
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    check_meetings(128 if args.quick else 2048, check)
    for k in [1, 2, 7]:
        check_signs(k, 10 if args.quick else 12, check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
