"""Check terminal records and two counts of each live stop.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15634_the_distribution_of_the_decreasing_terminal/evidence/main.py
The full run uses starts 1..1024 and durations 1..16, quick 1..128 and 1..10.
Both take a few seconds or less using integers and fractions. No limit is tested.
"""

from collections import Counter
from fractions import Fraction as Q
from math import comb

from tools import Checker, evidence_parser


def terminal(x):
    while x % 2 == 0 and x & (x - 1):
        x = (3 * x + (x & -x)) // 4
    return x


def records(x, check):
    """Compare shortcut arrivals with direct descent, including ties."""
    site = x
    product = Q(1)
    excess = peak = odds = count = 0
    for t in range(513):
        if site == 1:
            break
        if site % 2:
            if excess == peak:
                check.check(f'record {x}, {t}', terminal(x << peak) == site)
                count += 1
            product *= Q(3 * site, 3 * site + 1)
            odds += 1
            site = (3 * site + 1) // 2
            excess += 1
        else:
            site //= 2
            excess -= 1
        peak = max(peak, excess)
        check.check(f'product {x}, {t}', site * product == Q(x * 3**odds, 2 ** (t + 1)))
        check.check(
            f'allowance {x}, {t}',
            terminal(x << peak) == terminal(site << (peak - excess)),
        )
    check.check(f'arrival from {x}', site == 1)
    for h in (peak, peak + 1):
        j = h - excess
        check.check(f'phase {x}, {h}', x << h == (1 << j) * Q(4, 3) ** odds * product)
        check.check(f'power {x}, {h}', terminal(x << h) == 1 << j)
    return count


def stops(ratio, depth):
    """Count live first stops by forward branching using the size ratio."""
    frontier = Counter({(0, ratio): 1})
    result = Counter()
    for t in range(1, depth + 1):
        following = Counter()
        for (h, size), count in frontier.items():
            for step, multiplier in ((1, 1), (-1, 3)):
                if h + step < 0:
                    continue
                new = multiplier * size / 2
                if new <= 1:
                    result[t, h + step] += count
                else:
                    following[h + step, new] += count
        frontier = following
    return result


def reversed_stops(ratio, depth, check):
    """At each possible date enumerate suffixes from the final height."""
    result = Counter()
    for t in range(1, depth + 1):
        for h in range(t % 2, t + 1, 2):
            odds = (t - h) // 2
            size = ratio * 3**odds / 2**t
            if not Q(1, 2) < size <= 1:
                continue
            alive = Counter({h: 1})
            for j in range(1, t + 1):
                earlier = Counter()
                for current, count in alive.items():
                    for previous in (current - 1, current + 1):
                        if previous < 0:
                            continue
                        odd = (j - h + previous) // 2
                        if size * 2**j > 3**odd:
                            earlier[previous] += count
                alive = earlier
            ballot = comb(t, odds) - (comb(t, odds - 1) if odds else 0)
            check.check(f'reflection bound {ratio}, {t}, {h}', alive[0] <= ballot)
            if alive[0]:
                result[t, h] = alive[0]
    return result


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    limit, depth = (128, 10) if args.quick else (1024, 16)
    count = sum(records(x, check) for x in range(1, limit + 1))
    rows = words = ties = 0
    for ratio in (Q(4, 3), Q(2), Q(17, 8), Q(8, 3), Q(4), Q(64, 9), Q(12)):
        forward = stops(ratio, depth)
        check.check(
            f'live stops at ratio {ratio}',
            forward == reversed_stops(ratio, depth, check),
        )
        rows += len(forward)
        words += sum(forward.values())
        ties += sum(ratio * 3 ** ((t - h) // 2) == 2**t for t, h in forward)
    check.check('records and exact cutoff ties occur', count > 0 and ties > 0)
    print(
        'Starts, records, live stop rows, words, tie rows',
        (limit, count, rows, words, ties),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
