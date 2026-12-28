"""Check exact Walsh inversion and the affine lift on small cubes.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15457_low_digits_of_the_walsh_sample/evidence/main.py
Uses repository tools, integers, and fractions. Both modes take a few seconds
or less. --quick reduces both cube dimensions. These are finite identities,
without an estimate on convergence of the distance or low hit probabilities.
"""

from fractions import Fraction as Q
from itertools import product

from tools import Checker, evidence_parser


def sign(mask, x):
    return (-1) ** ((mask & x).bit_count())


def walk(x, steps):
    odd = 0
    for _ in range(steps):
        odd += x % 2
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return x, odd


def finite_gaps(check, u, t):
    """Compare the distance form with squares of level-set coefficients."""
    low = range(2**u)
    high = range(2**t)
    lifts = [walk(v, u) for v in low]
    gaps = []
    correct = True
    for m in high:
        row = []
        for v, (offset, count) in enumerate(lifts):
            y, after = walk(3**count * m + offset, t)
            correct &= walk((m << u) + v, u + t) == (y, count + after)
            row.append(count + after)
        gaps.append(row)
    check.check(f'joint site and count lift at u={u}', correct)

    distances = {
        (v, w): sum(abs(row[v] - row[w]) for row in gaps)
        for v, w in product(low, repeat=2)
    }
    correct = True
    masses = {}
    for mask in range(1, 2**u):
        masses[mask] = -sum(
            sign(mask, v ^ w) * distances[v, w] for v, w in product(low, repeat=2)
        )
        squares = 2 * sum(
            sum(sign(mask, v) for v in low if row[v] > level) ** 2
            for row in gaps
            for level in range(u + t)
        )
        correct &= masses[mask] == squares
    check.check(f'distance transform on nonempty patterns at u={u}', correct)
    correct = True
    for flip in low:
        odd_mass = sum(mass for mask, mass in masses.items() if sign(mask, flip) < 0)
        correct &= 2 * odd_mass == len(low) * sum(distances[v, v ^ flip] for v in low)
    check.check(f'inverse parity transform for every mask at u={u}', correct)


def walsh_cube(check, u, t):
    """Compute an entire Walsh table and compare with the flip-refresh test."""
    size = 2 ** (u + t)
    values = [int(walk(x, u + t)[1] >= (u + t) // 2) for x in range(size)]
    coeff = [
        sum(value * sign(mask, x) for x, value in enumerate(values))
        for mask in range(size)
    ]
    check.check('nonzero centered Walsh mass', sum(c * c for c in coeff[1:]) > 0)
    correct = True
    for flip, refresh in product(range(2**u), repeat=2):
        words = [i for i in range(2**u) if not i & ~refresh]
        energy = sum(
            (values[x] - values[((x ^ flip) & ~refresh) | word]) ** 2
            for x in range(size)
            for word in words
        )
        transform = sum(
            c * c * (1 - (0 if mask & refresh else sign(mask, flip)))
            for mask, c in enumerate(coeff)
        )
        correct &= energy * size == 2 * len(words) * transform
    check.check(f'flip and refresh on all low masks at u={u}', correct)


def branches(check):
    correct = True
    denominator = False
    for d, intercept in product(range(7), range(-12, 13)):
        for x in (0, 1):
            # z gives x after one step on the selected parity branch.
            rows = []
            for bit in (0, 1):
                z = Q(2 * x - bit, 3**bit)
                y = 3**d * z + intercept
                other = (bit + intercept) % 2
                rows.append((3**other * y + other) / 2)
            slope = 3 ** (d + intercept % 2)
            changed = rows[0] + slope * (Q(x, 3) - x)
            if intercept % 2:
                predicted = changed / 3 - Q(1 + 3**d, 6)
            else:
                predicted = 3 * changed + Q(1 - 3**d, 2)
            correct &= predicted == rows[1]
            denominator |= predicted.denominator == 3
    check.check('both affine child identities', correct)
    check.check('nonintegral branch before reordering', denominator)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    limit = 3 if args.quick else 5
    for u in range(1, limit + 1):
        finite_gaps(check, u, limit)
    walsh_cube(check, limit - 1, limit - 1)
    branches(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
