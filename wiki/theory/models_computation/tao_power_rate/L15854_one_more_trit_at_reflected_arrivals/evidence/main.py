"""Check two alternating residue tables, the last lifts, and signed cuts.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15854_one_more_trit_at_reflected_arrivals/evidence/main.py
Full mode uses signed 64-bit NumPy tables and takes a few seconds.
Quick mode omits those tables. Other tests use exact Python integers.
The checks require the layer bound and the proof of the upper recurrence.
"""

from collections import Counter
from fractions import Fraction

import numpy as np

from tools import Checker, evidence_parser


def early(check):
    """Generate reflected sites, with a separate count for each color."""
    for budget in range(1, 8):
        layer = [(1, budget)]
        counts = []
        for d in range(5):
            counts.append(Counter(u % 3 for u, _ in layer))
            for phase in (0, 1):
                color = 2 * phase
                score = counts[d][color] - sum(
                    counts[e][2 * ((phase + d - e) % 2)] for e in range(d)
                )
                wanted = (phase == 1 and d == 1) or (phase == 0 and d == 3)
                check.check(f'early {budget}, {d}, {phase}', max(0, score) == wanted)
            children = []
            for u, b in layer:
                v = 2 * u
                children.append((v, b))
                while b and v % 3 == 1:
                    v = (2 * v + 1) // 3
                    b -= 1
                    children.append((v, b))
            layer = children


def upper(check, phase, depth):
    """Compute the low tables exactly and bound all larger budgets."""
    size = 3**12
    step = size // 3

    def initial(length):
        row = np.zeros(length, dtype=np.int64)
        row[0 if phase else 2 :: 3] = 500
        return row

    low = [initial(3 ** (b + 1)) for b in range(11)]
    high = initial(size)
    first = (1 + 2 * np.arange(size)) % size
    groups = []
    for a in range(1, 12):
        w = np.arange(3**a, size, 3**a)
        w = w[w % 3 ** (a + 1) != 0]
        groups.append((w, (2 * (w // 3)) % step))
    check.check('positive multiples', sum(w.size for w, _ in groups) == step - 1)
    peak = 0
    for r in range(1, depth + 1):
        charge = max(0, int(high[1]))
        tax = (58 * charge + 499) // 500
        for b, old in enumerate(low):
            out = old[first[: old.size] % old.size]
            if b:
                child = low[b - 1]
                out[::3] += child[(2 * np.arange(child.size)) % child.size]
            low[b] = out
        out = high[first]
        for w, z in groups:
            lifts = np.maximum(out[z], out[z + step])
            lifts = np.maximum(lifts, out[z + 2 * step])
            out[w] += np.maximum(lifts, low[-1][z])
        out[0] += 6 * charge + max(low[-1][0], out[step], out[2 * step])
        high = out
        # Finish all child sums before applying the alternating test.
        residue = 0 if (phase + r) % 2 else 2
        for b, row in enumerate([*low, high]):
            row[residue::3] -= 500
            if b:
                row[1::3] += tax
            peak = max(peak, int(row.max()), -int(row.min()))
            check.check(f'range {phase}, {r}, {b}', peak < 10**9)
            if r >= 5:
                check.check(f'root {phase}, {r}, {b}', row[1] <= 0)
    largest = max(row.max() for row in [*low, high])
    check.check(f'final maximum {phase}', largest == 0)
    print('Phase, distance, maximum, peak magnitude', phase, depth, largest, peak)


def lifts(check):
    """Check the width and offset at each possible final residue."""
    for h, c in ((1, 1), (2, 1), (2, 3), (3, 1), (3, 3)):
        for y in (1, 2, 4, 5, 7, 8):
            site = c - y
            scale = 1
            for _ in range(h):
                if site % 2:
                    site = (3 * site + 1) // 2
                    scale *= 3
                else:
                    site //= 2
            left = Fraction(2**h * site, scale) - (c - y)
            right = left + Fraction(2**h, scale)
            if y == 1:
                check.check(f'one {h}, {c}', left <= Fraction(2, 3) and right > 1)
            else:
                check.check(f'gap {h}, {c}, {y}', right <= y - Fraction(1, 3))


def direct(check, p):
    """Check the atoms and all twenty-fourths in a complete signed row."""
    signed = Counter()
    for x in range(1, 2**p + 1):
        y, size = x, 1
        for _ in range(p):
            if y % 2:
                y = (3 * y + 1) // 2
                size *= 3
            else:
                y //= 2
        signed[y, size] += 1 if x % 2 else -1
    for b in (1, 2):
        residue = b * 2 ** (p - 1) % 3
        for k in range(2, p + 1):
            d = p - k
            mass = signed[b * 3 ** (k - 1) - 1, 3**k]
            wanted = (d, residue) in ((1, 1), (3, 2))
            check.check(f'atom {p}, {b}, {k}', max(0, mass) == wanted)
    for b in range(25):
        total = sum(
            mass
            for (y, size), mass in signed.items()
            if 24 * (y + (mass > 0)) <= b * size
        )
        check.check(f'cut {p}, {b}', total >= 0)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    early(check)
    lifts(check)
    limit = 7 if args.quick else 15
    for p in range(1, limit + 1):
        direct(check, p)
    print('Last date for direct checks', limit)
    if args.quick:
        print('Quick mode omits the two upper tables.')
    else:
        upper(check, 0, 14)
        upper(check, 1, 28)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
