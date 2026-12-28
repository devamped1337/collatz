"""Check the binomial difference, Fourier weights, and kernel moments of L15488.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15488_joint_fourier_law_on_a_log_octave/evidence/main.py
from the repository root. Full and quick modes take a few seconds or less.
Use exact integers and fractions and python-flint real balls for finite
octaves. These checks do not establish convergence of the measures.
"""

from fractions import Fraction
from math import comb, factorial

from flint import arb, ctx

from tools import Checker, evidence_parser


def check_counts(check, steps, limit):
    """Compare pairs of independent counts to a single translated binomial."""
    for lag in range(limit + 1):
        lower = (3**lag).bit_length() - 1
        for wrap in range(lower, lower + 1 + (lag != 0)):
            n = 2 * steps + wrap
            counts = {}
            for i in range(steps + 1):
                for j in range(steps + wrap + 1):
                    gap = i - j + lag
                    pairs = comb(steps, i) * comb(steps + wrap, j)
                    counts[gap] = counts.get(gap, 0) + pairs
            expected = {r - steps - wrap + lag: comb(n, r) for r in range(n + 1)}
            check.check(f'steps {steps}, lag {lag}, wrap {wrap}', counts == expected)


def check_moments(check, cutoff, order):
    """Remove the same power of a and the same leading factor on both sides."""
    b = cutoff
    for r in range(order + 1):
        direct = Fraction()
        for j in range(r + 1):
            k = r - j
            mark = b**j * factorial(j) / (2 * j + 1)
            normal = (1 - b) ** k * factorial(2 * k) / (4**k * factorial(k))
            direct += comb(2 * r, 2 * j) * mark * normal
        transformed = sum(comb(r, j) * (-b) ** j / (2 * j + 1) for j in range(r + 1))
        transformed *= Fraction(factorial(2 * r), 4**r * factorial(r))
        check.check(f'cutoff {b}, moment {2 * r}', direct == transformed)


def visits_five(x):
    """Decide the mark on the two test octaves."""
    for _ in range(256):
        if x in (1, 5):
            return x == 5
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    raise ValueError('test trajectory unresolved')


def integral(x, size):
    """Integrate the order-size Fejer kernel from zero to x."""
    value = x
    for k in range(1, size):
        value += (size - k) * (2 * k * x).sin_pi() / (size * k * arb.pi())
    return value


def check_octave(check, height, size, lags):
    """Compute the centered autocorrelation by integration and by coefficients."""
    theta = arb(3).log() / arb(2).log()
    start = 2**height
    points = [arb(x).log() / arb(2).log() - height for x in range(start, 2 * start + 1)]
    hits = [i for i in range(start) if visits_five(start + i)]
    cells = [(points[i], points[i + 1]) for i in hits]
    mean = sum(hi - lo for lo, hi in cells)
    energy = []
    for k in range(1, size):
        real = sum((2 * k * hi).sin_pi() - (2 * k * lo).sin_pi() for lo, hi in cells)
        imag = sum((2 * k * hi).cos_pi() - (2 * k * lo).cos_pi() for lo, hi in cells)
        weight = (size - k) / (2 * k * size * arb.pi())
        energy.append(2 * weight**2 * (real**2 + imag**2))
    check.check(f'nonconstant smoothed mark at {height}', sum(energy) > 0)

    # Integrate against the maximal runs on which the mark is one.
    runs = []
    for i in hits:
        if runs and runs[-1][1] == i:
            runs[-1] = (runs[-1][0], i + 1)
        else:
            runs.append((i, i + 1))

    def smoothed(u):
        return sum(
            integral(u - points[lo], size) - integral(u - points[hi], size)
            for lo, hi in runs
        )

    count = 2 * size - 1
    samples = [(arb(j) / count, smoothed(arb(j) / count)) for j in range(count)]
    for lag in lags:
        shift = lag * theta
        direct = sum(v * smoothed(u - shift) for u, v in samples) / count - mean**2
        spectral = sum(v * (2 * k * shift).cos_pi() for k, v in enumerate(energy, 1))
        error = direct - spectral
        check.check(
            f'height {height}, kernel order {size}, lag {lag}',
            error.contains(0) and abs(error) < arb(2) ** -100,
        )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    ctx.prec = 192
    check_counts(check, 3, 3)
    check_moments(check, Fraction(1, 2), 4)
    check_octave(check, 5, 4, (0, 1, 3))
    if not args.quick:
        check_counts(check, 17, 12)
        for cutoff in (Fraction(1, 8), Fraction(2, 3), Fraction(19, 20)):
            check_moments(check, cutoff, 10)
        check_octave(check, 8, 8, (0, 1, 2, 5, 13))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
