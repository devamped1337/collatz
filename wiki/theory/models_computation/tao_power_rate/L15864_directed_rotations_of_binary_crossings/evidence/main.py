"""Test the inverse rows and both finite arrangements of ordered crossings.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15864_directed_rotations_of_binary_crossings/evidence/main.py
Add --quick for smaller ranges. Both modes take a few seconds or less.
Use the repository tools and exact integer and rational arithmetic.
The rotations for finite stages are rational. The tests do not establish
irrationality estimates, limiting behavior, or the existence of escape.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from math import comb, floor

from tools import Checker, evidence_parser


def endpoint(x, n):
    """Return the site and odd count from forward shortcut steps."""
    j = 0
    for _ in range(n):
        if x % 2:
            x = 3 * x + 1
            j += 1
        x //= 2
    return x, j


def crossing(x, n, b):
    """Use a rational multiplier b for the binary grid."""
    y, j = endpoint(x, n)
    lo = Q(y << n, 3**j)
    while b / 2 >= lo:
        b /= 2
    while b < lo:
        b *= 2
    return 1 / b if y % 2 and b < lo + Q(1 << n, 3 ** (j + 1)) else 0


def inverse_rows(check, depth):
    """One complete period of targets, with every positive preimage."""
    modulus = 3**depth
    rows = defaultdict(list)
    for x in range(1, 2 * modulus << depth):
        y, j = endpoint(x, depth)
        if modulus <= y < 2 * modulus:
            rows[y].append((x, j))

    totals = Counter()
    for y in range(modulus, 2 * modulus):
        counts = Counter(j for _, j in rows[y])
        totals.update(counts)
        for age in (0, 1, 4):
            for b in (Q(1), Q(3, 2), Q(y), y + Q(1, 3)):
                direct = sum(crossing(x, depth + age, b) for x, _ in rows[y])
                grouped = sum(
                    3**j * count * crossing(y, age, b * 3**j)
                    for j, count in counts.items()
                )
                check.check(
                    f'row {depth}, {y}, {age}, {b}', direct * 2**depth == grouped
                )
    for j in range(depth + 1):
        check.check(
            f'period mean at {depth}, {j}', 3**j * totals[j] == modulus * comb(depth, j)
        )


def shifts(v, window):
    """Use moving phases and three fixed phases including a half-grid tie."""
    for h in (0, 1, window - 1):
        yield h, -(h // 2) * v
    m = v.denominator
    for s in (Q(1, 3), Q(2, 7), Q(1, 2 * m)):
        b = -floor(m * s + Q(1, 2)) * pow(v.numerator, -1, m) % m
        yield 2 * b, s


def check_stage(check, name, v, n, window, rows):
    """Verify adjacency, time order, hits, and distance from the row center."""
    end = None
    previous = 0
    for t, lo, hi, indices in rows:
        check.check(f'{name} date {t}', previous < t < n)
        check.check(f'{name} endpoints at {t}', Q(9, 10) < lo < hi < 1)
        if end is not None:
            check.check(f'{name} adjacency at {t}', end == lo)
        previous, end = t, hi
        for h, s in shifts(v, window):
            check.check(f'{name} window at {t}, {s}', 0 <= h < window)
            age = n + h - t
            for j in indices:
                k = j + h // 2
                hit = (s + k * v) % 1
                check.check(
                    f'{name} hit {t}, {j}, {s}',
                    lo <= hit < hi and (2 * k - age) ** 2 <= age,
                )


def upper_stage(check, q):
    """Use q' = q squared minus one and an upper approximation."""
    e = Q(1, q * q - 1)
    v = (q - 1 - e) / q
    d = 2 * q
    n = 6 * d * q
    rows = []
    for j in reversed(range(d, 2 * d)):
        center = 1 - j * e
        rows.append((n - 2 * j * q, center - e / 2, center + e / 2, [j * q]))
    check_stage(check, f'upper {q}', v, n, d * q, rows)


def lower_stage(check, r):
    """Make q and q' coprime squares so H is integral."""
    q = r**2
    next_q = (50 * r + 1) ** 2
    height = r * (50 * r + 1)
    a = -pow(next_q, -1, q) % q
    v = Q(a, q) + Q(1, height**2)
    d = 2 * q
    n = 16 * height**2
    rows = []
    for ell in range(1, d + 1):
        center = 1 - Q(2 * d - ell, height)
        target = (center + 4 - Q(ell, q)) * height**2
        residue = ell * pow(a, -1, q) % q
        j = residue + q * round((target - residue) / q)
        check.check(f'lower rounding {q}, {ell}', 2 * abs(j - target) <= q)
        radius = Q(1, 2 * height)
        count = height // (4 * q)
        indices = range(j - count * q, j + count * q + 1, q)
        rows.append((n - 2 * j, center - radius, center + radius, indices))
    check_stage(check, f'lower {q}', v, n, 2 * height**2, rows)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    for depth in range(1, 3 if args.quick else 6):
        inverse_rows(check, depth)
    for r in ((2,) if args.quick else (2, 3, 4)):
        upper_stage(check, 24 * r + 1)
        lower_stage(check, r)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
