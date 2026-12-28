"""Check threshold labels, signed weights, and the change of walk law.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15645_joint_first_crossings_of_a_high_level/evidence/main.py
Both modes use Python integer and rational arithmetic. Allow a few seconds.
The finite identities use exact offsets and do not test limiting errors.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import product

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1 if x % 2 else x) // 2


def direct(level, depth):
    unsigned = Counter()
    signed = Counter()
    for x in range(1, level):
        v = x
        j = 0
        for h in range(1, depth + 1):
            j += v % 2
            v = step(v)
            if v >= level:
                key = v, h, j
                unsigned[key] += Q(1, x)
                signed[key] += Q((-1) ** x * level, x * x)
                break
    return unsigned, signed


def split(level, depth, m):
    """Enumerate possible suffix inputs in the progression of each prefix."""
    unsigned = Counter()
    signed = Counter()
    for r in range(1, (1 << m) + 1):
        v, q, count = r, 1, 0
        upper = level
        for i in range(m):
            upper = min(upper, (level - 1 - v) // (q << (m - i)))
            if v % 2:
                q *= 3
                count += 1
            v = step(v)
        for lift in range(upper + 1):
            x = r + (lift << m)
            z = v + q * lift
            j = count
            for h in range(m, depth + 1):
                if z >= level:
                    key = z, h, j
                    unsigned[key] += Q(1, x)
                    signed[key] += Q((-1) ** r * level, x * x)
                    break
                j += z % 2
                z = step(z)
    return unsigned, signed


def walk(depth, check):
    """Sum on complete words and separately on first-crossing prefixes."""
    table = Counter()
    for bits in product((0, 1), repeat=depth):
        slope = peak = Q(1)
        for bit in bits:
            slope *= Q(3 if bit else 1, 2)
            peak = max(peak, slope)
        table[peak, (-1) ** bits[0]] += 1
    levels = sorted({v for v, _ in table if v > 1})
    tails = Counter()
    for bits in product((0, 1), repeat=depth - 1):
        peak = max(Q(3 ** sum(bits[:i]), 2**i) for i in range(depth))
        tails[peak] += 1
    for v in levels:
        hit = sum(n for (peak, _), n in table.items() if peak >= v)
        sign = sum(s * n for (peak, s), n in table.items() if peak < v)
        starred = Q(0)
        stack = [(0, 0)]
        while stack:
            h, j = stack.pop()
            slope = Q(3**j, 2**h)
            if slope >= v:
                starred += Q(3**j, 4**h) * v / slope
            elif h < depth:
                stack.extend(((h + 1, j), (h + 1, j + 1)))
        check.check(f'overshoot at {v}', starred == v * Q(hit, 2**depth))
        # Condition on the first increment, retaining ties as crossings.
        expected = sum(n for peak, n in tails.items() if 2 * v / 3 <= peak < 2 * v)
        check.check(f'first parity at {v}', sign == expected)
    return len(levels)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    maximum, depth, length = (32, 12, 6) if args.quick else (96, 24, 9)
    cases = cells = 0
    for level in range(4, maximum + 1):
        full = direct(level, depth)
        for m in range(1, 6):
            actual = split(level, depth, m)
            for sums, reference in zip(actual, full, strict=True):
                expected = {
                    key: value for key, value in reference.items() if key[1] >= m
                }
                check.check(f'prefix at {level}, {m}', dict(sums) == expected)
            cases += 1
            cells += len(actual[0])
    levels = walk(length, check)
    actual = cases, cells, levels
    print('Threshold and prefix pairs, first-crossing cells, walk levels', actual)
    expected = (145, 343, 11) if args.quick else (465, 3213, 21)
    check.check('complete grid and controls', actual == expected)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
