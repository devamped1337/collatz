"""Check finite identities for the random arrival profiles in L15370.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/evidence/main.py
from the repository root. Both modes use tools and python-flint
with exact integer, rational and polynomial arithmetic.
Both modes check lifts at n=5 with K=5,6, stops through eight steps,
padded correlations at n=6 and the variance constants. Allow a few
seconds. No finite test checks the asymptotic estimates or Brownian law.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction
from math import comb

from flint import fmpz_poly

from tools import (
    Checker,
    evidence_parser,
    hitting_time,
    log2_enclosure,
    orbit,
    prefix_affine,
)


def row(j: int, y: int, c: int, bits: int) -> tuple[int, int]:
    """Keep both the adjusted count and the site after the second block."""
    start = 3**j * c + y
    _, count, offset = prefix_affine(start, bits)
    return j + count, (3**count * start + offset) >> bits


def check_projection(checker: Checker, n: int, bits: int) -> None:
    """Project each pair onto a full interval for its lower slope."""
    depth = 16 * n
    base = 2**bits
    middle = depth // 2
    outcomes = set()
    for low in range(middle - 2, middle + 2):
        for gap in range(3):
            high = low + gap
            for z, w in ((1, 2), (2, 1), (1, 1)):
                offset = w - 3**gap * z
                # Use consecutive positive representatives for the lower
                # start. Their paired higher starts are also positive.
                projected = {}
                for a in range(base, 2 * base):
                    b = 3**gap * a + offset
                    left = orbit(a, bits)
                    right = orbit(b, bits)
                    same = left[-1] == right[-1]
                    count = sum(x % 2 for x in left[:-1])
                    other = sum(x % 2 for x in right[:-1])
                    projected[a % base] = same and count == other + gap

                residues = set()
                for c in range(base):
                    index = (3**low * c + z) % base
                    residues.add(index)
                    i, x = row(low, z, c, bits)
                    j, y = row(high, w, c, bits)
                    outcomes.add((i == j, x == y))
                    if projected[index] != (i == j and x == y):
                        raise ArithmeticError(('projection', low, gap, z, w, c))
                if len(residues) != base:
                    raise ArithmeticError(('lower slope', low))
    checker.check(f'all four comparison outcomes K={bits}', len(outcomes) == 4)

    # Remove the unit translation for the common input to the rows.
    shift = 2
    words = [3 ** (middle - shift) * c % base for c in range(base)]
    checker.check(f'common word K={bits}', len(set(words)) == base)
    for j in range(middle - shift, middle + shift + 1):
        counts = Counter()
        for c, word in enumerate(words):
            start = 3 ** (shift + j - middle) * word % base
            count = prefix_affine(start + base, bits)[1]
            if count != prefix_affine(3**j * (base + c), bits)[1]:
                raise ArithmeticError(('shared word', j, c))
            counts[count] += 1
        checker.check(
            f'projected count law K={bits} j={j}',
            counts == {h: comb(bits, h) for h in range(bits + 1)},
        )

    # Sum the three variance contributions in the basis (1, theta).
    # Use the translated central row for both the common fluctuation
    # and the mean width of the residual clock.
    values = [row(middle, 1, c, bits)[0] for c in range(base)]
    mean = Fraction(sum(values), base)
    variance = sum((j - mean) ** 2 for j in values) / base
    length = n + depth + bits
    checker.check(
        f'variance decomposition K={bits}',
        (2 * n + 4 * variance, mean - 2 * variance) == (n + length - depth, middle),
    )


def check_lifts(checker: Checker, n: int, bits: int) -> None:
    """Read each clipped progression directly and also via its two blocks."""
    size = 2**n
    base = 2**bits
    depth = 16 * n
    cut = depth + bits
    q = 2**cut + 1
    shifts = set()
    results = set()
    pairs = 0
    for c in range(base * size // 8):
        t, low = divmod(c, base)
        r = c << depth
        indices = [
            v
            for v in range(size // 2, 2 * size + 1)
            if q * size <= q * v + r < 2 * q * size
        ]
        first = size + int(low == 0 and t > 0)
        if [v + t for v in indices] != list(range(first, first + size)):
            raise ArithmeticError(('clipping', n, bits, c))
        shifts.add(first - size)
        group, end = row(depth // 2, 1, low, bits)
        for v in indices:
            old = orbit(v, depth)
            j = sum(x % 2 for x in old[:-1])
            total, last = row(j, old[-1], low, bits)
            u = v + t
            start = q * v + r
            path = orbit(start, cut)
            if not (
                min(path) > 2
                and path[depth] == 3**j * (base * u + low) + old[-1]
                and sum(x % 2 for x in path[:-1]) == total
                and path[-1] == 3**total * u + last
                and last < 2 * 3**total
            ):
                raise ArithmeticError(('lift', n, bits, v, c))

            # On successful comparisons, test the first visit against
            # the representative row without using the original suffix.
            if (total, last) != (group, end):
                continue
            h = hitting_time(start, 1, max_steps=5000)
            residual = hitting_time(3**group * u + end, 1, max_steps=5000)
            if h is None or residual is None or h != cut + residual:
                raise ArithmeticError(('first visit', start))
            # Twice the centered time in the basis (1, log2(3)).
            direct = (2 * (h - cut - n), -h)
            fresh = (2 * (residual - n), -residual - 2 * group)
            if direct != (fresh[0], fresh[1] + 2 * group - cut):
                raise ArithmeticError(('deadline', start))
            results.add(2 ** max(0, direct[0]) <= 3**h)
            pairs += j != depth // 2
    checker.check(
        f'clipping and nontrivial matches n={n} K={bits}',
        shifts == {0, 1} and pairs > 0 and len(results) == 2,
    )


def transform(values: dict[int, int], h: int, period: int) -> fmpz_poly:
    """Encode the unnormalized transform at h as a polynomial in one root."""
    coefficients = [0] * period
    for x, weight in values.items():
        coefficients[-h * x % period] += weight
    return fmpz_poly(coefficients)


def check_padding(checker: Checker) -> None:
    """Compare the full cyclic energy to the correlations in each class."""
    n = 6
    size = 2**n
    depth = 16 * n
    bits = 5
    group, end = row(depth // 2, 1, 3, bits)
    sample = range(size, 2 * size)
    indices = range(size // 2, 2 * size + 1)

    # Clear the denominator in the empirical centering of a clock bin.
    selected = {v for v in indices if hitting_time(v, 1, max_steps=5 * n) is not None}
    weights = {v: len(indices) * (v in selected) - len(selected) for v in indices}
    test = {}
    for u in sample:
        h = hitting_time(3**group * u + end, 1, max_steps=5000)
        if h is None:
            raise ArithmeticError(('residual clock', u))
        test[u] = int(2 ** max(0, 2 * (h - n)) <= 3 ** (depth + bits + h))
    checker.check(
        'nonconstant test and centered clock bin',
        0 < sum(test.values()) < size
        and min(weights.values()) < 0 < max(weights.values()),
    )

    for modulus in (1, 3, 5, 7):
        period = 8 * ((size + modulus - 1) // modulus)
        phi = fmpz_poly.cyclotomic(period)
        recovered = Counter()
        for b in range(modulus):
            for a in range(modulus):
                # Keep a+b unreduced. A carry here changes the shift.
                w = {
                    (v - a) // modulus: weights[v] for v in indices if v % modulus == a
                }
                data = {
                    (u - a - b) // modulus: test[u]
                    for u in sample
                    if (u - a - b) % modulus == 0
                }
                cyclic = {
                    k: sum(
                        value * data.get((r + k) % period, 0) for r, value in w.items()
                    )
                    for k in range(period)
                }
                for t in range(b, size // 8, modulus):
                    recovered[t] += cyclic[(t - b) // modulus]

                # At every frequency check the sign in the correlation
                # formula before summing its squared modulus.
                energy = fmpz_poly()
                for h in range(period):
                    product = transform(w, -h, period) * transform(data, h, period)
                    if (transform(cyclic, h, period) - product) % phi:
                        raise ArithmeticError(('frequency', modulus, a, b, h))
                    conjugate = transform(w, h, period) * transform(data, -h, period)
                    energy += product * conjugate
                direct = period * sum(x * x for x in cyclic.values())
                if (energy - direct) % phi:
                    raise ArithmeticError(('Parseval', modulus, a, b))
        checker.check(
            f'padded classes and Parseval M={modulus}',
            all(
                recovered[t] == sum(test[u] * weights[u - t] for u in sample)
                for t in range(size // 8)
            ),
        )


def check_stops(checker: Checker) -> None:
    """Rebuild each image class on the interval from its stopped word."""
    size = 1024
    for height in (1, 2):
        classes = defaultdict(list)
        for v in range(size // 2, 2 * size + 1):
            path = orbit(v, 8)
            j = 0
            for m, x in enumerate(path[:-1], 1):
                j += x % 2
                if 2**m >= 2**height * 3**j:
                    classes[m, v % 2**m].append(path[m])
                    break

        counts = Counter()
        for (m, residue), values in classes.items():
            _, j, offset = prefix_affine(residue + 2**m, m)
            step = 3**j
            # Invert the real endpoints and keep the congruence on the
            # image. No use of the first or last observed value.
            first = (step * (size // 2) + offset + 2**m - 1) >> m
            stop = ((step * (2 * size) + offset) >> m) + 1
            target = offset * pow(2**m, -1, step) % step
            expected = list(range(first + (target - first) % step, stop, step))
            if not (
                expected == values
                and 2**height * step <= 2**m < 2 ** (height + 1) * step
            ):
                raise ArithmeticError(('stopped word', m, residue))
            counts[m, j] += 1
        checker.check(
            f'distinct scales and fair weights H={height}',
            len({Fraction(2**m, 3**j) for m, j in counts}) == len(counts) > 1
            and sum(c << (8 - m) for (m, j), c in counts.items()) < 256
            and all(c <= comb(m, j) for (m, j), c in counts.items()),
        )


def check_variance(checker: Checker) -> None:
    """Use rational enclosures for the common count and error budgets."""
    lo, hi = log2_enclosure(3, 64)
    gamma_min = 1 - hi / 2
    gamma_max = 1 - lo / 2
    scale = 2**200
    block = scale >> 30
    # Divide the elementary length condition by D. Bound a_0 squared
    # via the fresh width n + K - s + theta (D+s)/2 at the mean count.
    width_min = Fraction(1, 16) + scale - block + lo * (1 + block) / 2
    width_max = Fraction(1, 16) + scale - block + hi * (1 + block) / 2
    checker.check(
        'elementary length and slope',
        scale - block >= 2**27 * (1 + block)
        and 81 * gamma_min * block * 2**30 > 16 * width_max
        and 16 * gamma_max * block < width_min,
    )
    # Bound the coupling loss and subtract it from the angular estimate
    # before squaring. All coefficients are relative to rho squared.
    loss = Fraction(1, 2**80)
    gain = Fraction(16 * 4 * 7, 17 * 9 * 22 * 2**15)
    checker.check(
        'positive covariance and variance margin',
        64 * gamma_min * block * loss**2 > 9
        and gain > loss
        and (gain - loss) ** 2 > Fraction(1, 2**36),
    )


def main() -> int:
    """Run the same finite checks in both modes."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for bits in (5, 6):
        check_projection(checker, 5, bits)
        check_lifts(checker, 5, bits)
    check_stops(checker)
    check_padding(checker)
    check_variance(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
