"""Check finite parent cutoffs, earlier visits, and ternary progressions.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15869_parent_sizes_on_escaping_records/evidence/main.py
Use integers and fractions through 8191 and word length 8 (511 and 5
in --quick mode). Both modes take a few seconds or less. No limit or
hypothetical escaping orbit is tested.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1 if x % 2 else x) // 2


def terminal(x):
    while x % 2 == 0 and x & (x - 1):
        x = (3 * x + (x & -x)) // 4
    return x


def record_sites(check):
    records = []
    x = 27
    d = 0
    while x != 1:
        if x % 2 and d == len(records):
            check.check(f'record {d}', terminal(27 * 2**d) == x)
            records.append(x)
        d += 1 if x % 2 else -1
        x = step(x)
    return records


def compare(bound, records, check):
    index = {y: i for i, y in enumerate(records)}
    full, half, parents = (defaultdict(Q) for _ in range(3))
    returns = 0
    for x in range(1, bound + 1):
        y, d = x, 0
        while y != 1 and d <= 0:
            if y in index:
                key = index[y], -d
                full[key] += Q(1, x)
                if x <= bound // 2:
                    half[key] += Q(1, x)
            d += 1 if y % 2 else -1
            y = step(y)

        if x > bound // 2:
            continue
        z, target = terminal(x), terminal(2 * x)
        if target % 2 == 0:
            continue
        y, d, length = x, -1, 1
        while True:
            d += 1 if y % 2 else -1
            length += 1
            if d == 0:
                break
            y = step(y)
        check.check(
            f'first return from {2 * x}',
            y == z
            and terminal(2 * z) == target
            and z % 2 == 1
            and 2 * x <= 2**length * z
            and z <= 2**length * 2 * x,
        )
        returns += 1

        j = index.get(target, 0)
        if j and z != records[j - 1]:
            while z != target:
                if z in index:
                    parents[index[z], j] += Q(1, x)
                z = step(z)
    for i, j in combinations(range(len(records)), 2):
        check.check(
            f'cutoff {bound}, records {i}, {j}',
            parents[i, j] == 2 * full[i, j - i] - half[i, j - i - 1],
        )
    positive = sum(value > 0 for value in parents.values())
    check.check(f'nonempty earlier visits at {bound}', positive > 0)
    print('Cutoff, first returns, positive pairs', (bound, returns, positive))


def progressions(length, check):
    bound = 2 ** (2 * length) + 1
    modulus = 27
    direct = Counter()
    for x in range(1, bound + 1):
        y = x
        d = peak = 0
        for _ in range(length):
            d += 1 if y % 2 else -1
            peak = max(peak, d)
            y = step(y)
        direct[x % modulus, d, peak, y] += 1
    predicted = Counter()
    for word in product((0, 1), repeat=length):
        positions = [i for i, bit in enumerate(reversed(word), 1) if bit]
        odds = len(positions)
        d = 2 * odds - length
        peak = max([0] + [d + 1 - 2 * i + h for i, h in enumerate(positions, 1)])
        shift = sum(3**i * 2 ** (length - h) for i, h in enumerate(positions))
        stride = modulus * 3**odds
        lower = shift // 2**length + 1
        upper = (shift + bound * 3**odds) // 2**length
        for a in range(modulus):
            residue = (shift + a * 3**odds) * pow(2, -length, stride)
            first = lower + (residue - lower) % stride
            for y in range(first, upper + 1, stride):
                predicted[a, d, peak, y] += 1
    check.check(f'full endpoint table at length {length}', direct == predicted)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    records = record_sites(check)
    print('Records', len(records))
    for bound in (511,) if args.quick else (511, 4096, 8191):
        compare(bound, records, check)
    for length in range(1, 6 if args.quick else 9):
        progressions(length, check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
