"""Check short alignment inequalities, rational cycles and clipped block errors.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15424_parity_distance_and_block_edits/evidence/main.py

Use integers, fractions, the standard library and the repository tools.
Both modes take a few seconds or less. The full bounds are five columns,
seven letters on a cycle and four block operations. The quick bounds are
three, four and three. No asymptotic assertion is certified.
"""

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def step(x, b):
    return (3 * x + b) // 2 if x % 2 else x // 2


def carry(bits):
    value = 0
    for i, bit in enumerate(bits):
        if bit:
            value = 3 * value + 2**i
    return value


def greedy(rows, order):
    """Select independent rows using integral elimination."""
    pivots = {}
    chosen = []
    for i in order:
        row = rows[i]
        for j, pivot in pivots.items():
            if row[j]:
                row = [a * pivot[j] - c * row[j] for a, c in zip(row, pivot)]
        if any(row):
            j = next(j for j, a in enumerate(row) if a)
            pivots[j] = row
            chosen.append(i)
    return chosen


def alignment(path, b, x, y):
    """Return None on an ineligible path. Flag zero carries with unequal tails."""
    # A mask advances one side or both. Combine consecutive matches.
    states = [[x], [y]]
    ends = [(0, 0, 0)]
    for mask in path:
        a, c = (row[-1] for row in states)
        match = mask == 3 and a % 2 == c % 2
        if match and a == c:
            return None
        for side in range(2):
            if mask & (1 << side):
                row = states[side]
                row.append(step(row[-1], b))
        length = int(match)
        if match and ends[-1][2]:
            length += ends.pop()[2]
        ends.append((len(states[0]) - 1, len(states[1]) - 1, length))

    n = sum(end[2] for end in ends)
    if not n:
        return None
    errors = sum(not end[2] for end in ends[1:])
    letters = [[z % 2 for z in row[:-1]] for row in states]
    witness = [row[0] * 3 ** sum(bits) for row, bits in zip(states, letters)]
    values = witness.copy()
    columns = [(1, 0), (0, 1)]
    times = [0, 0]
    lengths = [0, 0]
    t = 0
    zero = False
    for left, right in zip(ends, ends[1:]):
        m = right[2]
        pieces = [bits[i:j] for bits, i, j in zip(letters, left, right)]
        tails = [sum(bits[j:]) for bits, j in zip(letters, right)]
        if m:
            require(pieces[0] == pieces[1] and len(pieces[0]) == m, 'match')
            active = [True, True]
            e = min(tails)
            value = carry(pieces[0])
            require(0 <= value <= 3**m - 2**m, 'carry bound')
            zero |= not value and tails[0] != tails[1]
        else:
            active = [any(bits) for bits in pieces]
            require(sum(active) <= 1, 'exception')
            e = sum(a * k for a, k in zip(active, tails))
            value = 1

        z = 2**t * 3**e * b * value
        u, w = [
            2 ** (i - t) * 3 ** (k - e) if on else 0
            for on, i, k in zip(active, left, tails)
        ]
        require(0 <= min(u, w) <= max(u, w) <= 6**errors, 'column bound')
        if m:
            require(values[0] * w != values[1] * u, 'rank before match')
        values = [values[0] + z * u, values[1] + z * w]
        if m:
            require(values[0] * w != values[1] * u, 'rank after match')
        direct = [row[j] * 2**j * 3**k for row, j, k in zip(states, right, tails)]
        require(values == direct, 'cleared prefix')
        witness.append(z)
        columns.append((u, w))
        times.append(t)
        lengths.append(m)
        t += m

    require(t == n and all(v % 2**n == 0 for v in values), 'final divisibility')

    # Span the witness and every third axis, varying the offset with the starts.
    d = len(witness)
    axes = range((x + y) % 3, d, 3)
    rows = [[z] + [int(i == j) for j in axes] for i, z in enumerate(witness)]
    for side, value in enumerate(values):
        rows.append([-value] + [-columns[j][side] for j in axes])
    times.extend([n, n])
    first = greedy(rows, range(d + 2))
    last = greedy(rows, reversed(range(d + 2)))
    require(max(first) < d and min(last) >= 2, 'excluded basis rows')
    require(len(first) == len(last), 'basis size')
    gain = sum(times[i] for i in last) - sum(times[i] for i in first)
    require(gain >= n + sum(lengths[i] for i in first), 'cut gain')
    return zero


def cycles(limit):
    """Check primitive fixed points and every pair of same-parity departures."""
    edges = []
    for p in range(1, limit + 1):
        for bits in product(range(2), repeat=p):
            if not any(bits) or any(bits[i:] + bits[:i] == bits for i in range(1, p)):
                continue
            d = 2**p - 3 ** sum(bits)
            start = Fraction(carry(bits), d)
            b = start.denominator
            x = start.numerator
            edges.append((bits[0], start, Fraction(step(x, b), b)))
            seen = set()
            for i, bit in enumerate(bits):
                rotated = bits[i:] + bits[:i]
                require(x % 2 == bit and x * d > 0, 'parity and sign')
                require(x * d == b * carry(rotated), 'rotated fixed point')
                seen.add(x)
                after = step(x, b)
                require(abs(x) <= 2 * b * abs(after), 'decrease bound')
                require(abs(after) <= 2 * b * abs(x), 'increase bound')
                x = after
            require(len(seen) == p and x == start.numerator, 'least period')

    for (bit, a, c), (other, v, w) in product(edges, repeat=2):
        if bit != other or v > 0 > a:
            continue
        before = abs(v / a)
        after = abs(w / c)
        if a > 0 and v < 0:
            require(after <= before, 'opposite signs')
        else:
            if a < 0:
                before, after = after, before
            require(min(1, before) <= after <= max(1, before), 'equal signs')
    return len(edges)


def clip(path, low, high):
    """Keep actual letter IDs on a reference interval with last-vertex cuts."""
    p = q = 0
    events = []
    for a, b, error in path:
        # If present, the first reference step takes all actual letters with it.
        left = max(q, low)
        right = min(q + b, high)
        if left < right or (not b and low < q <= high):
            letters = range(p, p + a) if left == q else ()
            events.append((left - low, right - low, letters, error))
        p += a
        q += b
    return events


def clipped_pairs(length):
    """Compare all disjoint reference intervals of the same positive length."""
    ops = [(1, 1, False)]
    ops += [(a, b, True) for a, b in product(range(3), repeat=2) if a + b]
    count = 0
    for path in product(ops, repeat=length):
        n = sum(b for _, b, _ in path)
        j = sum(error for _, _, error in path)
        for h in range(1, n // 2 + 1):
            cuts = [clip(path, i, i + h) for i in range(n - h + 1)]
            for i, first in enumerate(cuts):
                for second in cuts[i + h :]:
                    pair = first, second
                    ids = [
                        [a for _, _, letters, _ in row for a in letters] for row in pair
                    ]
                    require(ids[0] + ids[1] == sorted(set(ids[0] + ids[1])), 'overlap')
                    for seq in ids:
                        require(not seq or seq[-1] - seq[0] + 1 == len(seq), 'gap')

                    spans = sorted((l, r) for row in pair for l, r, _, e in row if e)
                    merged = []
                    for l, r in spans:
                        if merged and l <= merged[-1][1]:
                            merged[-1][1] = max(r, merged[-1][1])
                        else:
                            merged.append([l, r])
                    left = h - sum(r - l for l, r in merged)
                    require(len(merged) <= 2 * j and h - 4 * j <= left <= h, 'spans')
                    for row in pair:
                        loads = [0] * len(merged)
                        kept = 0
                        for l, r, letters, error in row:
                            for k, (lo, hi) in enumerate(merged):
                                if lo <= l and r <= hi:
                                    loads[k] += len(letters)
                                    break
                            else:
                                require(
                                    not error and r - l == len(letters) == 1, 'match'
                                )
                                kept += 1
                        require(kept == left and all(v <= 6 * j for v in loads), 'cost')
                    count += 1
    return count


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    columns, period, operations = (3, 4, 3) if args.quick else (5, 7, 4)
    eligible = zeros = 0
    for n in range(1, columns + 1):
        for path in product((1, 2, 3), repeat=n):
            for b, x, y in product((1, 3, 5), range(-4, 5), range(-4, 5)):
                zero = alignment(path, b, x, y)
                if zero is not None:
                    eligible += 1
                    zeros += zero
    checker.check(
        f'{eligible} alignments through {columns} columns including {zeros} zero cases',
        (eligible, zeros) == ((2788, 674) if args.quick else (35924, 12436)),
    )
    words = cycles(period)
    checker.check(
        f'{words} cycle words through period {period}',
        words == (21 if args.quick else 231),
    )
    pairs = clipped_pairs(operations)
    checker.check(
        f'{pairs} pairs with {operations} operations',
        pairs == (4140 if args.quick else 78826),
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
