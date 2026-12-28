"""Check the integer tables for the reflected inverse layers.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15640_reflected_counts_with_an_odd_budget/evidence/main.py
The full certificate takes a few seconds with NumPy. Quick mode omits
the upper table. Neither mode replaces the spacing and lifting arguments.
"""

from fractions import Fraction

import numpy as np

from tools import Checker, evidence_parser

# First and last threshold, distance l, floor of l log_3(2),
# odd allowance, guaranteed number of outputs, spacing sum.
BLOCKS = (
    (14, 14, 19, 11, 13, 268, 77),
    (15, 15, 22, 13, 14, 866, 155),
    (16, 16, 23, 14, 15, 1283, 162),
    (17, 17, 25, 15, 16, 2795, 201),
    (18, 18, 25, 15, 17, 2804, 126),
    (19, 21, 30, 18, 18, 19429, 993),
    (22, 23, 33, 20, 21, 62601, 563),
    (24, 37, 38, 23, 23, 437223, 3054),
)


def lower(check):
    """Minimize the continuation separately for each allowed first gap."""
    q = 3**7
    w = np.arange(q)
    live = w % 3 != 2
    rows = [(w % 3 == 1).astype(np.int64) for _ in range(24)]
    indices = []
    for i in range(7):
        mod = q // 3**i
        indices.append((1 + 2 ** (i + 1) * np.arange(mod)) % mod)
    for r in range(1, 39):
        new = []
        for b, row in enumerate(rows):
            out = row[indices[0]]
            for i in range(1, min(6, b) + 1):
                lifts = rows[b - i].reshape(3**i, -1)
                out[:: 3**i] += lifts.min(axis=0)[indices[i]]
            check.check(f'lower range {r}, {b}', 0 <= out.min() <= out.max() < 10**7)
            new.append(out)
        rows = new
        for _, _, distance, _, b, expected, _ in BLOCKS:
            if r == distance:
                least = int(rows[b][live].min())
                check.check(f'live minimum {r}, {b}', least == expected)
                print('Distance, allowance, minimum', r, b, least)


def tails(check):
    """Compute both sums with the geometric majorant for all t >= 38."""
    check.check(
        'partition',
        [t for a, z, *_ in BLOCKS for t in range(a, z + 1)] == list(range(14, 38)),
    )
    check.check('long distances', 2**38 < 3**24 and 2**25 < 3**16)
    tail = Fraction(17, 437223) * (
        77 + Fraction(609, 2803) + Fraction(400 * 2804, 2803**2)
    )
    sums = {14: tail, 18: tail}
    for a, z, distance, h, b, count, expected in BLOCKS:
        check.check(f'floor at {a}', 3**h <= 2**distance < 3 ** (h + 1))
        check.check(f'spacing and remaining budget at {a}', max(h, b) < a)
        total = 0
        for t in range(a, z + 1):
            numerator = 1 + distance * ((t - 1) // (t - h))
            total += numerator
            for first in sums:
                if t >= first:
                    sums[first] += Fraction(numerator, count)
        check.check(f'spacing sum at {a}', total == expected)
    check.check('tail above thirteen', sums[14] < Fraction(780, 1000))
    check.check('tail above seventeen', sums[18] < Fraction(116, 1000))


def score(precision, cap):
    """The zero residue uses the full cap even beyond the precision."""
    row = np.full(3**precision, -35, dtype=np.int64)
    if cap:
        row[1::3] += 5
    for i in range(1, cap + 1):
        row[:: 3**i] += 40
    return row


def exact(rows):
    """Generate W before the distance-two correction, in budget order."""
    new = []
    for b, row in enumerate(rows):
        w = np.arange(row.size)
        out = row[(1 + 2 * w) % row.size]
        if b:
            child = new[b - 1]
            out[::3] += child[(2 * np.arange(child.size)) % child.size]
        new.append(out)
    return new


def upper(check):
    """Process nonzero residues by increasing valuation, then bound zero."""
    k, m = 13, 6
    q = 3**k
    step = q // 3
    rows = [score(b, b) for b in range(m + 1)]
    high = score(k, 17)
    indices = (1 + 2 * np.arange(q)) % q
    groups = []
    for i in range(1, k):
        w = np.arange(3**i, q, 3**i)
        w = w[w % 3 ** (i + 1) != 0]
        groups.append((w, (2 * (w // 3)) % step))
    check.check('nonzero multiples', sum(w.size for w, _ in groups) == step - 1)
    for r in range(1, 25):
        rows = exact(rows)
        out = high[indices]
        for w, z in groups:
            best = np.maximum(out[z], out[z + step])
            best = np.maximum(best, out[z + 2 * step])
            out[w] += np.maximum(best, rows[m][z % rows[m].size])
        if r == 2:
            check.check('positive cost at distance two', high[1] == 5)
            out[0] = 5 + max(5 * k - 35, out[step], out[2 * step])
            # All uses of uncorrected W at this distance have finished.
            for row in [out, *rows]:
                row[1::3] += 4
        else:
            check.check(f'discarded costs at {r}', high[1] <= 0)
            out[0] = high[1] + max(rows[m][0], out[step], out[2 * step])
        high = out
        tables = [high, *rows]
        largest = max(row.max() for row in tables)
        smallest = min(row.min() for row in tables)
        root = max(row[1 % row.size] for row in tables)
        check.check(f'upper range {r}', -(10**7) < smallest <= largest < 10**7)
        if r >= 2:
            check.check(f'root at {r}', root <= 0)
        if r == 24:
            print(
                'High root, root maximum, maximum, minimum',
                high[1],
                root,
                largest,
                smallest,
            )
            check.check('terminal upper bound', largest == -35)
            check.check(
                'terminal controls', (high[1], root, smallest) == (-26456, -35, -107009)
            )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    lower(check)
    tails(check)
    if args.quick:
        print('Quick mode omits the upper certificate.')
    else:
        upper(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
