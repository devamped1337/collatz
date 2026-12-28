"""Check mixed affine cuts, conditional parity weights and exchanged bits.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15812_affine_images_of_independent_inverse_codes/evidence/main.py
Uses the shared tools, exact arithmetic and the standard library.
No input files. Both modes take seconds or less. Full mode goes through
six bits for pairs of inputs, quick mode through four. Both check
the rank and incidence bounds, the fixed-count word construction
and unit images modulo three. These finite comparisons do not
establish mutual singularity at infinite precision.
"""

from collections import defaultdict
from fractions import Fraction as Fr
from itertools import product

from tools import Checker, evidence_parser


def forward(x, n):
    """Read forward parities and the affine data of the reversed word."""
    bits = count = c = 0
    for r in range(n):
        e = x % 2
        bits += e << r
        c = 3**e * c + e * 2**r
        count += e
        x = (3**e * x + e) // 2
    return bits, count, c


def table(n):
    return [forward(x, n) for x in range(2**n)]


def projected(n, row):
    size = 2**n
    a, b, d = row
    counts = defaultdict(lambda: [0, 0])
    par = table(n)
    for x, (u, i, _) in enumerate(par):
        for y, (v, j, _) in enumerate(par):
            w = par[(a * x + b * y + d) % size][0]
            # Biases 2/3 and 4/5, with the common denominator 15^n removed.
            weight = 2**i * 4**j
            for r in range(n):
                past = u % 2**r, v % 2**r
                counts[r, past][(w >> r) % 2] += weight
    return len(counts) == (4**n - 1) // 3 and all(
        sorted((5 * c, 5 * d)) == [2 * (c + d), 3 * (c + d)] for c, d in counts.values()
    )


def cuts(n):
    """For a normalized row compare the output residue with every tail candidate."""
    size = 2**n
    par = table(n)
    seen = set()
    for x, (_, i, c) in enumerate(par):
        for y, (_, j, d) in enumerate(par):
            # F(X,Y)=(5X-7Y+6)/11. Test every output word.
            for z, (_, k, e) in enumerate(par):
                den = 11 * 3**k
                trans = 5 * c - 7 * d + 6 * size - 11 * e
                val = 5 * 3**i * x - 7 * 3**j * y + trans
                if (val - den * z) % size:
                    return False
                seen.add((i - k, j - k))
    return (n, n) in seen and (-n, -n) in seen


def numerator(u):
    j = c = 0
    for bit in u:
        c = 2 * c + bit * 3**j
        j += bit
    return c


def exchanges(n):
    for a in product((0, 1), repeat=n - 2):
        j = sum(a)
        v, w = a + (0, 1), a + (1, 0)
        if numerator(w) - numerator(v) != 3**j:
            return False
        for unit in (Fr(1), Fr(5, 7), Fr(-7, 9)):
            delta = unit * 3**j / 2**n
            if (delta.denominator & -delta.denominator) != 2**n:
                return False
    return True


def differences(n, dimension):
    """Two count tuples have the same differences exactly under common shifts."""
    groups = defaultdict(list)
    for u in product(range(n + 1), repeat=dimension):
        groups[tuple(v - u[0] for v in u[1:])].append(u)
    return all(
        len({a - b for a, b in zip(s, t, strict=True)}) == 1
        for vals in groups.values()
        for s in vals
        for t in vals
    )


def determinant(u, v):
    return u[0] * v[1] - u[1] * v[0]


def dimension(columns):
    columns = [u for u in columns if u != (0, 0)]
    if not columns:
        return 0
    return 2 if any(determinant(columns[0], v) for v in columns[1:]) else 1


def layers(n):
    columns = [(1, 0), (1, 3), (0, 1), (1, 0)]
    for h in product(range(n + 1), repeat=len(columns)):
        basis = []
        for i in sorted(range(len(columns)), key=h.__getitem__):
            if dimension([columns[j] for j in [*basis, i]]) > len(basis):
                basis.append(i)
        layer = sum(
            2 - dimension([columns[i] for i, r in enumerate(h) if r < k])
            for k in range(1, n + 1)
        )
        if sum(h[i] for i in basis) != layer:
            return False
        best = min(
            h[i] + h[j]
            for i, u in enumerate(columns)
            for j, v in enumerate(columns)
            if determinant(u, v)
        )
        if layer != best:
            return False
    return True


def agreement(n):
    """Freeze other scalars. Check the two pivot columns in each residue class."""
    mod = 3**n
    for v in ((0, 1), (2, 1), (1, 3), (1, 9)):
        for i, j in product(range(n + 1), repeat=2):
            counts = defaultdict(int)
            for x, y in product(range(mod), repeat=2):
                counts[(3**i * x + 3**j * y * v[0]) % mod, 3**j * y * v[1] % mod] += 1
            if max(counts.values()) > v[1] * 3 ** (i + j):
                return False
    return True


def rectangular(m):
    target = set(product((1, 2), repeat=2))
    inputs = list(product((1, 2), repeat=m))
    for u, v in product(product(range(3), repeat=m), repeat=2):
        part = {
            (
                sum(a * b for a, b in zip(u, x, strict=True)) % 3,
                sum(a * b for a, b in zip(v, x, strict=True)) % 3,
            )
            for x in inputs
        }
        pivot = u.count(0) == v.count(0) == m - 1 and all(
            a * b == 0 for a, b in zip(u, v, strict=True)
        )
        for c, d in product(range(3), repeat=2):
            actual = {((x + c) % 3, (y + d) % 3) for x, y in part}
            if (actual == target) != (pivot and c == d == 0):
                return False
    return True


def padding(n):
    mod = 3**n
    units = {x for x in range(mod) if x % 3}
    prefixes = {(): 0}
    for k in range(n):
        size = 3 ** (k + 1)
        selected = {}
        for u in prefixes:
            for g in range(1, 7):
                w = (0,) * (g - 1) + (1,) + u
                value = numerator(w) * pow(2, -len(w), size) % size
                selected.setdefault(value, w)
        prefixes = {w: y for y, w in selected.items()}
    t = max(map(len, prefixes))
    padded = [u + (0,) * (t - len(u)) for u in prefixes]
    if any(sum(w) != n for w in padded):
        return False
    if {numerator(w) * pow(2, -t, mod) % mod for w in padded} != units:
        return False
    for u, w in zip(prefixes, padded, strict=True):
        for tail in (0, 1, 7):
            z = Fr(numerator(w) + 3**n * tail, 2**t)
            if z != Fr(numerator(u), 2 ** len(u)) + Fr(3**n * tail, 2**t):
                return False
    return True


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    n = 4 if args.quick else 6
    checker.check('9 H(5/9) > 5 log2(3)', 9**9 > 3**5 * 5**5 * 4**4)
    checker.check('1/log2(3) < 2/3', 3**2 > 2**3)
    checker.check('Bias obstruction at 2/3', (1 + Fr(1, 3) ** 2) / 2 == Fr(5, 9))
    for row in ((1, 1, 0), (5, -3, 1), (-9, 7, 23)):
        checker.check(f'Conditional parity distribution for {row}', projected(n, row))
    checker.check('Reversed output on the two input residues', cuts(n))
    checker.check(
        'Late changes and binary denominators',
        all(exchanges(k) for k in range(2, n + 6)),
    )
    checker.check('Common shifts of four counts', differences(n, 4))
    p = Fr(7, 10)
    weights = [(1 - p, Fr(1)), (Fr(1), 1 - p)]
    a, b = weights
    checker.check(
        'Take the minimum after multiplying',
        min(a[0] * b[0], a[1] * b[1]) == 1 - p > min(a) * min(b),
    )

    checker.check('Rank contributions by layers', layers(n))
    checker.check(
        'Scaled pivot columns and equal residues', agreement(2 if args.quick else 4)
    )
    checker.check(
        'Rectangular unit images over three', rectangular(2 if args.quick else 3)
    )
    checker.check('Word padding at fixed gap counts', padding(n))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
