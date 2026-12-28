"""Check the rational inequalities for the two first-repetition scales in L15470.

Run from the repository root with
uv run --no-sync python wiki/theory/g2_divergence/L15470_two_scales_for_first_repetitions/evidence/main.py
Both modes replay every interval and box of the proof using Python integers,
exact fractions, and the repository checker. Allow a few seconds.
The full run also tests signed numerators on a finite grid.
No run verifies the reduction to these inequalities, the Subspace Theorem,
any escaping orbit, or the limiting and density assertions.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction

from tools import Checker, evidence_parser

B = Fraction(3419, 2000)
C = Fraction(301, 50)
R = 1 + B
K = B * (B + 2)
SLOPE = B / (2 * R)
Y_MIN, Y_MAX = Fraction(26, 100), Fraction(61, 100)
A_MIN, A_MAX = Fraction(22, 10), Fraction(45, 10)


def scalar_intervals(lo: Fraction, hi: Fraction, depth: int = 0) -> int:
    """Bisect until all three strict inequalities hold on each interval."""
    z = 1 - lo
    d = C - 1 / hi - B
    if (
        z * C * d < B * (R + B * lo / z)
        and C * z**2 * d < B * R
        and max(1, R * z / B) * d < 1 + B * R / (C * z)
    ):
        return 1
    if depth >= 40:
        raise ArithmeticError(f'unresolved scalar interval {lo}, {hi}')
    mid = (lo + hi) / 2
    return scalar_intervals(lo, mid, depth + 1) + scalar_intervals(mid, hi, depth + 1)


def survives(
    a: Fraction, high: Fraction, y: Fraction, top: Fraction, scale: str, branch: int
) -> bool:
    """Test the relaxed bounds for a single branch of the coverage inequality."""
    zero, one = Fraction(0), Fraction(1)
    coverage = (1 - y) * C / (R + a * y)
    rows = (
        ((1 + B * y) / C, y, zero),
        ((1 + K * y) / C, -top * (B - R * y), zero),
        (1 - coverage / R, -B * coverage / R, B * coverage / R),
    )

    # Each pair (s, t) imposes 1 + w <= s*x + t.
    bounds = []
    if scale == 'I':
        ratio = 1 - B / high
        m, d = (1 - SLOPE) * ratio, SLOPE
        bounds.append((1 - 1 / ratio, C))
    else:
        cap = C * top - 1
        factor = cap / (cap + B * (1 - SLOPE))
        m, d = (1 - SLOPE) * factor, SLOPE * factor
        if cap <= a:
            bounds.append((zero, C * cap / a))
        if cap <= B:
            bounds.append((-cap / B, C * cap / B))
    if not 0 <= m <= 1:
        raise ArithmeticError(f'invalid projection slope {m}')
    bounds.append((d, C * m))
    if y > m:
        bounds.append((y * d / (y - m), zero))

    # Substitute each w >= l*z + g*x + h. Keep affine bounds on z
    # and direct constraints c*x <= f, including x >= 0.
    lower = [(zero, a), (one, B)]
    upper = []
    limits = [(-one, zero)]
    for slope, g, h in ((y, zero, zero), rows[branch]):
        if slope <= 0:
            raise ArithmeticError(f'nonpositive coefficient of z: {slope}')
        for s, t in bounds:
            upper.append(((s - g) / slope, (t - 1 - h) / slope))
        # R*w <= z - B + B*x adds (1 - R*l)*z >= u*x + v.
        coeff = 1 - R * slope
        u, v = R * g - B, B + R * h
        if coeff == 0:
            limits.append((u, -v))
        elif coeff > 0:
            lower.append((u / coeff, v / coeff))
        else:
            upper.append((u / coeff, v / coeff))

    limits.extend((i - p, q - j) for i, j in lower for p, q in upper)
    if any(c == 0 and f < 0 for c, f in limits):
        return False
    lo = max(f / c for c, f in limits if c < 0)
    return all(c * lo <= f for c, f in limits if c > 0)


def boxes(
    counts: Counter[str],
    a: Fraction,
    high: Fraction,
    y: Fraction,
    top: Fraction,
    depth: int = 0,
) -> None:
    """Exclude a closed box or cover it by two closed children."""
    if a > C - 1 / top or high < B / (1 - y):
        counts['range'] += 1
        return
    for scale in ('II', 'I'):
        if not any(survives(a, high, y, top, scale, j) for j in range(3)):
            counts[scale] += 1
            return
    if depth >= 40:
        raise ArithmeticError(f'unresolved box {a}, {high}, {y}, {top}')
    if high - a > 7 * (top - y):
        mid = (a + high) / 2
        boxes(counts, a, mid, y, top, depth + 1)
        boxes(counts, mid, high, y, top, depth + 1)
    else:
        mid = (y + top) / 2
        boxes(counts, a, high, y, mid, depth + 1)
        boxes(counts, a, high, mid, top, depth + 1)


def signed_prefixes(offset: int) -> bool:
    """Check the log-step input, affine identity, and parity coding at width 8."""
    labels: dict[int, int] = {}
    for m in range(-512, 513):
        x = m
        word = gain = 0
        scale = 1
        for i in range(8):
            odd = x % 2
            if odd:
                word += 2**i
                gain = 3 * gain + 2**i
                scale *= 3
            before = abs(x) + offset
            x = x // 2 if not odd else (3 * x + offset) // 2
            after = 2 * (abs(x) + offset)
            if not before <= after <= 3 * before:
                return False
            if abs(after - (1 + 2 * odd) * before) > 2 * offset:
                return False
            if 2 ** (i + 1) * x != scale * m + offset * gain:
                return False
        if labels.setdefault(m % 256, word) != word:
            return False
    return len(set(labels.values())) == 256


def main() -> int:
    """Certify the constants, interval cover, and both choices of scale."""
    args = evidence_parser(__doc__ or 'Check L15470.').parse_args()
    check = Checker()
    check.check('initial slope', 3**3419 < 2**5419)
    check.check('upper coverage', 1 / R <= 1 - B / (C - B) < Y_MAX)
    check.check('signs of H and rZ - 1', R * Y_MAX < B and R * (1 - Y_MAX) > 1)
    check.check('unit match exclusion', (C - 1 - K / R) ** 2 < 4 * K / R)
    check.check('small coverage', B * Y_MIN**2 < (1 - Y_MIN) ** 2)
    check.check('lower coverage', 1 / Y_MIN + B / (1 - Y_MIN) > C)
    check.check('range of A', A_MIN < B / (1 - Y_MIN) and C - 1 / Y_MAX < A_MAX)
    check.check('lower coverage slopes', 1 + K * Y_MAX < C)
    check.check('positive cap', C * Y_MIN > 1)
    check.check(
        'strict inequalities on 93 intervals', scalar_intervals(Y_MIN, Y_MAX) == 93
    )
    root = (A_MIN, A_MAX, Y_MIN, Y_MAX)
    check.check(
        'control, no branch ruled out on the unsplit box',
        all(survives(*root, scale, j) for scale in ('II', 'I') for j in range(3)),
    )
    counts: Counter[str] = Counter()
    boxes(counts, *root)
    check.check(
        'exclusions on all 374 boxes',
        counts == {'range': 13, 'II': 260, 'I': 101},
        str(counts),
    )
    if not args.quick:
        for offset in range(1, 16, 2):
            check.check(f'signed prefixes at Q = {offset}', signed_prefixes(offset))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
