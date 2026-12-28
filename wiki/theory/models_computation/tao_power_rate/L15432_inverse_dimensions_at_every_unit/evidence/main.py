"""Certify three bounds for weighted inverse words with rational intervals.

Run from the repository root with uv run --no-sync python and this file.
Both modes use the repository tools and check all scalar inequalities.
The extra integer checks of four-point counts use shorter windows in
quick mode. Neither mode tests the asymptotic separation or the dimensions.
"""

from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import comb

from tools import Checker, evidence_parser

ORDER = 7
WEIGHTS = Q('1.11130'), Q('1.33497')
SIXTH_WEIGHTS = Q('1.11864'), Q('1.52')
SIXTH_CAP = Q('6.37675795')
ROWS = (
    (Q('.50616'), Q('.539'), Q('.523'), Q('2.1549'), Q(6, 10**6)),
    (Q('.509712'), Q('.5427'), Q('.52913'), Q('.7902'), Q(3, 10**7)),
    (Q('.51111'), Q('.543'), Q('.53077097'), Q('1.13037'), Q(3, 10**6)),
)


def series(x):
    """Enclose ln(x) for a rational x between one and two."""
    if not 1 <= x <= 2:
        raise ValueError('unreduced argument')
    t = (x - 1) / (x + 1)
    total = 2 * sum(t**j / j for j in range(1, 60, 2))
    return total, total + 2 * t**61 / (61 * (1 - t * t))


L2, U2 = series(Q(2))


@cache
def logs(x):
    """Round outward after reducing the argument by powers of two."""
    x = Q(x)
    if x <= 0:
        raise ValueError('logarithm of a nonpositive number')
    k = x.numerator.bit_length() - x.denominator.bit_length()
    y = x / Q(2) ** k
    if y < 1:
        y *= 2
        k -= 1
    lo, hi = series(y)
    scale = 10**20
    return k + Q(lo * scale // U2, scale), k - Q(-hi * scale // L2, scale)


def tangent(x, v):
    return tuple(
        v * a + (1 - v) * b for a, b in zip(logs(2 * x), logs(2 - 2 * x), strict=True)
    )


def power(w, order=ORDER):
    return (1 + w**4) ** order + 3 * (2 * w**2) ** order


def certificate(check, row):
    p, rho, t, nu, margin = ROWS[row]
    theta_lo, theta_hi = logs(3)
    sigma_lo = 1 - rho * theta_hi
    sigma_hi = 1 - rho * theta_lo
    order = 6 if row == 2 else ORDER
    weights = SIXTH_WEIGHTS if row == 2 else WEIGHTS
    c = (1 + Q(1, order)) / 3 if row else 1
    g_lo, g_hi = tangent(p, rho)
    k_hi = g_hi / sigma_lo
    slope = logs(t / (1 - t))
    if row == 2:
        slope = (Q('.33844'),) * 2
    elif row:
        slope = tuple(
            (Q(1, 6) + nu) * a + Q(2, 3) * b
            for a, b in zip(slope, logs(WEIGHTS[0]), strict=True)
        )
    else:
        slope = tuple((1 + nu) * a for a in slope)

    label = f'Range {row + 1}'
    check.check(
        f'{label} parameter ordering and twist reserve',
        Q(1, 2) < p < rho < 1 / theta_hi
        and 0 < g_lo <= g_hi < sigma_lo / 2
        and 2 * sigma_hi < c
        and slope[0] > nu * logs(p / (1 - p))[1]
        and Q(2, 10**7) - nu * Q(1, 10**8) > Q(1, 10**7)
        and Q(1, 10**9) / L2 < min(Q(1, 10**8), sigma_lo / 10**7),
    )

    # Check a slightly larger interval than [0,1/theta].
    # At a pinned cell evaluate both endpoints around 1/theta.
    slacks = []
    for v in (0, 1 / theta_hi, 1 / theta_lo):
        linear = nu * g_hi + max(m * (v - rho) for m in slope)
        for branch, x in enumerate((t, Q('.631'))):
            i = tangent(x, v)[0]
            m = 1 - theta_hi * v if branch else i
            lower = i
            if row:
                w = weights[branch]
                cap = (
                    logs(SIXTH_CAP)[1]
                    if row == 2 and branch
                    else logs(power(w, order))[1] / order
                )
                d = v * logs(w)[0] + (1 + Q(2, order) - cap) / 4
                lower = i / 6 + 2 * d / 3
            slacks.append(lower + nu * m - c * k_hi - linear)
        if v:
            slacks.append(tangent(Q('.631'), v)[0] - k_hi - linear)
    print(label, 'minimum slack in trillionths at least', min(slacks) * 10**12 // 1)
    check.check(f'{label} affine and pinned inequalities', min(slacks) > margin)


def counts(x, length):
    total = 0
    for _ in range(length):
        e = x % 2
        total += e
        x = (3**e * x + e) // 2
    return total, x


def windows(check, length):
    """Count all four-point incidences for a split at the middle date."""
    left = length // 2
    right = length - left
    size = 1 << length
    groups = {}
    for x in range(size):
        j, y = counts(x, left)
        k, _ = counts(y, right)
        groups.setdefault((j, k), set()).add(x)
    check.check(
        f'Length {length} has the parity counts for both cells',
        len(groups) == (left + 1) * (right + 1)
        and all(
            len(group) == comb(left, j) * comb(right, k)
            for (j, k), group in groups.items()
        ),
    )
    for (j, k), group in groups.items():
        moment = 0
        for u in range(size):
            pairs = {x for x in group if (x + u) % size in group}
            for v in range(size):
                number = sum((x + v) % size in pairs for x in pairs)
                moment += number**ORDER
        ok = all(
            moment * (a**j * b**k) ** (4 * ORDER)
            <= power(a) ** left * power(b) ** right
            for a, b in product((Q(1), *WEIGHTS), repeat=2)
        )
        check.check(f'Length {length}, counts {j},{k} obey the four-point bound', ok)


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    for row in range(len(ROWS)):
        certificate(check, row)
    for length in range(2, 6 if args.quick else 8):
        windows(check, length)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
