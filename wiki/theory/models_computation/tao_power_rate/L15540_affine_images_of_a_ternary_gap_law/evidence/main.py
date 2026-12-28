"""Construct and replay synchronized shortcut paths, and test residual maps.

Run at the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15540_affine_images_of_a_ternary_gap_law/evidence/main.py
Use repository tools and exact integers and fractions. Both modes take a
few seconds or less. Quick mode shortens the shift and prefix grids.
No finite sample proves the affine classification.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import product

from tools import Checker, evidence_parser


def walk(start, steps):
    """Record the sites of odd departures and the final site."""
    odd = []
    x = start
    for i in range(steps):
        if x % 2:
            odd.append(i)
            x = 3 * x + 1
        x //= 2
    return len(odd), x, odd


def image(word, x):
    for gap in reversed(word):
        x = Q(3 * x + 1, 1 << gap)
    return x


def valuation(n):
    return (n & -n).bit_length() - 1


def synchronize(e, shift):
    y, steps = 1, e + 1
    # Replay from the starts after every new choice of low bits.
    while True:
        left = walk(y << e, steps)
        right = walk((y << e) + shift, steps)
        (i, x, _), (j, z, _) = sorted((left, right))
        h = j - i
        c = z - 3**h * x
        if h:
            bits = 1
            residue = int(c % 2 or c == 0 or valuation(c) > valuation(3**h - 1))
        elif c == 0:
            break
        elif c % 2 == 0:
            bits, residue = 1, 0
        elif c == 1:
            bits, residue = 3, 4
        else:
            bits, residue = 2, 1 if c % 4 == 1 else 2
        lift = (residue - x) * pow(3**i, -1, 1 << bits) % (1 << bits)
        y += lift << (steps - e)
        steps += bits
        if steps > 1000:
            raise ArithmeticError(('construction did not finish', e, shift))

    y += (2 * abs(shift) + 2 + (x + 1) % 2) << (steps - e)
    other = (y << e) + shift
    paths = []
    for start, duration in ((y, steps - e), (other, steps)):
        count, end, times = walk(start, duration)
        if start <= 0 or not times or times[0] or not end % 2 or count != i:
            raise ArithmeticError(('odd cuts', e, shift, start))
        times.append(duration)
        paths.append((end, tuple(reversed([b - a for a, b in zip(times, times[1:])]))))
    (end, v), (target, u) = paths
    if end != target or (u == v) != (e == shift == 0):
        raise ArithmeticError(('synchronization', e, shift, paths))
    # Check both affine coefficients without using the common endpoint.
    for t in (0, 1):
        if image(u, (t << e) + shift) != image(v, t):
            raise ArithmeticError(('affine mismatch', e, shift, paths))


def residuals(check, largest_gap):
    # The maps are F_1 and F_2 composed with the inverse of F_1, respectively.
    for k, translation, slope in ((1, Q(1, 2), Q(3, 2)), (0, Q(0), Q(1, 2))):
        counts = Counter()
        gaps = range(1, largest_gap + 1)
        for w in product(gaps, repeat=2):
            for v in product(gaps, repeat=2 + k):
                offset = image(v, 0)
                factor = image(v, 1) - offset
                c = (translation + slope * image(w, 0) - offset) / factor
                if c.denominator % 3 == 0:
                    counts['disjoint'] += 1
                    continue
                relative = slope * (image(w, 1) - image(w, 0)) / factor
                if relative < 1:
                    c, relative = -c / relative, 1 / relative
                    counts['inverse'] += 1
                elif relative > 1:
                    counts['direct'] += 1
                else:
                    counts['unit'] += 1
                if (
                    c.denominator != 1
                    or relative.denominator != 1
                    or (c + relative) % 2 != 1
                ):
                    raise ArithmeticError(('residual parity', k, v, w, c, relative))
                expected = (1, *w) if k else (w[0] + 1, w[1])
                if (v == expected) != (relative == 1 and c == 0):
                    raise ArithmeticError(('prefix match', k, v, w))
        check.check(
            f'compatible and incompatible pairs for ternary valuation {k}',
            sum(counts.values()) == largest_gap ** (4 + k)
            and set(counts) == {'disjoint', 'direct', 'inverse', 'unit'},
            str(counts),
        )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    top, limit = (4, 32) if args.quick else (8, 128)
    tested = 0
    for e in range(top + 1):
        for shift in range(-limit, limit + 1):
            if ((1 << e) + shift) % 2:
                synchronize(e, shift)
                tested += 1
    check.check('all admissible shifts', tested == (top + 1) * limit + 1, str(tested))
    residuals(check, 3 if args.quick else 5)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
