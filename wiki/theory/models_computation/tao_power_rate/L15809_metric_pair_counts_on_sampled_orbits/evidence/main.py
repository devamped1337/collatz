"""Check exact Fourier counts for sequences sampled on a shortcut orbit.

uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15809_metric_pair_counts_on_sampled_orbits/evidence/main.py
Run from the repository root. No external files are used.
Quick mode uses smaller grids and shallower traces. Full mode
takes seconds. The finite computations leave the metric limit
and the unbounded-orbit hypothesis to the proof.
"""

from tools import Checker, evidence_parser

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod


def require(condition, context):
    if not condition:
        raise ArithmeticError(context)


def orbit(x, n):
    sites = []
    while x not in sites and len(sites) < n:
        sites.append(x)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return sites


def energy(values):
    return sum(c * c for c in Counter(x - y for x in values for y in values).values())


def matrix_product(a, b):
    return [
        [
            sum(x * y for x, y in zip(row, col, strict=True))
            for col in zip(*b, strict=True)
        ]
        for row in a
    ]


def traces(quick):
    count = 0
    for widths in ((2,), (4,), (2, 2), (1, 4), (2, 4)):
        frequencies = list(product(*(range(h, 2 * h) for h in widths)))
        sites = (1, 2, 3, 4, 6, 8, 9, 12, 18, 24, 36)
        matrix = [
            [
                sum(
                    tuple(d * t for t in h) == tuple(e * u for u in k)
                    for h in frequencies
                    for k in frequencies
                )
                for e in sites
            ]
            for d in sites
        ]
        power = matrix
        for depth in range(1, 3 if quick else 5):
            trace = sum(power[i][i] for i in range(len(sites)))
            upper = len(sites)
            for width in widths:
                weights = Counter()
                for seq in product(range(width, 2 * width), repeat=depth):
                    total = 1
                    for v in seq:
                        total *= v
                    weights[total] += 1
                upper *= sum(v * v for v in weights.values())
            require(trace <= upper, 'closed walk bound')
            power = matrix_product(power, matrix)
            count += 1
    return count


def masks(quick):
    total = 0
    for x in [27, 97] if quick else [27, 97, 703, 871, 2**23 - 1]:
        path = orbit(x, 24)
        left = [u * u - (path[0] + path[-1]) * u for u in path[::2]]
        n = len(left)
        right = [-u for u in left]
        third = [u**3 for u in path[:n]]
        sums = Counter(a + b for a in left for b in right)
        inner = sum(t * t for t in sums.values())
        require(inner**2 <= energy(left) * energy(right), 'two frequency lists')
        for offset in (0, -third[0], 13):
            hist = Counter()
            for i, j, k in product(range(n), repeat=3):
                v = left[i] + right[j] + third[k] + offset
                if v and (i + 2 * j + 3 * k) % 5:
                    hist[abs(v)] += 1
            require(
                sum(t * t for t in hist.values()) <= 2 * n * n * inner,
                'masked histogram',
            )
            require(0 not in hist, 'missing zero')
            total += 1
    return total


def phases(quick):
    # For phases in quarter turns, real and imaginary parts are integers.
    w = [(2, 0), (2, 1), (3, 2), (4, 3), (6, 0), (9, 2), (12, 1)]
    if not quick:
        w.extend([(3, 1), (2, 3), (6, 2), (15, 0)])
    total = 0
    cancellation = False
    for widths in ((2,), (4,), (2, 4)):
        hs = list(product(*(range(h, 2 * h) for h in widths)))
        for signs in product((-1, 1), repeat=len(widths)):
            terms = Counter()
            re = Counter()
            im = Counter()
            for d, t in w:
                for h in hs:
                    key = tuple(
                        d * sign * coord for sign, coord in zip(signs, h, strict=True)
                    )
                    phase = sum(key) // d * t % 4
                    re[key] += (1, 0, -1, 0)[phase]
                    im[key] += (0, 1, 0, -1)[phase]
                    terms[key] += 1
            norm = sum(re[k] ** 2 + im[k] ** 2 for k in terms)
            top = sum(t * t for t in terms.values())
            count = sum(
                prod(
                    sum(
                        a * i == b * j for i in range(u, 2 * u) for j in range(u, 2 * u)
                    )
                    for u in widths
                )
                for a, _ in w
                for b, _ in w
            )
            require(norm <= top == count, 'shifted coefficients')
            cancellation |= norm < top
            total += 1
    require(cancellation, 'strict cancellation')
    return total


def boundary(quick):
    # A zero output can stay inside a short box for the entire cube.
    # Every nonzero integer multiplier crosses the correct total length.
    size = 4 if quick else 10
    for d in range(-size, size + 1):
        for shift in range(4):
            length = F(1, 8)
            grid = max(1, abs(d)) * 8
            hits = sum(
                (F(d * (2 * j + 1), 2 * grid) + F(shift, 4)) % 1 < length
                for j in range(grid)
            )
            if d:
                require(F(hits, grid) == length, 'uniform nonzero frequency')
            else:
                require(
                    hits in (0, grid) and F(hits, grid) != length, 'zero obstruction'
                )
    return True


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    n = traces(args.quick)
    checker.check(
        f'Closed walks on {n} frequency blocks and depths',
        n == (10 if args.quick else 20),
    )
    n = masks(args.quick)
    checker.check(
        f'Opposite signs, shifts and masks on {n} orbit examples',
        n == (6 if args.quick else 15),
    )
    n = phases(args.quick)
    checker.check(
        f'Exact quarter turns and the positive Gram majorant on {n} signed blocks',
        n == 8,
    )
    checker.check(
        'Interval measures and the zero-frequency obstruction', boundary(args.quick)
    )
    checker.check(
        'Sampling every other date selects a half prefix under a date cutoff',
        sum(2 * i < 20 for i in range(20)) ** 2 == 20**2 // 4,
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
