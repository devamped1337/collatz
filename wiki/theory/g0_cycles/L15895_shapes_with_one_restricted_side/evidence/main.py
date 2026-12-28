"""Test the two triangular comparisons and the four side choices of L15895.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15895_shapes_with_one_restricted_side/evidence/main.py
Enumerate fourth-root words through length four and translated shapes at K=8,
or through length three and K=5 with --quick. Python integer arithmetic, a
few seconds or less. This cannot test the transforms or asymptotic moments.
"""

from itertools import combinations, product

from tools import Checker, evidence_parser


def square(phases):
    """Squared modulus of a sum of fourth roots given by their exponents."""
    real = imag = 0
    for phase in phases:
        real += (1, 0, -1, 0)[phase % 4]
        imag += (0, 1, 0, -1)[phase % 4]
    return real * real + imag * imag


def triangles(check, word):
    n = len(word)
    gaps = range(1 - n, n)
    pairs = {r: [j for j in range(n) if 0 <= j + r < n] for r in gaps}
    corr = {
        (r, s): square(word[j] - word[j + r] + s * j for j in pairs[r])
        for r in gaps
        for s in range(4)
    }
    for width in range(1, n + 1):
        # Multiply every triangle by its width to keep the calculation integral.
        coeff = {}
        for d in gaps:
            coeff[d] = sum(
                square(word[j] - word[j + d] for j in pairs[d] if k <= j < k + width)
                for k in range(1 - width, n)
            )
        center = sum(coeff.values())
        for s in range(4):
            direct = sum(max(width - abs(r), 0) * corr[r, s] for r in gaps)
            real = sum(coeff[d] * (1, 0, -1, 0)[(-s * d) % 4] for d in gaps)
            imag = sum(coeff[d] * (0, 1, 0, -1)[(-s * d) % 4] for d in gaps)
            check.check(
                f'centered twist {word}, {width}, {s}',
                imag == 0 and direct == real <= center,
            )
        for u in range(2 - 2 * n, 2 * n - 1):
            shifted = sum(max(width - abs(r - u), 0) * corr[r, 0] for r in gaps)
            check.check(f'translated triangle {word}, {width}, {u}', shifted <= center)


def shapes(check, k):
    for small, large in ((0, 1), (0, 2), (1, 3), (2, 3)):
        images = set()
        count = 0
        for a, b, c in combinations(range(1, 2 * k + 1), 3):
            base = (0, a, b, c)
            other = [j for j in range(4) if j not in (small, large)]
            if (other[0] in (0, 3)) != (large in (0, 3)):
                other.reverse()
            for shift in range(k):
                image = tuple(base[j] + shift for j in (large, small, *other))
                i, j, x, y = image
                check.check(
                    f'pair at {base}, {small}, {large}, {shift}',
                    i - j == base[large] - base[small]
                    and {i, x} in ({shift, shift + c}, {shift + a, shift + b})
                    and min(image) == shift
                    and max(image) < 3 * k,
                )
                images.add(image)
                count += 1
        check.check(f'distinct images {small}, {large}', len(images) == count > 0)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    for n in range(2, 4 if args.quick else 5):
        for tail in product(range(4), repeat=n - 1):
            triangles(check, (0, *tail))
    shapes(check, 5 if args.quick else 8)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
