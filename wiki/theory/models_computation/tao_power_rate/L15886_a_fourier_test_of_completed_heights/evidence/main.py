"""Check signed finite renewals, Gaussian moments, and mixed prefix classes.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15886_a_fourier_test_of_completed_heights/evidence/main.py
Full mode takes m<=6, thresholds through 64, and prefixes h<=s<=6
with up to two trits. Add --quick for m<=3, thresholds through 16,
and h<=s<=4 with up to one trit. Both use Python integers, fractions,
and the repository evidence tools. Expect a few seconds or less.
No asymptotic, prime comparison, or escape assertion is tested.
"""

from bisect import bisect_right
from fractions import Fraction as Q
from math import comb, gcd

from tools import Checker, evidence_parser


def height(x, m):
    """Compute the height at the odd clock by iterating U."""
    for _ in range(m):
        x = (3 * x + (x & -x)) // 2
    return Q(x << m, 3**m)


def renewals(depth, last, check):
    """Reconstruct both counts from shorter clocks, retaining every tie."""
    bound = last * 3**depth // 2**depth
    rows = []
    for m in range(depth + 1):
        row = sorted((height(x, m), x) for x in range(1, bound + 1))
        levels, mask, sign = [], [0], [0]
        for level, x in row:
            levels.append(level)
            mask.append(mask[-1] + 3 * (x % 3 == 2) - 1)
            sign.append(sign[-1] + 2 * (x % 2) - 1)
        rows.append((levels, mask, sign))

    cases = 0
    for m in range(1, depth + 1):
        levels, _, sign = rows[m]
        cuts = set(levels[: bisect_right(levels, last)])
        cuts.update(Q(x) for x in range(1, last + 1))
        for cut in sorted(cuts):
            total = signed = 0
            for j in range(1, m + 1):
                previous, mask, _ = rows[m - j]
                h = j
                while cut * 3**j >= 1 << h:
                    index = bisect_right(previous, cut * 3**j / (1 << h))
                    mass = Q(mask[index] + (index if j == m else 0), 3**j)
                    ways = comb(h - 1, j - 1)
                    shifted = 2 * comb(h - 2, j - 1) if h > j else 0
                    total += ways * mass
                    signed += (ways - shifted) * mass
                    h += 1
            count = bisect_right(levels, cut)
            check.check(f'unsigned at {m}, {cut}', total == count)
            check.check(f'signed at {m}, {cut}', signed == sign[count])
            cases += 1
    return cases


def cancellation(check):
    """Evaluate both coefficients of the integrated correction exactly."""
    for a in (Q(-1, 2), Q(-2, 5), Q(-3, 7)):
        second, fourth = 2 / a**2, 12 / a**4
        for w in (0, 1):
            linear = -Q(1, 2) - a * w / 2 - 3 * a / 4
            cubic = a**2 / 4 + a**3 / 8
            mean = -Q(w + 1, 2) + a * (2 + a) * second / 4
            mean -= a * (linear * second + cubic * fourth) / 2
            check.check(f'integrated correction at {a}, {w}', mean == 0)


def pair(x, length):
    """Follow the shortcut, counting odd departures."""
    count = 0
    for _ in range(length):
        if x % 2:
            x = 3 * x + 1
            count += 1
        x //= 2
    return x, count


def refinements(s, h, ell, check):
    """Check each finer class, then condition the first sign on the count."""
    modulus = 2**h * 3**ell
    classes = 0
    for a in range(1, modulus):
        if gcd(a, modulus) != 1:
            continue
        _, j = pair(a, h)
        counts = [0] * (s + 1)
        signs = [0] * (s + 1)
        for r in range(1 << s):
            x = a + r * modulus
            y, first = pair(x, h)
            z, i = pair(y, s)
            tag = f'{s}, {h}, {ell}, {a}, {r}'
            check.check(f'fixed prefix {tag}', first == j)
            lifted, count = pair(x + (modulus << s), h + s)
            check.check(f'step {tag}', lifted - z == 3 ** (j + ell + i))
            check.check(f'count {tag}', count == j + i)
            factor = Q(1 << (h + s), 3 ** (j + i))
            check.check(
                f'height {tag}',
                height(x, h + s + 2) == factor * height(z, h + s + 2 - j - i),
            )
            counts[i] += 1
            signs[i] += 2 * (y % 2) - 1
        tag = f'{s}, {h}, {ell}, {a}'
        moment = 0
        for i, count in enumerate(counts):
            check.check(f'words {tag}, {i}', count == comb(s, i))
            check.check(f'sign {tag}, {i}', s * signs[i] == count * (2 * i - s))
            moment += count * (2 * i - s) ** 2
        check.check(f'second moment {tag}', moment == s * (1 << s))
        classes += 1
    return classes


def main():
    """Check all finite rows and prefix classes on the selected grid."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    depth, last, bits, trits = (3, 16, 4, 1) if args.quick else (6, 64, 6, 2)
    cuts = renewals(depth, last, check)
    check.check('clock and cutoff grid', cuts == (77 if args.quick else 566))
    cancellation(check)
    classes = sum(
        refinements(s, h, ell, check)
        for s in range(1, bits + 1)
        for h in range(1, s + 1)
        for ell in range(trits + 1)
    )
    print('Height cuts and prefix classes', cuts, classes)
    check.check('unit class grid', classes == 3**trits * (2 ** (bits + 1) - 2 - bits))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
