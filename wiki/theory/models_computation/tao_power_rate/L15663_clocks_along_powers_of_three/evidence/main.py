"""Check actual minimum and visit records, run capacities and positive jumps.

Only the standard library and repository evidence helpers are needed.
From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15663_clocks_along_powers_of_three/evidence/main.py
The full sample uses 128 exponents and --quick uses 48. Both take a
few seconds or less. These are exact finite tests, not distribution tests.
"""

from itertools import groupby, pairwise

from tools import Checker, evidence_parser

Record = tuple[int, int, int]


def trajectory(n: int, j: int) -> list[Record]:
    """Compute through the first visit to one, with a finite test budget."""
    x = 3**j * n
    count = j
    records = []
    for t in range(8193):
        records.append((x, t, count))
        if x == 1:
            break
        count += x % 2
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return records


def compare(paths: list[list[Record]], records: list[Record | None], date: int) -> bool:
    """Check constancy after deletion and the exact count of windows."""
    classes = [path[date] for path in paths]
    runs = [
        list(group) for _, group in groupby(range(len(paths)), key=classes.__getitem__)
    ]
    deleted = {i for i, row in enumerate(records) if row is not None and row[1] < date}
    changes = sum(a != b for a, b in pairwise(records))
    if changes > len(runs) - 1 + 2 * len(deleted):
        return False
    for run in runs:
        if len({records[i] for i in run if i not in deleted}) > 1:
            return False
    for width in (0, 1, 3, 6):
        # Use target 2j, so K = 1 + width.
        k = 1 + width
        excess = sum(max(0, len(run) - k) for run in runs)
        windows = sum(
            len(set(classes[i : i + k + 1])) == 1 for i in range(len(paths) - k)
        )
        if windows != excess:
            return False
        fits = sum(
            row is not None and abs(row[2] - 2 * j) <= width
            for j, row in enumerate(records, 1)
        )
        if fits > min(k * len(runs), len(paths) - excess) + len(deleted):
            return False
        for run in runs:
            midpoint = run[0] + run[min(len(run), k) - 1] + 2
            if sum(abs(2 * (i + 1) - midpoint) <= width for i in run) != min(
                k, len(run)
            ):
                return False
    return True


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    size = 48 if args.quick else 128
    print('Exponents per multiplier', size)
    for n in (1, 5):
        paths = [trajectory(n, j) for j in range(1, size + 1)]
        if not check.check(
            f'reach one within budget at n={n}', all(p[-1][0] == 1 for p in paths)
        ):
            continue
        # Once at one, every later tilted size is strictly larger.
        minima = [min(path, key=lambda row: row[0] ** 16 << row[1]) for path in paths]
        visits = [next((row for row in path if row[0] == 7), None) for path in paths]
        check.check(
            f'both hits and misses of seven at n={n}', 0 < visits.count(None) < size
        )
        for date in (4, 8, 12):
            # Continue paths that end at one before the comparison date.
            for path in paths:
                while len(path) <= date:
                    x, t, k = path[-1]
                    path.append((3 - x, t + 1, k + x % 2))
            check.check(
                f'minimum records at n={n}, date={date}', compare(paths, minima, date)
            )
            check.check(
                f'visit records at n={n}, date={date}', compare(paths, visits, date)
            )
        jumps = [b[2] - a[2] for a, b in pairwise(minima) if b[2] > a[2]]
        check.check(
            f'positive increments at n={n}',
            sum(jumps) >= size - minima[0][2]
            and len(jumps) * sum(g * g for g in jumps) >= sum(jumps) ** 2,
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
