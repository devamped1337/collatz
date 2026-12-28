"""Check finite balanced merger laws by exact iteration and signed gap updates.

Run at the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15405_balanced_merging_times_in_general_bases/evidence/main.py
Both modes use the repository tools and run in a few seconds or less.
Quick mode reduces the depth of every complete period. These checks cover
the stated examples and finite identities, with no test of convergence.
"""

from collections import Counter
from fractions import Fraction
from functools import cache
from math import comb, gcd

from tools import Checker, evidence_parser

# Multiplier, offsets, D, and a start and length for each positive test shift.
BINARY = 3, (0, 1), 1, {1: (4, 3), 2: (8, 4), 3: (10, 6)}
TERNARY = 5, (0, 1, 2), 1, {1: (6, 2), 2: (75, 4)}
SIGNED = 5, (0, -2, 8), 2, {2: (2, 1), 4: (72, 4), 6: (6, 2), 8: (12, 4)}
MOD_FOUR = 5, (0, -2, 2), 4, {}
DIRECT = 2, (0, 3, 1, 4, 2), 1, {1: (1, 1)}
COMPOSITE = 5, tuple(-5 * j % 12 for j in range(12)), 1, {1: (1, 1)}


def literal(m, r, x, d, b, t):
    """Run two integer starts, recording the number of moves at each departure."""
    base = len(r)
    y = m**d * x + b
    k = d
    moves = 0
    departures = []
    for _ in range(t):
        j, h = x % base, y % base
        x = ((m * x if j else x) + r[j]) // base
        y = ((m * y if h else y) + r[h]) // base
        if bool(j) != bool(h):
            if k == 0:
                departures.append(moves)
            moves += 1
            k += 1 if h else -1
    return (k, m ** max(-k, 0) * y - m ** max(k, 0) * x, moves), departures


def certificate(system, check):
    m, r, modulus, words = system
    base = len(r)
    index = gcd((base - 1) * r[1], *(a - r[1] for a in r[2:]))
    while (common := gcd(base * m, index)) > 1:
        index //= common
    limit = max(map(abs, r)) * (base + 1) // (base * base - m)
    check.check(
        f'admissible offsets {r} with D={modulus}',
        gcd(base, m) == 1
        and m ** (base - 1) < base**base
        and r[0] == 0
        and all((m * j + r[j]) % base == 0 and m * j + r[j] > 1 for j in range(1, base))
        and index == modulus,
    )
    check.check(
        f'complete certificate for {r}',
        set(words) == set(range(modulus, limit + 1, modulus))
        and all(
            literal(m, r, z, 0, c, t)[0][:2] == (0, 0)
            for b, (x, t) in words.items()
            for z, c in [(x, b), (x + b, -b)]
        ),
    )


def propagate(m, r, d, b, t):
    """Use the signed gap k and the intercept multiplied by m^max(-k,0)."""
    base = len(r)
    law = Counter({(d, b, 0): 1})
    for _ in range(t):
        following = Counter()
        for (k, c, moves), mass in law.items():
            u, v = max(k, 0), max(-k, 0)
            for j in range(base):
                h = ((m**u * j + c) * pow(m, -v, base)) % base
                gap = k + bool(h) - bool(j)
                a, z = max(gap, 0), max(-gap, 0)
                number = m ** (bool(h) + z - v) * c + m**z * r[h] - m**a * r[j]
                if number % base:
                    raise ArithmeticError((k, c, j, h, number))
                following[gap, number // base, moves + (gap != k)] += mass
        law = following
    return law


@cache
def avoidance(a, t):
    """Use the reflected endpoint interval for a simple walk."""
    count = sum(comb(t, j) for j in range(t + 1) if 1 - a <= 2 * j - t <= a)
    return Fraction(count, 2**t)


def sample(system, d, b, t, check):
    m, r, modulus, _ = system
    size = len(r) ** t
    name = f'base {len(r)}, D={modulus}, d={d}, b={b}, t={t}'
    direct = Counter()
    departures = Counter()
    for x in range(size):
        state, indices = literal(m, r, x, d, b, t)
        direct[state] += 1
        departures.update(indices)
    check.check(f'signed states and moves, {name}', direct == propagate(m, r, d, b, t))
    check.check(
        f'absolute count difference, {name}',
        sum(abs(k) * mass for (k, _, _), mass in direct.items())
        == size * d + departures.total(),
    )

    def compatible(k, c):
        sigma = (m ** max(k, 0) - m ** max(-k, 0)) // (m - 1)
        return (c - r[1] * sigma) % modulus == 0

    check.check(
        f'compatibility, {name}',
        {compatible(k, c) for k, c, _ in direct} == {compatible(d, b)},
    )
    for v in range(t + 2):
        left = sum(
            mass * (1 if moves > v else avoidance(abs(k), v - moves))
            for (k, _, moves), mass in direct.items()
        )
        right = size * avoidance(d, v) + departures[v]
        right += sum(departures[j] * avoidance(1, v - j - 1) for j in range(v))
        if not check.check(f'last departure at threshold {v}, {name}', left == right):
            print('Two counts', left, right)
            break


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    for system in (BINARY, TERNARY, SIGNED, MOD_FOUR, DIRECT, COMPOSITE):
        certificate(system, check)
    m, r, _, _ = DIRECT
    first = [literal(m, r, x, 0, 1, 1)[0] for x in range(5)]
    check.check(
        'two immediate mergers, one repeated tie, and two departures',
        first == [(1, 1, 1), (0, 0, 0), (0, 1, 0), (0, 0, 0), (-1, 0, 1)],
        str(first),
    )
    for system, d, b, quick, full in [
        (BINARY, 0, 3, 6, 12),
        (TERNARY, 0, 2, 4, 8),
        (SIGNED, 0, 8, 4, 8),
        (SIGNED, 2, -6, 4, 8),
        (MOD_FOUR, 1, -2, 4, 8),
        (MOD_FOUR, 1, 0, 4, 8),
        (DIRECT, 0, 1, 3, 6),
        (COMPOSITE, 0, 6, 2, 4),
    ]:
        sample(system, d, b, quick if args.quick else full, check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
