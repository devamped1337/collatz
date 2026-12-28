"""Exact finite checks for polynomial pair counts on shortcut samples.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15810_metric_pair_counts_for_real_polynomials/evidence/main.py
Uses only the shared tools and standard library, with no input files.
Both modes take seconds or less. Quick uses two paths of length 12,
two label blocks, and dyadic sizes through two. Full uses four paths
of length 24, five blocks, and sizes through eight. Integer and rational
arithmetic checks rounding, reciprocal sums, parallel labels and
coefficient intervals. Both modes check the exponent margins and
the cutoff in the estimate for small frequencies. These checks
cannot test an unbounded orbit or the almost-everywhere limits.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt

from tools import Checker, evidence_parser


def rounding_margins() -> bool:
    """Check the affine losses at both ends of the closed delta range."""
    gain = F(1, 10000)
    occupation = F(19, 20)
    precision = F('1.04')
    height = F('1.045')
    buffer = F('0.0001')
    first_loss = F('0.49') + F('0.50')
    second_loss = max(
        F('0.50') + occupation * (F('0.51') + buffer),
        1 - F('0.0003') + occupation * buffer,
    )
    if height <= precision + buffer or second_loss != F('0.999795'):
        return False
    for delta in (0, 2 * gain):
        g = gain - delta / 2
        selected = 1 - g - delta
        if max(height * occupation, first_loss, second_loss) >= selected:
            return False
        if precision - 6 * 62 * (g + delta / 2) - g - delta <= 1:
            return False
    return True


def cutoff() -> bool:
    """Test the exponent in (12) for k=1 below, at and above equality."""
    r = 10002
    scales = (F(1, 10002), F(1, 10001), F(2, 20001))
    powers = [1 + (1 + b) * F(r - 1, r) for b in scales]
    return max(scales) < F(1, 10000) and powers[0] < powers[1] == 2 < powers[2]


def orbit(start: int, n: int) -> list[int]:
    """Include the starting site in a prefix of n shortcut dates."""
    path = [start]
    for _ in range(n - 1):
        x = path[-1]
        path.append((3 * x + 1) // 2 if x % 2 else x // 2)
    return path


def rounded(a: int, c: int = 0) -> int:
    """Floor of (a times the square root of two plus c) divided by four."""
    t = isqrt(2 * a * a)
    return (c + (t if a >= 0 else -t - 1)) // 4


def energy(counts: Counter) -> int:
    """Count ordered pairs with equal labels."""
    return sum(v * v for v in counts.values())


def bins(values: list[int]) -> bool:
    """Use P(x)=sqrt(2)x/4 or P(x)=-sqrt(2)x^2/4 and inner shifts c/4."""
    p = [rounded(a) for a in values]
    sums = Counter(a + b for a in p for b in p)
    differences = Counter(a - b for a in p for b in p)
    if energy(sums) != energy(differences):
        return False
    bins_by_pair = Counter()
    hist = Counter()
    n = len(p)
    for i, j in product(range(n), repeat=2):
        if i == j:
            continue
        a = values[i] - values[j]
        c = (3 * i - 2 * j) % 7 - 3
        u = max(rounded(a, c), rounded(-a, -c))
        d = p[i] - p[j]
        if u < 0 or abs(u - abs(d)) > 2:
            return False
        bins_by_pair[u, d] += 1
        hist[u] += 1
    # At most ten signed integers d have abs(d) within two of a given u.
    if hist.total() != n * (n - 1):
        return False
    return energy(hist) <= 10 * energy(bins_by_pair) <= 10 * energy(sums)


def ranks(path: list[int]) -> bool:
    """Check the lower gap estimate after sorting by integer size."""
    n = len(path)
    if len(set(path)) != n:
        return False
    sites = sorted(path)
    for k in (1, 2, 3):
        terms = F(0)
        bound = F(0)
        for i, j in combinations(range(n), 2):
            gap = sites[j] ** k - sites[i] ** k
            lower = (j - i) * (j + 1) ** (k - 1)
            if gap < lower:
                return False
            terms += F(1, gap)
            bound += F(1, lower)
        if not 0 < terms <= bound:
            return False
    return True


def primitive(v: tuple[int, ...]) -> tuple[int, ...]:
    """Reduce a positive vector to its primitive direction."""
    d = gcd(*v)
    return tuple(x // d for x in v)


def block(widths: tuple[int, ...], parallel: int, encounters: int) -> bool:
    """Use L=8 and eight real frequencies, all above 8L."""
    labels = list(product(*(range(h, 2 * h) for h in widths)))
    numerators = (1440, 1441, 1447, 1600, 1800, 1920, 2160, 2161)
    groups = {}
    for p in labels:
        for a in numerators:
            cube = tuple(a * x // 20 for x in p)
            groups.setdefault(cube, []).append((p, a // 20))
    counts = Counter()
    for terms in groups.values():
        for (p, u), (q, v) in product(terms, repeat=2):
            if primitive(p) != primitive(q) or abs(p[0] * u - q[0] * v) > 4 * q[0]:
                return False
            counts[p, q] += 1
    return (
        counts.total() == encounters
        and energy(Counter(map(primitive, labels))) == parallel
        and (widths != (2, 2) or counts[(3, 3), (2, 2)] > 0)
    )


def equal_products(a: int, b: int, h: int) -> int:
    """Count labels l,l' in [h,2h) with la=l'b via primitive directions."""
    if a * b < 0:
        return 0
    d = gcd(a, b)
    small, large = sorted((abs(a) // d, abs(b) // d))
    return max(0, (2 * h - 1) // large - (h - 1) // small)


def coefficient(h: int) -> bool:
    """Check the product histogram and the coefficient interval bounds."""
    # Pairs (d,v) represent the function d*u + v/3 on [-1,1].
    data = ((1, 0), (1, 5), (2, -1), (3, 1), (-2, 4), (-3, 3), (-4, 8), (6, 2))
    terms = [(j * d, j * v) for d, v in data for j in range(h, 2 * h)]
    hist = Counter(a for a, _ in terms)
    gram = sum(equal_products(a, b, h) for a, _ in data for b, _ in data)
    if gram != energy(hist):
        return False
    counts = Counter()
    cases = set()
    for (a, b), (c, d) in product(terms, repeat=2):
        z, shift = a - c, F(b - d, 3)
        counts[z] += 1
        if not z:
            cases.add('constant hit' if abs(shift) <= 1 else 'constant miss')
            continue
        lo, hi = sorted(((-1 - shift) / z, (1 - shift) / z))
        length = max(0, min(hi, 1) - max(lo, -1))
        if length > F(2, abs(z)):
            return False
        if 0 < length < F(2, abs(z)):
            cases.add('clipped')
    return (
        counts.total() == (len(data) * h) ** 2
        and counts[0] == max(counts.values()) == gram
        and cases == {'constant hit', 'constant miss', 'clipped'}
    )


def main() -> int:
    """Run the requested checks with a nonzero exit on failure."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    checker.check('Rounding and iteration margins', rounding_margins())
    checker.check('Strict cutoff for small frequencies', cutoff())
    for start in (27, 97) if args.quick else (27, 97, 703, 871):
        path = orbit(start, 12 if args.quick else 24)
        checker.check(
            f'rounded differences at {start}',
            bins(path) and bins([-x * x for x in path]),
        )
        checker.check(f'reciprocal bounds at {start}', ranks(path))
    blocks = (
        ((2, 2), 6, 60),
        ((2, 4), 10, 104),
        ((1, 4), 4, 48),
        ((4, 4), 28, 210),
        ((2, 2, 2), 10, 108),
    )
    for widths, parallel, encounters in blocks[: 2 if args.quick else 5]:
        checker.check(
            f'parallel labels in {widths}', block(widths, parallel, encounters)
        )
    for h in (1, 2) if args.quick else (1, 2, 4, 8):
        checker.check(f'integer products and affine intervals at H={h}', coefficient(h))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
