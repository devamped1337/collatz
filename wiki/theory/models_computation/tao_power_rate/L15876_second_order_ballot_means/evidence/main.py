"""Check the negative gap, tilted heads, and splitting the ballot score.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15876_second_order_ballot_means/evidence/main.py
Use integers on negative initial intervals through date 52 and positive
starts through 2048, reduced to 32 and 256 with --quick. Expect a few
seconds or less. No asymptotic or unvisited path is tested.
"""

from math import isqrt

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def terminal(x):
    while x % 2 == 0:
        low = x & -x
        if x == low:
            return low.bit_length() - 1
        x = (3 * x + low) // 4
    return 0


def score(excess, h):
    if max(excess) > h:
        return 0
    return 1 + h - excess[-1]


def check_negative(check, last):
    cases = 0
    for p in range(1, last + 1):
        # All x below the open upper end 2^(gamma (p+1)).
        for x in range(1, isqrt(4 ** (p + 1) // 3 ** (p + 1)) + 1):
            cases += 1
            y = -x
            excess = maximum = 0
            for _ in range(p):
                excess += 2 * (y % 2) - 1
                maximum = max(maximum, excess)
                y = step(y)
            check.check(f'negative crossing at {p}, {x}', maximum > 0)
    print('Negative starts with dates', cases)
    return cases


def check_start(check, x):
    path = [x]
    for _ in range(512):
        if path[-1] == 1:
            break
        path.append(step(path[-1]))
    if path[-1] != 1:
        raise ValueError(f'no visit through date 512 at {x}')
    arrival = len(path) - 1
    path.extend([2, 1, 2, 1])
    after = next(i + 1 for i, y in enumerate(path) if y % 2)
    tilted = [y**128 << i for i, y in enumerate(path)]
    first = min(range(len(path)), key=tilted.__getitem__)
    cut = min(range(after, len(path)), key=tilted.__getitem__)
    z = path[cut]
    check.check(f'fertile at {x}', z % 2 == 1 and z % 3 != 0 and z <= 2 * x)
    check.check(f'exception at {x}', (first != cut) == (first == after - 1))
    if x % 2 and first > 0:
        check.check(
            f'strict arrival at {x}',
            cut == first and all(t > tilted[cut] for t in tilted[:cut]),
        )

    excess = [0]
    for y in path[:-1]:
        excess.append(excess[-1] + 2 * (y % 2) - 1)
    value = terminal(x)
    late = [score(excess[: t + 1], 0) for t in (arrival + 1, arrival + 2)]
    check.check(f'late pair at {x}', sum(late) == 2 * value + (value > 0))

    killed = 0
    for cut in sorted({after, cut}):
        peak = max(excess[: cut + 1])
        high = max(excess)
        for h in sorted({peak, high}):
            for t in sorted({cut, max(cut, arrival), arrival + 2, arrival + 3}):
                full = score(excess[: t + 1], h)
                remaining = h - excess[cut]
                tail = [d - excess[cut] for d in excess[cut : t + 1]]
                delta = score(tail, remaining) - 1 - remaining
                check.check(
                    f'split at {x}, {t}, {h}', full - 1 - h == -excess[cut] + delta
                )
                killed += full == 0
                if h == high and t >= arrival:
                    check.check(
                        f'phase at {x}, {t}',
                        delta == excess[cut] - excess[arrival] - (path[t] == 2),
                    )
    return killed


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    last, upper = (32, 256) if args.quick else (52, 2048)
    print('Last negative date and largest positive start', last, upper)
    negative = check_negative(check, last)
    check.check('negative grid', negative == (835 if args.quick else 15236))
    killed = sum(check_start(check, x) for x in range(1, upper + 1))
    print('Killed scores after the cut', killed)
    check.check('a killed continuation occurs', killed > 0)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
