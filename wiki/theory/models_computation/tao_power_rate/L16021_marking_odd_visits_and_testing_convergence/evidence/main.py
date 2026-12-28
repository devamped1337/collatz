"""Check finite mark laws, the changed cycle, and the high stamp formula.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16021_marking_odd_visits_and_testing_convergence/evidence/main.py
Use integers for marks, tilt comparisons, and stamps on both maps.
Full mode uses the first 1024 odd starts for stamps and 64 for mark
schedules. Quick mode takes 64 and 8, respectively. Both include 1201.
Expect a few seconds or less. The checks give no asymptotic estimate.
"""

from __future__ import annotations

from functools import cache
from itertools import accumulate, product
from math import comb, prod

from tools import Checker, evidence_parser


def step(x: int, changed: bool) -> int:
    """Apply one shortcut."""
    if x % 2:
        x = 3 * x + (35 if changed and x == 1201 else 1)
    return x // 2


def odds(x: int, changed: bool, length: int) -> list[int]:
    """List odd sites including the start."""
    path = []
    for _ in range(length):
        path.append(x)
        x = step(x, changed)
        while not x % 2:
            x //= 2
    return path


@cache
def cut(x: int, changed: bool, a: int, b: int) -> tuple[int, int]:
    """Minimize 2^(a*t) times the b-th power, keeping the first minimum."""
    t = count = depth = 0
    best, head = x**b, x
    while 1 << (a * t) < best:
        count += x % 2
        x = step(x, changed)
        t += 1
        value = x**b << (a * t)
        if value < best:
            best, depth, head = value, count, x
    return depth, head


def check_cycle(check: Checker) -> None:
    """Reconstruct the two paths by shortcut iteration."""
    for changed, steps, last, count in ((False, 39, 1, 18), (True, 65, 1201, 41)):
        x = 1201
        path = []
        for _ in range(steps):
            path.append(x)
            x = step(x, changed)
        check.check(f'endpoint after {steps} steps', x == last)
        check.check(f'distinct before {steps}', len(set(path)) == steps)
        check.check(f'odd departures before {steps}', sum(v % 2 for v in path) == count)
        if changed:
            check.check('cycle minimum', min(path) == 1067)
            original = [v for v in path if cut(v, False, 1, 16)[1] == v]
            altered = [v for v in path if cut(v, True, 1, 16)[1] == v]
            check.check('old table gives no marks', not original)
            check.check(
                'new heads on the cycle',
                altered == [1201, 1819, 2047, 3071, 4607, 6911, 10367, 1067],
            )
        else:
            check.check('first visit to one', 1 not in path)


def check_law(check: Checker, denominators: list[int]) -> None:
    """Compare the marked polynomial with all words of one schedule."""
    # Zero denotes an unmarked date. Use one denominator for every date.
    trials = [(int(d > 0), d or 1) for d in denominators]
    n = len(trials)
    scale = prod(b for _, b in trials)
    dates = [[0] * n for _ in trials]
    for word in product((0, 1), repeat=n):
        mass = prod(a if bit else b - a for bit, (a, b) in zip(word, trials))
        rank = 0
        for t, bit in enumerate(word):
            if bit:
                dates[t][rank] += mass
                rank += 1

    row = [scale] + [0] * n
    counts = [row]
    for t, (a, b) in enumerate(trials):
        marked = [a * value // b for value in row]
        check.check(f'date {t}', marked[:-1] == dates[t])
        row = [
            value - loss + gain for value, loss, gain in zip(row, marked, [0, *marked])
        ]
        check.check(f'total after {t}', sum(row) == scale)
        check.check(
            f'log-concavity after {t}',
            all(row[i] ** 2 >= row[i - 1] * row[i + 1] for i in range(1, n)),
        )
        counts.append(row)
    for r in range(1, n):
        variation = sum(abs(date[r - 1] - date[r]) for date in dates)
        maximum = max(row[r] for row in counts)
        check.check(f'variation at rank {r}', variation == 2 * maximum - counts[-1][r])


def check_stamps(check: Checker, changed: bool, x: int, a: int, b: int) -> int:
    """Compare the direct stamp counts and the shifted first visit on one path."""
    path = odds(x, changed, 101)
    i, v = cut(x, changed, a, b)
    visits = [t for t, y in enumerate(path) if not cut(y, changed, a, b)[0]]
    check.check(
        f'first head from {x}', bool(visits) and visits[0] == i and path[i] == v
    )
    stamps = [4 if y == 1 else int(t in visits) for t, y in enumerate(path)]
    totals = list(accumulate(stamps, initial=0))
    date = None
    if 1 in path:
        first = path.index(1)
        before = sum(t < first for t in visits)
        delay = first - i - before // 4
        date = i + delay
        check.check('no changed hit', not changed or 1201 not in path)
    else:
        check.check('miss enters altered cycle', changed and 1201 in path)

    for n in (7, 8, 15, 24, 50, 100):
        for r in range((n + 1) // 8 + 1, (n + 1) // 2 + 2):
            actual = totals[n] < 8 * r <= totals[n + 1]
            predicted = date is not None and date == n + 1 - 2 * r
            check.check(f'stamp {8 * r} at {n} from {x}', actual == predicted)
    return int(date is None)


def main() -> int:
    """Run the finite controls, including a failure under addition."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    starts, schedules, visits = (64, 8, 7) if args.quick else (1024, 64, 9)
    check_cycle(check)
    for changed in (False, True):
        for x in sorted({*range(1, 2 * schedules, 2), 1201}):
            path = odds(x, changed, visits)
            check_law(check, [3 * y + 1 for y in path])
            check_law(
                check,
                [2 if y == 1 else 8 * int(not cut(y, changed, 1, 16)[0]) for y in path],
            )
        for a, b in ((1, 16), (53, 256)):
            selected = sorted({*range(1, 2 * starts, 2), 1201})
            misses = sum(check_stamps(check, changed, x, a, b) for x in selected)
            check.check('altered basin represented', (misses > 0) == changed)
            print(
                'Changed, tilt, starts, altered basin',
                changed,
                (a, b),
                len(selected),
                misses,
            )

    # Multiply the two equally weighted polynomials by 8^11.
    mixed = [comb(10, i) * (4**11 + 7 ** (10 - i)) for i in range(11)]
    check.check('schedule mixture', mixed[0] * mixed[4] > mixed[2] ** 2)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
