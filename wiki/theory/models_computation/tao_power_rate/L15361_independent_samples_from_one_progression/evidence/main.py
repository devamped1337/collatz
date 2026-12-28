"""Check finite parts of L15361 at two lifts and on finite label laws.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15361_independent_samples_from_one_progression/evidence/main.py
from the repository root. Both modes use integers, rationals and tools.
Allow a few seconds. No finite model tests the Gaussian limit or the
existence or density of escapes and additional cycles.
"""

from __future__ import annotations

from collections import Counter
from itertools import product
from math import comb, gcd, isqrt, prod

from tools import (
    Checker,
    evidence_parser,
    hitting_time,
    log2_enclosure,
    orbit,
    prefix_affine,
    sign_log2_form,
)


def check_clock(old: int, new: int, depth: int, width: int, u: int) -> None:
    """Split an observed hit at the copied prefix and track the odd count."""
    path = orbit(old, depth)
    word, j, _ = prefix_affine(new, depth)
    if word != tuple(x % 2 for x in path[:-1]):
        raise ArithmeticError(('copy', old, new))
    endpoint = 3**j * u + path[-1]
    if orbit(new, depth)[-1] != endpoint:
        raise ArithmeticError(('endpoint', old, new))

    # Compare independently measured first arrivals. A cap is a hard failure.
    h = hitting_time(new, 1, max_steps=20000)
    residual = hitting_time(endpoint, 1, max_steps=20000)
    if h is None or residual is None or h != depth + residual:
        raise ArithmeticError(('first hit', new, h, residual))

    # Compare twice the centered time in the basis (1, log2(3)).
    direct = (2 * (h - depth - width), -h)
    fresh = (2 * (residual - width), -residual - 2 * j)
    shift = 2 * j - depth
    if direct != (fresh[0], fresh[1] + shift):
        raise ArithmeticError(('clock', new))

    # The product of odd step numerators divided by the odd departure
    # sites must equal 2^arrival / old. The remaining word starts odd.
    if 1 in path:
        arrival = path.index(1)
        correction = 1
        denominator = 1
        for x in path[:arrival]:
            if x % 2:
                correction *= 3 * x + 1
                denominator *= x
        k = sum(word[:arrival])
        if (
            old * correction != denominator * 2**arrival
            or correction > (arrival + 1) * 3**k * denominator
            or shift != 2 * k - arrival + (depth - arrival) % 2
        ):
            raise ArithmeticError(('transmission', old, arrival))


def check_lifts(checker: Checker) -> None:
    """Use the small coefficient schedule at n=4, including moving intervals."""
    n = 4
    size = 2**n
    bits = (n - 1).bit_length()
    base = 2**bits
    width = bits + n
    d = 16 * n
    e = 16 * (d + width)
    choices = ((base, 0), (base + 1, 1), (base, base * size // 8 - 1))
    first_indices = set()
    reduced = set()
    checked = 0
    for (b, c), (g, h) in product(choices, repeat=2):
        q = 1 + (b << d) + (g << e)
        r = (c << d) + (h << e)
        first = size - r // q
        first_indices.add(first)
        if gcd(q, 6) == gcd(q, r) == 1:
            reduced.add((q, r % q))
        sample = range(q * size + r % q, 2 * q * size, q)
        for v, final in enumerate(sample, start=first):
            u = b * v + c
            w = g * v + h
            middle = v + (u << d)
            if not size // 2 <= v <= 2 * size or final != middle + (w << e):
                raise ArithmeticError(('sample', q, r, v))
            check_clock(v, middle, d, width, u)
            check_clock(middle, final, e, width, w)
            # Read both tests from the single final word.
            word = prefix_affine(final, e)[0]
            for old, depth in ((v, d), (middle, e)):
                j = sum(word[:depth])
                path = orbit(old, depth)
                count = sum(x % 2 for x in path[:-1])
                cutoff = depth // 16 + isqrt(n - 1) + 1
                detected = (
                    2 ** (depth - cutoff) <= 3**j,
                    2 ** (7 * depth) <= 3 ** (8 * j),
                )
                expected = (
                    sign_log2_form(depth - cutoff, -count) <= 0,
                    sign_log2_form(7 * depth, -8 * count) <= 0,
                )
                if j != count or detected != expected:
                    raise ArithmeticError(('detectors', old, depth))
            checked += 1
    checker.check('nested words and clocks', checked == size * len(choices) ** 2)
    checker.check(
        'moving octave and reduction',
        first_indices == {size - 1, size} and 0 < len(reduced) < len(choices) ** 2,
    )


def check_thresholds(checker: Checker) -> None:
    """Clip the count ranges by the product constraints for hits and misses."""
    for n in (32, 64, 255, 256):
        depth = 16 * n
        root = isqrt(n - 1) + 1
        # For an input in [2^(n-1), 8*2^n], a miss needs
        # 2^D <= 8*2^n*(28/9)^j. Keep every possible count.
        missed = [j for j in range(depth + 1) if (9**j << depth) <= (28**j << (n + 3))]
        allowed = [j for j in range(depth + 1) if 3**j >= 2 ** (depth - 2 * n)]
        # At a hit at h, 2^h >= 2^(n-1)*3^k. Maximize k with this
        # bound, then append the exact number of alternating ones.
        k = 0
        largest = 0
        for h in range(n - 1, 9 * n + 1):
            while 3 ** (k + 1) <= 2 ** (h + 1 - n):
                k += 1
            largest = max(largest, k + (depth - h + 1) // 2)
        checker.check(
            f'miss test after clipping n={n}',
            largest < min(allowed) <= min(missed)
            and sign_log2_form(-2 * n, 2 * min(missed) - depth) > 0,
        )
        # Distinct sites before D allow the correction factor D+1.
        # Only use this implication where the square-root margin suffices.
        if n >= 255:
            j = 0
            while (8 * (depth + 1) * 3**j) << n < 2**depth:
                j += 1
            checker.check(
                f'distinct path test n={n}',
                min(allowed) <= j and sign_log2_form(depth - n - root, -j) <= 0,
            )


def check_bands(checker: Checker) -> None:
    """Bound the band edges and split in a finite error model."""
    lo, hi = log2_enclosure(3, 64)
    n = 2**16
    error = 2**10  # n^(5/8)
    margin = 2**12  # n^(3/4)
    for large in (False, True):
        level = n
        for k in range(5):
            depth = 16 * level
            width = n + (2**200 * depth if large else (n - 1).bit_length())
            # Allow J_D as low as 9L-2 and as high as D.
            split_lo = (15 - 8 * hi) * level - margin
            split_hi = (15 - 8 * lo) * level - margin
            checker.check(
                f'band edges large={large} k={k}',
                level < lo * (level - 2) - error < split_lo
                and split_hi < 8 * hi * level + error < 13 * level < depth + width,
            )
            # Subtract the split from gamma*D-W_D. The common
            # logarithmic term cancels exactly in both comparisons.
            checker.check(
                f'band split large={large} k={k}',
                3 + (depth + 1).bit_length() + error < margin
                and margin + error < 7 * level // 64 - 8,
            )
            level = depth + width


def check_labels(checker: Checker) -> None:
    """Sum entire histories on a finite product space with integer masses."""
    # A first label hits both one and a target. A second hits only one.
    # The two other labels stand for an extra cycle and an escape.
    for weights in ((1, 0, 0, 0), (0, 0, 1, 2), (3, 2, 4, 1)):
        total = sum(weights)
        ordinary = sum(weights[:2])
        escaped = weights[-1]
        for m in (1, 2, 5):
            counts = Counter()
            bands = Counter()
            visitors = central = target = 0
            for labels in product(range(4), repeat=m + 1):
                mass = prod(weights[i] for i in labels)
                misses = sum(i >= 2 for i in labels[:-1])
                escapes = labels[:-1].count(3)
                counts[misses, escapes] += mass
                if labels[-1] < 2:
                    visitors += mass
                    if misses:
                        k = max(i for i in range(m) if labels[i] >= 2)
                        bands[k, labels[k], labels[-1]] += mass
                    else:
                        central += mass
                        if labels[-1] == 0:
                            target += mass
            checker.check(
                f'last miss bands m={m} masses={weights}',
                all(
                    bands[k, fate, hit]
                    == total**k * weights[fate] * ordinary ** (m - 1 - k) * weights[hit]
                    for k, fate, hit in product(range(m), (2, 3), (0, 1))
                )
                and sum(bands.values()) == visitors - central,
            )
            checker.check(
                f'paired counts m={m} masses={weights}',
                all(
                    counts[j, k]
                    == total
                    * comb(m, j)
                    * comb(j, k)
                    * ordinary ** (m - j)
                    * weights[2] ** (j - k)
                    * escaped**k
                    for j in range(m + 1)
                    for k in range(j + 1)
                ),
            )
            checker.check(
                f'central, delayed and detected mass m={m} masses={weights}',
                central == ordinary ** (m + 1)
                and visitors - central == ordinary * (total**m - ordinary**m)
                and target == weights[0] * ordinary**m
                and sum(counts[j, 0] for j in range(m + 1))
                == total * (total - escaped) ** m,
            )


def main() -> int:
    """Run every finite check in either mode."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    check_lifts(checker)
    check_thresholds(checker)
    check_bands(checker)
    check_labels(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
