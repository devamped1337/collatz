"""Check the tangent bounds, conditional trits, and inverse image intervals.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15505_sharp_range_for_parity_continuations/evidence/main.py
Both modes take a few seconds or less with repository tools. Arithmetic
is integral or rational. The quick run keeps all eight tangent proofs
and reduces the depths for the two finite comparisons. Neither mode
tests an asymptotic error term or verifies an imported theorem.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import ceil

from tools import Checker, evidence_parser


def series(x):
    """Enclose ln(x) on the reduced interval using the positive tail."""
    if not 1 <= x <= 2:
        raise ValueError('log argument outside the reduced interval')
    t = (x - 1) / (x + 1)
    low = 2 * sum(t**j / j for j in range(1, 26, 2))
    return low, low + 2 * t**27 / (27 * (1 - t * t))


def log_bounds(x):
    """Enclose log base two on positive rationals."""
    k = x.numerator.bit_length() - x.denominator.bit_length()
    x /= Q(2) ** k
    if x < 1:
        k -= 1
        x *= 2
    low, high = series(x)
    l2, u2 = series(Q(2))
    return k + low / u2, k + high / l2


def tangent(kind, point, price, slope, left, right):
    """Minimize both tangent endpoints over enclosing boxes."""
    q, rho, s, left, right = map(Q, (point, price, slope, left, right))
    theta_bounds = log_bounds(Q(3))
    v_bounds = [1 / t for t in theta_bounds]
    entropy = [
        q * a + (1 - q) * b for a, b in zip(log_bounds(1 / q), log_bounds(1 / (1 - q)))
    ]
    derivative = log_bounds((1 - q) / q)
    margins = []
    for theta, v, h, change in product(theta_bounds, v_bounds, entropy, derivative):
        if kind == 'width':
            # The slope column gives the extra coefficient in W_s.
            factor = 1 + s - (1 - v) / q
            value = 1 + s * (1 - Q(2, 3) ** 9) - factor * h
            rate = -factor * change - (1 - v) * h / q**2
        else:
            if kind == 'low':
                value = (1 - (1 - theta * q) * h - rho * theta * q) / (1 - rho)
                rate = (theta * (h - rho) - (1 - theta * q) * change) / (1 - rho)
            elif kind == 'high':
                value = 1 - (1 - v / q) * h / (1 - rho)
                rate = -((1 - v / q) * change + v * h / q**2) / (1 - rho)
            else:
                raise ValueError('unknown tangent')
            value -= s * (q - Q('.41'))
            rate -= s
        for x in (left, right):
            margins.append(value - (theta - 1) + (x - q) * rate)
    return min(margins)


def check_tangents(check):
    low, high = log_bounds(Q(3))
    check.check(
        'log bounds for the interval endpoints', Q('1.5849') < low < high < Q('1.585')
    )
    # Function, point, price, slope or bonus, interval, lower bound.
    rows = [
        ('low', '.2732', 0, '.54', 0, '.5', '.009'),
        ('high', '.896', 0, '.54', '.63', 1, '.009'),
        ('low', '.3166', '.5', '.163', 0, '.5', '.009'),
        ('high', '.8464', '.5', '.163', '.63', 1, '.009'),
        ('low', '.305', '.5', 0, 0, '.5', '.0004'),
        ('width', '.68', 0, 0, '.63', '.68', '.0004'),
        ('width', '.70788', 0, '.024', '.68', '.74', '.0004'),
        ('width', '.74', 0, 0, '.74', 1, '.0004'),
    ]
    for kind, point, rho, slope, left, right, lower in rows:
        margin = tangent(kind, point, rho, slope, left, right)
        check.check(f'{kind} tangent at {point} exceeds {lower}', margin > Q(lower))


def trits(q, depth):
    """Count Y_n exactly by prepending a geometric gap modulo a period."""
    a, d = q.numerator, q.denominator
    law = [1]
    for n in range(1, depth + 1):
        size = 3**n
        period = 2 * (size // 3)
        counts = [0] * size
        for g in range(1, period + 1):
            weight = a * (d - a) ** (g - 1) * d ** (period - g)
            unit = pow(2, -g, size)
            for y, mass in enumerate(law):
                counts[(1 + 3 * y) * unit % size] += mass * weight
        if sum(counts) != sum(law) * (d**period - (d - a) ** period):
            return False
        if n > 1:
            # The two nonconstant Fourier coefficients have the same modulus.
            bound = q**2 / (1 + (1 - q) + (1 - q) ** 2)
            worst = max(
                Q(3 * sum(c * c for c in row) - sum(row) ** 2, 2 * sum(row) ** 2)
                for u in range(size // 3)
                if sum(row := counts[u :: size // 3])
            )
            if worst > bound or (n == 2 and worst != bound):
                return False
        law = counts
    return True


def forward(x, length):
    odd = 0
    for _ in range(length):
        odd += x % 2
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return odd, x


def leaves(y, length, k):
    """List all starts with the specified count by unpruned inversion."""
    if k == 0:
        yield y << length
        return
    if k < length:
        yield from leaves(2 * y, length - 1, k)
    if y % 3 == 2:
        yield from leaves((2 * y - 1) // 3, length - 1, k - 1)


def aligned(length, block, stride):
    """Compare every low-count image and leaf class in (20)."""
    first, last = block << length, (block + stride) << length
    cutoff = 36 * length // 100
    actual = Counter()
    for x in range(first + 1, last + 1):
        k, y = forward(x, length)
        if not block * 3**k < y <= (block + stride) * 3**k:
            return False
        if k <= cutoff:
            actual[k, y, x % stride] += 1
    expected = Counter()
    for k in range(cutoff + 1):
        for y in range(block * 3**k + 1, (block + stride) * 3**k + 1):
            for x in leaves(y, length, k):
                if not first < x <= last:
                    return False
                expected[k, y, x % stride] += 1
    return actual == expected


def octave(length, start):
    """Check both real interval inclusions and the inner residue coverage."""
    cutoff = 36 * length // 100
    scale = start / (1 << length)
    for x in range(ceil(start), ceil(2 * start)):
        k, y = forward(x, length)
        if k <= cutoff and not scale * 3**k <= y <= 2 * scale * 3**k + Q(3, 2) ** k:
            return False
    for k in range(1, cutoff + 1):
        lo = ceil(scale * 3**k + Q(3, 2) ** k)
        hi = ceil(2 * scale * 3**k)
        if hi - lo < 3 ** (k - 1):
            return False
        for y in range(lo, hi):
            if any(not start <= x < 2 * start for x in leaves(y, length, k)):
                return False
    return True


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    check_tangents(check)
    depth, limit = (3, 6) if args.quick else (5, 11)
    for q in map(Q, ('.68', '.70788', '.74')):
        check.check(
            f'conditional trits at bias {q} through depth {depth}', trits(q, depth)
        )
    for length in range(1, limit + 1):
        blocks = (0, 1, 4, 2**80 + 7)
        check.check(
            f'aligned intervals at length {length}',
            all(aligned(length, d, w) for d, w in product(blocks, (1, 3, 9))),
        )
        size = 1 << length
        starts = (Q(size), Q(3 * size, 2), size + Q(1, 3), 2 * size - Q(1, 3))
        check.check(
            f'octave boundaries at length {length}',
            all(octave(length, x) for x in starts),
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
