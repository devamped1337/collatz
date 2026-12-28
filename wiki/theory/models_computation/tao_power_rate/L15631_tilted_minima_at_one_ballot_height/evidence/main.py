"""Test strict prefixes and their signed ballot convolution.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15631_tilted_minima_at_one_ballot_height/evidence/main.py
Use integers and rational weights on odd targets through 25 and
dates through 16, reduced to 11 and 10 with --quick. Expect a few
seconds or less. Only the target one is asserted to be a head.
The finite identities do not test the limiting law.
"""

from collections import Counter
from fractions import Fraction as Q
from math import comb

from tools import Checker, evidence_parser


def histories(z, t):
    if not t:
        yield (z,)
        return
    for tail in histories(z, t - 1):
        y = tail[0]
        yield (2 * y, *tail)
        if y % 3 == 2:
            yield ((2 * y - 1) // 3, *tail)


def kernel(t, h):
    if h < 0 or h > t or (t - h) % 2:
        return 0
    j = (t - h) // 2
    return Q(comb(t, j) - (comb(t, j - 1) if j else 0), 2**t)


def check_target(check, z, horizon):
    source = Counter()
    paths = strict = excluded = cells = 0
    for t in range(horizon + 1):
        exact = Counter()
        for path in histories(z, t):
            paths += 1
            if any(y**128 <= z**128 << (t - i) for i, y in enumerate(path[:-1])):
                continue
            strict += 1
            x = path[0]
            excess = maximum = 0
            for y in path[:-1]:
                excess += 1 if y % 2 else -1
                maximum = max(maximum, excess)
            if not maximum:
                exact[-excess] += Q(1, x)
            weight = -Q(1, x)
            if x % 3 == 2:
                odd = (2 * x - 1) // 3
                if odd**128 > z**128 << (t + 1):
                    weight += Q(6, 2 * x - 1)
                else:
                    excluded += 1
            source[t, -excess, maximum - excess] += weight
        for h in range(t + 1):
            prediction = Q(kernel(t, h), z)
            for (i, d, level), weight in source.items():
                if level <= h:
                    prediction += weight * kernel(t - 1 - i, h + 1 - d) / 2
            check.check(f'convolution at {z}, {t}, {h}', exact[h] == prediction)
            cells += 1
    return paths, strict, excluded, cells


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    target, horizon = (11, 10) if args.quick else (25, 16)
    grid = [check_target(check, z, horizon) for z in range(1, target + 1, 2)]
    totals = tuple(map(sum, zip(*grid)))
    print('Histories, strict, excluded odd extensions, cells', totals)
    expected = (378, 277, 3, 396) if args.quick else (4906, 3455, 6, 1989)
    check.check('strict prefix grid', totals == expected)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
