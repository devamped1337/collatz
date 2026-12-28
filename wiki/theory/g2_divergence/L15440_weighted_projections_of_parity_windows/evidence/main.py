"""Check the scalar elimination and finite examples of weighted projections.

Run at the repository root with
uv run --no-sync python wiki/theory/g2_divergence/L15440_weighted_projections_of_parity_windows/evidence/main.py
Only the standard library and repository tools are needed. Both modes use
rational intervals for every scalar comparison. The quick run reduces the
residue widths. Allow a few seconds. Neither run checks L14098's vectors,
the Subspace Theorem application, or any limiting bound.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product

from tools import Checker, evidence_parser


class Interval:
    """Closed rational interval with division by positive intervals."""

    def __init__(self, lo, hi=None):
        self.lo = Q(lo)
        self.hi = self.lo if hi is None else Q(hi)
        if self.hi < self.lo:
            raise ValueError('empty interval')

    def __add__(self, other):
        y = interval(other)
        return Interval(self.lo + y.lo, self.hi + y.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        y = interval(other)
        corners = [a * b for a in (self.lo, self.hi) for b in (y.lo, y.hi)]
        return Interval(min(corners), max(corners))

    __rmul__ = __mul__

    def __truediv__(self, other):
        y = interval(other)
        if y.lo <= 0:
            raise ValueError('nonpositive divisor')
        return self * Interval(1 / y.hi, 1 / y.lo)

    def __rtruediv__(self, other):
        return interval(other) / self


def interval(x):
    return x if isinstance(x, Interval) else Interval(x)


def ln(x):
    """Use the odd series through degree 239, then round outwards."""
    if x <= 0:
        raise ValueError('nonpositive logarithm argument')
    z = (x - 1) / (x + 1)
    total = Q(0)
    for j in range(239, 0, -2):
        total = Q(1, j) + z * z * total
    total *= 2 * z
    tail = 2 * abs(z) ** 241 / (241 * (1 - z * z))
    scale = 10**26
    lo = ((total - tail) * scale) // 1
    hi = -(((-total - tail) * scale) // 1)
    return Interval(Q(lo, scale), Q(hi, scale))


LN2 = ln(Q(2))


def log(x):
    y = interval(x)
    return Interval(ln(y.lo).lo, ln(y.hi).hi) / LN2


def scalars(check):
    """Use the contradiction hypothesis for the preliminary gain estimates."""
    target = Q('0.905947')
    p = 1 / log(3)
    j = -log(1 - p)
    h = (1 - p) * j - p * log(p)
    curvature = p / (4 * (1 - p) * LN2)
    cap = log('6.37675795')
    cost = cap - 4 * p * log('1.52')
    sigma = 3 * (h + cost) / 7
    tau = sigma - cap / 4
    chi = (j - h) / 2
    delta = j / 2 - cap / 4
    check.check(
        'positive coefficients', min(chi.lo, delta.lo, curvature.lo, tau.lo) > 0
    )

    # Costs of pair projections with frequencies 1/10 and 1/11.
    e10 = p * log('1.722')
    e11 = p * log('1.678')
    m10 = log('3.97089988') / 2 - e10
    m11 = log('3.81937414') / 2 - e11
    pi = m10 + Q('0.825') * m11
    kappa = m10 + e10 - pi
    u = e11 - 9 * m11 / 12
    v = u + m11 / 12
    check.check(
        'mesh and order of gain penalties',
        12 * (1 - p.lo) < 7
        and 6 * p.lo > 3 > 1 + Q('0.9') / p.lo
        and kappa.lo > 0
        and kappa.hi < u.lo
        and u.hi < v.lo,
    )

    # Bounds obtained from the pair count and first matching.
    d = (pi - target) / kappa
    late = (sigma + tau * d - target) / chi
    check.check('preliminary gains', d.hi < Q('0.034') and late.hi < Q('0.0045'))
    b0 = Q('0.08')
    z = Q('1.0825')
    b = Q('0.06')
    a_min = Q(1, 7)
    a_max = Q('1.034') / 7
    check.check(
        'order of the cuts and width of the second prefix',
        z * Q('1.034') < Q('1.13') < 12 * a_min
        and 7 * Q('1.825') / 12 - 5 * Q('0.034') / 12 > 1
        and (12 + 5 * Q('0.0385')) / 7 + b0 < Q('1.825'),
    )
    check.check(
        'inner and outer blocks',
        12 * a_min - Q('1.13') > 2 * b
        and a_min / 2 > b > Q('0.0385')
        and 6 * a_min * p.lo > Q('0.034')
        and 6 * a_min - b0 - 12 * Q('0.0045') / 7 > Q('0.75'),
    )
    f = b0 / Q('1.034')
    last = Q('0.849')
    check.check(
        'selection fractions and denominators',
        6 * a_max < Q('0.89') and 6 * (1 - 2 * Q('0.0045')) / 7 > last,
    )

    # Use the tangent at r to eliminate the maximum of the two scaled gains.
    r = Q('0.03')
    c1 = delta * (tau * f + chi * last) / (tau + chi)
    c2 = curvature * (tau * f * f / b0 + chi * last * last / Q('0.9')) / (tau + chi)
    weight = tau * ((z - 1) * u + kappa) / (tau * z - c1 - 2 * c2 * r)
    check.check('admissible elimination weight', u.hi < weight.lo and weight.hi < v.lo)
    bound = (weight * (sigma + c2 * r * r) + tau * pi) / (weight + tau)
    for label, x, lo in (
        ('Pi', pi, '0.9088392376'),
        ('kappa', kappa, '0.0858937553'),
        ('u', u, '0.0994977517'),
        ('v', v, '0.1407915790'),
        ('gain through group ten', d, '0.0336722690'),
        ('gain in last six bundles', late, '0.0044775278'),
        ('linear penalty', c1, '0.0240704535'),
        ('quadratic penalty', c2, '0.2760901771'),
        ('weight', weight, '0.1037937348'),
        ('conditional bound', bound, '0.9059468249'),
    ):
        check.check(
            f'{label} within stated interval',
            Q(lo) < x.lo <= x.hi < Q(lo) + Q(1, 10**10),
        )
    check.check('contradiction', bound.hi < Q('0.905946825') < target < Q(29, 32))
    check.check('equal odd return class power', target / 2 == Q('0.4529735'))
    saving = 1 - target
    check.check(
        'uniform height threshold', saving * (1 - Q(364, 94053)) == Q('0.093689')
    )


def fibers(check, width):
    """Count two-window shifts with the initial integer difference fixed."""
    modulus = 1 << width
    table = {}
    for x in range(modulus):
        y = x
        count = 0
        for _ in range(width):
            odd = y % 2
            count += odd
            y = (3 * y + 1) // 2 if odd else y // 2
        table[x] = count, modulus * y - 3**count * x

    # Here the second coordinate uses the exact increment, scaled to an integer.
    full = Counter()
    projected = Counter()
    for x, y in product(table, repeat=2):
        j, a = table[x]
        k, b = table[y]
        if j == k:
            key = j, (y - x) % modulus
            full[key, b - a] += 1
            projected[key] += 1
    weight = {v: Q(n, projected[v[0]]) for v, n in full.items()}

    valid = True
    split = False
    for difference in range(modulus):
        realized = defaultdict(set)
        for start in range(modulus**2):
            x, y = start, start + difference
            shifts = []
            counts = []
            for _ in range(2):
                j, a = table[x % modulus]
                k, b = table[y % modulus]
                if j != k:
                    break
                counts.append(j)
                shifts.append(((j, (y - x) % modulus), b - a))
                x = (3**j * x + a) // modulus
                y = (3**k * y + b) // modulus
            else:
                realized[tuple(counts)].add(tuple(shifts))
        for shifts in realized.values():
            valid &= sum(weight[v] * weight[w] for v, w in shifts) <= 1
            split |= len(shifts) > 1
    check.check(f'weighted fibers at width {width}', valid and split)


def corners(check, width):
    """Compare full horizontal shifts with the residue-only corner count."""
    modulus = 1 << width
    classes = defaultdict(dict)
    for x in range(modulus):
        y = x
        count = 0
        for _ in range(width):
            odd = y % 2
            count += odd
            y = (3 * y + 1) // 2 if odd else y // 2
        classes[count][x] = 4 * (modulus * y - 3**count * x) // 3**count

    strict = False
    split = False
    valid = True
    for alphabet in classes.values():
        # Every oriented pair supplies one full horizontal shift and one base.
        lines = defaultdict(set)
        for x, y in product(alphabet, repeat=2):
            lines[(y - x) % modulus, alphabet[y] - alphabet[x]].add(x)
        mixed = Counter()
        projected = Counter()
        for (b, j), bases in lines.items():
            for x, y in product(bases, repeat=2):
                v = (y - x) % modulus
                mixed[b, j, v] += 1
                projected[b, v] += 1
        residue = Counter()
        for x, y, z in product(alphabet, repeat=3):
            if (y + z - x) % modulus in alphabet:
                residue[(y - x) % modulus, (z - x) % modulus] += 1
        valid &= projected <= residue
        left = sum(n**6 for n in mixed.values())
        middle = sum(n**6 for n in projected.values())
        right = sum(n**6 for n in residue.values())
        valid &= left <= middle <= right
        split |= left < middle
        strict |= middle < right
    check.check(f'corner inequalities at width {width}', valid and split and strict)


def transfer(check, depth):
    """Compare signed corrected paths with a translated shortcut path."""
    modulus = 1 << depth
    for q in (-5, -3, 1, 3, 7):
        valid = True
        for r, start, sign in product(range(abs(q)), range(-modulus, modulus), (-1, 1)):
            y = q * start + r
            count = 0
            bits = []
            shift = Q(0)
            for i in range(depth):
                odd = y % 2
                bits.append(odd)
                count += odd
                step = sign * (1 - 2 * (i % 2)) * (2**70 + i + 1) if i % 3 == 0 else 0
                y = ((3 * y + q) // 2 if odd else y // 2) + step
                shift += Q((2 << i) * step, 3**count)
            c = (
                (r * shift.denominator + shift.numerator)
                * pow(q * shift.denominator, -1, modulus)
                % modulus
            )
            x = start + c
            for odd in bits:
                valid &= x % 2 == odd
                x = (3 * x + 1) // 2 if x % 2 else x // 2
            valid &= modulus * (q * x - y) == 3**count * (q * c - r - shift)
        check.check(f'corrected class translation at q={q}, depth {depth}', valid)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    scalars(check)
    for width in range(3, 5 if args.quick else 7):
        fibers(check, width)
    for width in range(4, 6 if args.quick else 9):
        corners(check, width)
    transfer(check, 4 if args.quick else 8)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
