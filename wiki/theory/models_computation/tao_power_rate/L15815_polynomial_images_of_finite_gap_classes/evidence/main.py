"""Check finite ternary offset sets and reduction to an input polynomial.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15815_polynomial_images_of_finite_gap_classes/evidence/main.py
Requires the shared tools and Python standard library. No input files.
The full run checks offset sets through eight gaps. Quick mode uses six.
Both use integer arithmetic and take a few seconds or less. These
tests exercise the reductions, not the exponential estimates.
"""

from collections import Counter
from itertools import combinations, product
from math import comb
from operator import add, mul

from tools import Checker, evidence_parser


def offsets(n):
    """Use bias 2/3 so the total duration is at most floor(3n/2)."""
    end = 3 * n // 2
    mod = 3**n
    counts = Counter()
    for positions in combinations(range(1, end + 1), n):
        x = sum(3**j * pow(2, -t, mod) for j, t in enumerate(positions)) % mod
        counts[x] += 1
    return counts


def binary_codes(n):
    """Grow words through the duration bound, stopping at the nth one."""
    mod = 3**n
    words = [(0, 0)]
    result = Counter()
    for pos in range(1, 3 * n // 2 + 1):
        nxt = []
        for j, x in words:
            nxt.append((j, x))
            y = (x + 3**j * pow(2, -pos, mod)) % mod
            if j + 1 == n:
                result[y] += 1
            else:
                nxt.append((j + 1, y))
        words = nxt
    return result


def energy(vals, n, op):
    mod = 3**n
    counts = Counter(op(a, b) % mod for a, b in product(vals, repeat=2))
    e = sum(w * w for w in counts.values())
    hits = [sum(counts[op(z, t) % mod] for t in vals) for z in vals]
    pairs = len(vals) ** 2
    return (
        all(len({op(z, t) % mod for t in vals}) == len(vals) for z in vals)
        and e == sum(hits)
        and e <= len(vals) * max(hits)
        and e * len(counts) >= pairs**2
    )


def reduction(n):
    mod = 3**n
    for x, z in product(range(mod), repeat=2):
        for a, b, c, d in [(1, 0, 0, 0), (0, 1, 1, 0), (3, -2, 7, 4)]:
            # The first coordinate in this vector is the constant coefficient.
            coeff = ((b * z + d) % mod, (a * z + c) % mod)
            if (a * x * z + b * z + c * x + d - coeff[0] - coeff[1] * x) % mod:
                return False
    return True


def interpolation(n):
    """A polynomial with a unit coefficient has few root classes."""
    mod = 3**n
    for degree in (1, 2, 3):
        u = n // (2 * degree)
        for coeff in product((-1, 0, 1), repeat=degree + 1):
            if not any(coeff):
                continue
            roots = set()
            for x in range(mod):
                value = 0
                for a in reversed(coeff):
                    value = (value * x + a) % mod
                if value == 0:
                    roots.add(x % 3**u)
            if len(roots) > degree:
                return False
    return True


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    top = 6 if args.quick else 8
    all_codes = [offsets(n) for n in range(1, top + 1)]
    check.check(
        'Two enumerations agree including multiplicities',
        all(
            a == binary_codes(n) and sum(a.values()) == comb(3 * n // 2, n)
            for n, a in enumerate(all_codes, 1)
        ),
    )
    check.check('All residues are units', all(w % 3 for a in all_codes for w in a))
    check.check(
        'Size bound at geometric bias 2/3',
        all(
            len(a) ** 2 * 2 ** (2 * n) <= 3 ** (3 * n)
            for n, a in enumerate(all_codes, 1)
        ),
    )
    vals = sorted(all_codes[-1])
    for data in (vals, vals[::2]):
        for op, name in [(add, 'sums'), (mul, 'products')]:
            check.check(
                f'Ordered energy by {name} on {len(data)} residues',
                energy(data, top, op),
            )
    check.check(
        'Constant, mixed and nonconstant coefficient choices',
        reduction(3 if args.quick else 4),
    )
    check.check('Low precision root cover for degrees one to three', interpolation(top))
    check.check(
        'Concentrated secondary input with small final atoms',
        all(
            z**2 % 3**n == 0
            for n in range(1, top + 1)
            for z in range(0, 3**n, 3 ** ((n + 1) // 2))
        ),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
