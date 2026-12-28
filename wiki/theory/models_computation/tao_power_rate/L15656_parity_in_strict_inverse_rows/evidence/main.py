"""Check strict inverse rows, exact weights, last minima, and unit endings.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15656_parity_in_strict_inverse_rows/evidence/main.py
Integers and rational weights suffice. Both modes take a few seconds or less.
The tests cover finite identities, with no estimate of an asymptotic error.
"""

from collections import defaultdict
from fractions import Fraction as Q
from math import comb

from tools import Checker, evidence_parser


def minimum(y):
    """The initial value bounds the time needed to find A(y)^128."""
    result = y**128
    for i in range(1, 128 * y.bit_length() + 1):
        y = (3 * y + 1 if y % 2 else y) // 2
        result = min(result, y**128 << i)
    return result


def arrivals(y, n, t, threshold):
    """Read positive gaps, enforcing all strict comparisons."""
    if not n:
        yield ()
        return
    for g in range(1, t - n + 2):
        x, r = divmod((y << g) - 1, 3)
        if not r and x**128 > threshold << g:
            for tail in arrivals(x, n - 1, t - g, threshold << g):
                yield ((g, x), *tail)


def split(check, y, paths, n, t, s):
    """Compare the completions of each observed prefix with a fresh row."""
    groups = defaultdict(set)
    for path in paths:
        h = 0
        scores = []
        for g, x in path:
            h += g
            scores.append(x**128 << (t - h))
        cut = min(range(s, n + 1), key=lambda i: (scores[i - 1], -i))
        groups[path[:cut]].add(path[cut:])
    for prefix, observed in groups.items():
        v = prefix[-1][1]
        budget = t - sum(g for g, _ in prefix)
        expected = set(arrivals(v, n - len(prefix), budget, v**128))
        check.check(
            f'completions at {y}, {n}, {t}, {s}, {prefix}', observed == expected
        )
    return len(groups)


def weights(check, y, paths, n, t):
    """Retain the spare when comparing the two forms of the weight."""
    for b in (Q(2, 5), Q(3, 5)):
        moment = 1 / (4 * b * (1 - b))
        target = Q(3**n, 2**t) * (2 * b) ** (t - 2 * n) / moment**n
        for path in paths:
            h = sum(g for g, _ in path)
            mass = b ** (t - h)
            for g, _ in path:
                mass *= 3 * (1 - b) * b ** (g - 1)
            check.check(f'weight at {y}, {path}, {t}, {b}', mass == target)
    return 2 * len(paths)


def kernels(check, limit):
    """Count compositions grouped by unused duration."""
    cases = 0
    for b in (Q(2, 5), Q(1, 2), Q(3, 5)):
        for t in range(1, limit + 1):
            for n in range(1, t + 1):
                total = exact = signed = Q(0)
                for h in range(n, t + 1):
                    w = comb(h - 1, n - 1) * (1 - b) ** n * b ** (h - n)
                    total += b ** (t - h) * w
                    signed += (1 if h == t else -1) * b ** (t - h) * w
                    if h == t:
                        exact += w
                mass = comb(t, n) * (1 - b) ** n * b ** (t - n)
                check.check(
                    f'kernels at {n}, {t}, {b}',
                    (total, exact, signed)
                    == (mass, mass * n / t, mass * (2 * n - t) / t),
                )
                cases += 1
    return cases


def endings(check):
    """Use all odd representatives of the units modulo 27."""
    cases = 0
    for v in range(1, 55, 2):
        if v % 3 == 0:
            continue
        for k in (38, 40):
            choices = [g for g in range(4, 22) if ((v << k) - (1 << g) - 12) % 27 == 0]
            check.check(f'unique gap for {v}, {k}', len(choices) == 1)
            for g in choices:
                x, r = divmod((v << (k - g)) - 1, 3)
                y, s = divmod((x << g) - 1, 3)
                check.check(
                    f'strict unit ending at {v}, {k}',
                    r == s == 0
                    and y % 3 == 1
                    and x**128 > v**128 << (k - g)
                    and y**128 > x**128 << g,
                )
                cases += 1
    return cases


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    limit, depth, total = (9, 3, 10) if args.quick else (21, 5, 24)
    rows = paths = prefixes = weighted = 0
    for y in range(1, limit + 1, 2):
        for threshold in (y**128, minimum(y)):
            for n in range(2, depth + 1):
                for t in (3 * n, 3 * n + 1):
                    row = list(arrivals(y, n, t, threshold))
                    rows += 1
                    paths += len(row)
                    weighted += weights(check, y, row, n, t)
                    for s in range(1, n):
                        prefixes += split(check, y, row, n, t, s)
                    signed = sum(1 if sum(g for g, _ in w) == t else -1 for w in row)
                    smaller = len(list(arrivals(y, n, t - 1, threshold)))
                    check.check(
                        f'parity at {y}, {threshold}, {n}, {t}',
                        signed == len(row) - 2 * smaller,
                    )
    cases = rows, paths, prefixes, weighted, kernels(check, total), endings(check)
    print('Rows, paths, prefix groups, tilted weights, kernels, endings', cases)
    expected = (
        (40, 56, 74, 112, 165, 36)
        if args.quick
        else (176, 870, 1435, 1740, 900, 36)
    )
    check.check('complete test ranges', cases == expected)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
