"""Check the marked arrival expansion and the lap tests of L15879.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15879_strict_returns_and_discounted_delay/evidence/main.py
Both modes take seconds and use integers and fractions. Add --quick for
shorter paths. No extra cycle, series criterion, or limit is checked.
"""

from collections import Counter
from fractions import Fraction
from itertools import accumulate, product
from math import comb

from tools import Checker, evidence_parser


def arrivals(z, depth, check):
    """Add predecessors, then replay forward and compare the reflected sum."""

    # Keep the atom at zero, the cut at 1/8, a half-open interval and the full row.
    previous = [Counter() for _ in range(4)]
    sources = [[] for _ in previous]
    states = [(z, 0, 0, Fraction(0))]
    rows = total = 0
    for t in range(depth + 1):
        current = [Counter() for _ in previous]
        direct = [Counter() for _ in previous]
        children = []
        for y, k, peak, offset in states:
            total += 1
            scale = Fraction(3**k, 2**t)
            x = y
            d = high = 0
            for _ in range(t):
                if x % 2:
                    x = (3 * x + 1) // 2
                    d += 1
                else:
                    x //= 2
                    d -= 1
                high = max(high, d)
            mark = z - scale * y
            check.check(
                f'offset and maximum at {z}, {t}, {y}',
                (x, d, high, mark) == (z, 2 * k - t, peak, offset) and 0 <= mark < 8,
            )
            for index, keep in enumerate(
                (mark == 0, 8 * mark <= 1, 1 < 8 * mark <= 4, True)
            ):
                if keep:
                    current[index][2 * k - t, peak] += scale
                    if high == 0:
                        direct[index][-d] += scale

            children.append((2 * y, k, max(0, peak - 1), offset))
            if y % 3 == 2:
                parent = (2 * y - 1) // 3
                if parent**16 > z**16 * 2 ** (t + 1):
                    children.append((parent, k + 1, peak + 1, offset + scale / 2))
        states = children

        for index, row in enumerate(current):
            error = row.copy()
            for (d, peak), mass in previous[index].items():
                error[d - 1, max(0, peak - 1)] -= mass / 2
                error[d + 1, peak + 1] -= mass / 2
            sources[index].extend(
                (t, d, peak, mass) for (d, peak), mass in error.items() if mass
            )
            for height in range(t % 2, t + 1, 2):
                predicted = 0
                for length, d, peak, mass in sources[index]:
                    n = t - length
                    h = height + d
                    if peak <= h <= n:
                        k = (n - h) // 2
                        paths = comb(n, k) - (comb(n, k - 1) if k else 0)
                        predicted += paths * mass / 2**n
                rows += 1
                check.check(
                    f'signed sum at {z}, {t}, {height}, {index}',
                    predicted == direct[index][height],
                )
        previous = current
    return total, rows


def cuts(depth, check):
    """Check the relative size and count conversion on finite middle words."""

    tested = 0
    for n in range(2, depth + 1, 2):
        for y in range(1, 2**n + 1):
            path = [y]
            d = 0
            for _ in range(n):
                x = path[-1]
                if x % 2:
                    path.append((3 * x + 1) // 2)
                    d += 1
                else:
                    path.append(x // 2)
                    d -= 1
                if d > 0:
                    break
            if d != 0 or path[-1] % 2 == 0:
                continue
            tested += 1
            t = min(range(n + 1), key=lambda i: path[i] ** 16 * 2**i)
            z = path[t]
            strict = [
                j
                for j, v in enumerate(path)
                if all(u**16 > v**16 * 2 ** (j - i) for i, u in enumerate(path[:j]))
                and all(2**i * u**16 >= v**16 for i, u in enumerate(path[j:]))
            ]
            check.check(f'unique cut at {y}, {n}', strict == [t])
            offset = Fraction(0)
            for u in path[:t]:
                offset = (3 * offset + 1) / 2 if u % 2 else offset / 2
            slope = Fraction(3 ** sum(u % 2 for u in path[t:-1]), 2 ** (n - t))
            weight = Fraction(3 ** sum(u % 2 for u in path[:t]), 2**t)
            size = Fraction(2 ** (n + 2), 3 ** (n // 2 + 1))
            check.check(
                f'size at {y}, {n}',
                2 * y / size == Fraction(3, 2) * (z - offset) * slope
                and 1 / size == Fraction(3, 4) * slope * weight,
            )
    return tested


def laps(depth, check):
    """Test the record and drawdown conditions on words, without assuming a cycle."""

    words = tests = 0
    for period in range(1, depth + 1):
        for word in product((-1, 1), repeat=period):
            delta = sum(word)
            if delta <= 0 or 3 ** word.count(1) >= 2**period:
                continue
            words += 1
            records = 0
            for i, sign in enumerate(word):
                if sign < 0:
                    continue
                arc = word[i:] + word[:i]
                if min(accumulate(reversed(arc))) < 0:
                    continue
                records += 1
                for prefix in ((), (-1,), (1, -1, -1, -1), (-1, 1, 1)):
                    drawdown = max(accumulate(prefix, initial=0)) - sum(prefix)
                    for count in range(1, 5):
                        heights = list(accumulate(prefix + count * arc, initial=0))
                        check.check(
                            f'laps at {word}, {i}, {prefix}, {count}',
                            (max(heights) == heights[-1])
                            == (count * delta >= drawdown),
                        )
                        tests += 1
            check.check(f'records for {word}', records == delta)
    return words, tests


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    depth, middle, period = (10, 8, 7) if args.quick else (20, 14, 11)
    paths = rows = 0
    for target in (1, 2, 3, 5, 17, 41, 99, 2**120 + 1):
        count, cells = arrivals(target, depth, check)
        paths += count
        rows += cells
    starts = cuts(middle, check)
    words, tests = laps(period, check)
    totals = (paths, rows, starts, words, tests)
    expected = (380, 1152, 4, 45, 720) if args.quick else (6981, 3872, 304, 899, 18640)
    check.check('finite grid', totals == expected)
    print('Arrivals, rows, cuts, words, lap tests', *totals)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
