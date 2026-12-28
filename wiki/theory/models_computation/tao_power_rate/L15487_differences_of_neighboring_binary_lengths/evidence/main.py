"""Check the three-step plateau and three-phase identity exactly.

Run with uv run --no-sync python and this file from the repository root.
Check all rows of octaves starting at 15, 128, 1024 and 4096, and all
three-mark measures in units of 1/8. With --quick use the first two
octaves and units of 1/3. Both modes use integer arithmetic, fractions
and the repository tools. They take a few seconds or less and test no limit.
"""

from fractions import Fraction
from itertools import pairwise

from tools import Checker, evidence_parser


def plateau(y, j, errors):
    """Compare the odd sites and the integer lengths independently."""
    lifted = z = y
    z //= z & -z
    lengths, sites = [], []
    values = []
    for _ in range(j + 4):
        lengths.append(lifted.bit_length() - 1)
        values.append(lifted)
        sites.append(z)
        lifted = 3 * lifted + (lifted & -lifted)
        z = 3 * z + 1
        z //= z & -z
    for i in range(j + 1):
        if (lengths[i + 3] - lengths[i] == 6) != (sites[i + 2] == 1):
            errors.append(('plateau', y, i))

    if lengths[j + 3] - lengths[j] != 6 and len(set(sites[:j])) == j:
        if 20 * values[j] >= 29 * y * 3**j:
            errors.append(('product', y, j))
        if lengths[j] >= 2 * j + 2:
            errors.append(('cycle certificate', y, j))


def reading(q):
    # All arguments in the integration are at least one.
    return (q.numerator // q.denominator).bit_length() - 1


def angle_cells(q):
    # Integrate floor(log(3 q u)) - floor(log(q u)) over 1 <= u < 2.
    cuts = {Fraction(1), Fraction(2)}
    for scale in (q, 3 * q):
        cuts.add(2 ** (reading(scale) + 1) / scale)
    for u, v in pairwise(sorted(cuts)):
        yield v - u, reading(q * u), reading(3 * q * u)


def growth(q):
    return sum(width * (b - a) for width, a, b in angle_cells(q))


def contrast(masses, errors):
    """Compare the signed measure with the direct ordered-pair integral."""
    # Work with 2^r and 2^s to keep all breakpoints rational.
    e = sum(masses.values())
    kappa = sum(w / q for q, w in masses.items())
    selected = sum(
        w * width for q, w in masses.items() for width, a, _ in angle_cells(q) if a == 1
    )
    if selected != 2 * (e - kappa):
        errors.append(('escape angle', masses))

    values = []
    for s in (Fraction(1), Fraction(8, 7), Fraction(4, 3)):
        g = {q: growth(s * q) for q in masses}
        # Use uncentered growth. The constant theta cancels in both contrasts.
        total = -(1 - e) * sum(w * g[q] for q, w in masses.items())
        for q, w in masses.items():
            for r, v in masses.items():
                if q > r:
                    total += w * v * (g[q] - g[r])

        signed = 0
        for q, w in masses.items():
            weight = sum(v if q > r else -v for r, v in masses.items() if q != r)
            term = Fraction(2, 3) / (q * s)
            piece = 1 + term if q * s <= Fraction(4, 3) else 2 - term
            signed += w * (weight - (1 - e)) * piece
        if signed != total:
            errors.append(('signed measure', masses, s))
        values.append(total)
    left, mid, right = values
    if 14 * mid - 13 * left - right != e * (1 - e):
        errors.append(('three phases', masses))
    if 14 * (mid - left) < e * (1 - e):
        errors.append(('phase gap', masses))


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    errors = []
    starts = (15, 128) if args.quick else (15, 128, 1024, 4096)
    for start in starts:
        j = 0
        while 4 ** (j + 1) <= start * 3 ** (j + 1):
            j += 1
        for y in range(start, 2 * start + 1):
            plateau(y, j, errors)
    check.check(
        f'plateau and product on {len(starts)} octaves', not errors, str(errors[:1])
    )

    errors = []
    n = 3 if args.quick else 8
    for i in range(n + 1):
        for j in range(n + 1 - i):
            for k in range(n + 1 - i - j):
                contrast(
                    {
                        Fraction(1): Fraction(i, n),
                        Fraction(13, 12): Fraction(j, n),
                        Fraction(7, 6): Fraction(k, n),
                    },
                    errors,
                )
    check.check(
        f'phase contrasts and escape angle in units of 1/{n}',
        not errors,
        str(errors[:1]),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
