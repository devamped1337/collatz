"""Test the lifetime form of the harmonic increments of the Syracuse law.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14723_lifetime_form_of_the_harmonic_increments/evidence/main.py
It takes under a minute, needs no data files and writes none. Use --quick
for smaller ranges. Exact rational arithmetic covers the law R_j from its
definition at depths up to 3, two values reported in item 9 of the open
leads, the transport identity for the offsets 1, -1 and 5 at those depths,
the inverse sites, the closed form of the survival weight, and the two
partial fraction identities. Everything else is double precision: the laws
to depth 15, the sums over all positive odd integers through digamma values,
and sums over forward orbits of the odd starts below a stated bound. An
unsigned sum over starts is cut at the bound, and its tail is not bounded by
the program: the check is one-sided up to rounding, plus a stated tolerance.
The tables printed along the way are observations.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import log, pi, sqrt

import numpy as np
from scipy.signal import lfilter
from scipy.special import digamma

from tools import Checker, evidence_parser

LAM = log(4 / 3)
OFFSETS = (1, -1, 5)
EXACT_DEPTH = 3  # the law is enumerated from its definition up to this depth
CHUNK = 1 << 20  # odd starts handled at once in the sums over forward orbits


def odd_part_step(d: int, x: int) -> tuple[int, int]:
    """Return (v_2(3x+d), (3x+d)/2^v) for an odd positive x."""
    t = 3 * x + d
    a = (t & -t).bit_length() - 1
    return a, t >> a


def gap_weights(period: int) -> list[Fraction]:
    """Return P(g = r mod period) for r = 1..period, at index r - 1."""
    return [Fraction(2 ** (period - r), 2**period - 1) for r in range(1, period + 1)]


def law_by_definition(j: int) -> list[Fraction]:
    """Return R_j on the residues modulo 3^j by enumerating the gaps."""
    if j == 0:
        return [Fraction(1)]
    modulus = 3**j
    period = 2 * 3 ** (j - 1)  # the order of 2 modulo 3^j
    weights = gap_weights(period)
    inverse_two = pow(2, -1, modulus)
    mass = [Fraction(0)] * modulus
    for gaps in product(range(1, period + 1), repeat=j):
        value, height, weight = 0, 0, Fraction(1)
        for i, g in enumerate(gaps):
            height += g
            value += 3**i * pow(inverse_two, height, modulus)
            weight *= weights[g - 1]
        mass[value % modulus] += weight
    return [modulus * m for m in mass]


def offset_law(law: list[Fraction], d: int) -> list[Fraction]:
    """Return y -> R_j(y/d) on the residues modulo 3^j."""
    modulus = len(law)
    if modulus == 1:
        return list(law)
    inverse = pow(d, -1, modulus)
    return [law[y * inverse % modulus] for y in range(modulus)]


def transport(law: list[Fraction], d: int) -> list[Fraction]:
    """Return y -> 3 sum_g 2^(-g) R((2^g y - d)/3) over all gaps g >= 1."""
    modulus = len(law)
    above = 3 * modulus
    period = 2 * modulus  # the order of 2 modulo 3^(j+1)
    weights = gap_weights(period)
    out = []
    for y in range(above):
        total = Fraction(0)
        for r in range(1, period + 1):
            top = (pow(2, r, above) * y - d) % above
            if top % 3 == 0:
                total += weights[r - 1] * law[top // 3 % modulus]
        out.append(3 * total)
    return out


def check_exact(checker: Checker) -> list[list[Fraction]]:
    """Check the law, the transport identity and the inverse sites exactly."""
    laws = [law_by_definition(j) for j in range(EXACT_DEPTH + 1)]
    checker.check(
        'R_1 = (0, 1, 2) and R_2 = (0, 8, 16, 0, 11, 4, 0, 2, 22)/7 from the definition',
        laws[1] == [0, 1, 2]
        and laws[2] == [Fraction(v, 7) for v in (0, 8, 16, 0, 11, 4, 0, 2, 22)],
    )
    checker.check(
        'Each R_j, j <= 3, has mean one and vanishes on the multiples of 3',
        all(
            sum(law) == len(law) and all(law[y] == 0 for y in range(0, len(law), 3))
            for law in laws[1:]
        ),
    )
    # two values reported in item 9 of the open leads: r(x) = u_J(x) - u_K(x)
    # with J = ceil(log_3 x) and K = max(0, ceil(log_3 S x) - 1)
    checker.check(
        'r(5) = u_2(5) - u_0(5) = -3/35 and r(13) = u_3(13) - u_1(13) = 13576/126217',
        (laws[2][5] - laws[0][0]) / 5 == Fraction(-3, 35)
        and (laws[3][13] - laws[1][13 % 3]) / 13 == Fraction(13576, 126217),
    )
    for d in OFFSETS:
        shifted = [offset_law(law, d) for law in laws]
        checker.check(
            f'Offset d = {d}: R_(j+1)(y) = 3 sum_g 2^(-g) R_j((2^g y - d)/3), j <= 2, all y',
            all(transport(shifted[j], d) == shifted[j + 1] for j in range(EXACT_DEPTH)),
        )
    # inverse sites: x = (2^g y - d)/3 for odd y >= 1 and g >= 1
    for d in OFFSETS:
        sites_ok = True
        nonpositive = set()
        for y in range(1, 400, 2):
            for g in range(1, 41):
                top = 2**g * y - d
                if top % 3:
                    continue
                x = top // 3
                if x <= 0:
                    nonpositive.add((y, g, x))
                    continue
                sites_ok &= x % 2 == 1 and odd_part_step(d, x) == (g, y)
        expected = {(1, 1, -1)} if d == 5 else set()
        checker.check(
            f'Offset {d}: every inverse site is odd, with gap g and image y; '
            f'nonpositive sites: {sorted(expected) or "none"}',
            sites_ok and nonpositive == expected,
        )
        back_ok = True
        for x in range(1, 6001, 2):
            g, y = odd_part_step(d, x)
            back_ok &= 3 * x == 2**g * y - d and y % 2 == 1 and y >= 1
        checker.check(
            f'Offset {d}: every odd x <= 6000 is the inverse site of its image', back_ok
        )
    # the survival weight b_m(x) = 3^m x / (2^(H_m(x)) S^m x)
    weight_ok = True
    for x in range(1, 1000, 2):
        site, height, weight = x, 0, Fraction(1)
        for m in range(1, 9):
            a, nxt = odd_part_step(1, site)
            weight *= Fraction(3 * site, 3 * site + 1)
            height += a
            site = nxt
            weight_ok &= weight == Fraction(3**m * x, 2**height * site)
    checker.check(
        'b_m(x) = 3^m x / (2^(H_m(x)) S^m x) for odd x < 1000, m <= 8', weight_ok
    )
    # partial fractions behind the two closed forms
    points = [Fraction(p, q) for p in range(0, 9) for q in (1, 2, 3, 5)]
    first = all(
        3 * s**2 / ((1 + s) * (s**2 + s + 1) * (s**2 - s + 1))
        == 1 / (1 + s)
        - Fraction(3, 2) * (s + 1) / (s**2 + s + 1)
        + Fraction(1, 2) * (s + 1) / (s**2 - s + 1)
        for s in points
    )
    second = all(
        t**2 / (t**4 + t**2 + 1)
        == Fraction(1, 2) * (t / (t**2 - t + 1) - t / (t**2 + t + 1))
        for t in points
    )
    checker.check(
        f'The two partial fraction identities hold at {len(set(points))} rational points',
        first and second and len(set(points)) > 8,
    )
    return laws


def half_cycle(modulus: int, length: int) -> np.ndarray:
    """Return 2^(-s) modulo the modulus for s = 0..length-1."""
    inverse_two = pow(2, -1, modulus)
    out = np.empty(length, dtype=np.int64)
    out[0] = 1
    filled = 1
    while filled < length:
        factor = pow(inverse_two, filled, modulus)
        count = min(filled, length - filled)
        out[filled : filled + count] = out[:count] * factor % modulus
        filled += count
    return out


def next_law(law: np.ndarray) -> np.ndarray:
    """Return R_(j+1) from R_j in double precision.

    Splitting off the gap 1 in the transport identity gives, on the units
    modulo 3^(j+1), R_(j+1)(y/2) = R_(j+1)(y)/2 + (3/2) [y = 1 mod 3]
    R_j((y-1)/3). Along the cycle y = 2^(-s) this is W[s+1] = W[s]/2 + h[s].
    """
    below = len(law)
    modulus = 3 * below
    length = 2 * below
    sites = half_cycle(modulus, length)
    source = np.zeros(length)
    mask = sites % 3 == 1
    source[mask] = 1.5 * law[(sites[mask] - 1) // 3]
    warm = 128  # 2^(-128) is below double precision
    lead = np.tile(source, (warm + length - 1) // length)[-warm:]
    shifted = lfilter([1.0], [1.0, -0.5], np.concatenate([lead, source]))[warm:]
    out = np.zeros(modulus)
    out[sites] = np.roll(shifted, 1)
    return out


class Level:
    """One offset law at one depth, on the odd representatives below 2 * 3^j."""

    def __init__(self: Level, law: np.ndarray, d: int) -> None:
        """Evaluate G, D, Q and the value at -1 for y -> R_j(y/d)."""
        period = len(law)
        inverse = pow(d, -1, period) if period > 1 else 0
        scale = 2.0 * period
        self.g = self.d = self.q = 0.0
        for first in range(1, 2 * period, 2 * CHUNK):
            sites = np.arange(
                first, min(2 * period, first + 2 * CHUNK), 2, dtype=np.int64
            )
            values = law[sites * inverse % period]
            real = sites.astype(np.float64)
            psi = digamma(1.0 + real / scale)
            # G(f) = sum_r (f(r) - 1) (1/r - psi(1 + r/2P)/2P), as sum_r (f(r) - 1) = 0
            self.g += float(np.sum((values - 1.0) * (1.0 / real - psi / scale)))
            # d sum_x f(x)/(x(3x+d)) = sum_x f(x) (1/x - 1/(x + d/3))
            shift = digamma(1.0 + (real + d / 3.0) / scale)
            self.d += float(
                np.sum(
                    values
                    * (1.0 / real - 1.0 / (real + d / 3.0) + (shift - psi) / scale)
                )
            )
            low = sites <= period
            self.q += float(np.sum((values[low] - 1.0) / real[low]))
        self.at_minus_one = float(law[-inverse % period]) if period > 1 else 1.0


def check_laws(
    checker: Checker, exact: list[list[Fraction]], depth: int, control_depth: int
) -> tuple[list[np.ndarray], dict[int, list[Level]]]:
    """Check the closed forms, the increments of L15049 and the bounds on Q_m."""
    laws = [np.ones(1)]
    for _ in range(depth):
        laws.append(next_law(laws[-1]))
    checker.check(
        'The double precision laws agree with the exact ones at depths <= 3 to 1e-12',
        all(
            max(abs(float(e) - f) for e, f in zip(exact[j], laws[j], strict=True))
            < 1e-12
            for j in range(EXACT_DEPTH + 1)
        ),
    )
    checker.check(
        f'Each double precision law to depth {depth} has mean one to 1e-9',
        all(abs(float(law.mean()) - 1.0) < 1e-9 for law in laws),
    )
    levels = {
        d: [Level(laws[j], d) for j in range((depth if d == 1 else control_depth) + 1)]
        for d in OFFSETS
    }
    native = levels[1]
    closed_d = log(2) - 0.75 * log(3) + pi / (4 * sqrt(3))
    closed_g = log(3) / 4 - pi / (4 * sqrt(3))
    checker.check(
        'D_0 = ln 2 - (3/4) ln 3 + pi/(4 sqrt 3) and G(R_1) = (ln 3)/4 - pi/(4 sqrt 3) '
        '= lambda/2 - D_0, to 1e-12',
        abs(native[0].d - closed_d) < 1e-12
        and abs(native[1].g - closed_g) < 1e-12
        and abs(closed_g - (LAM / 2 - closed_d)) < 1e-14,
    )
    for d in OFFSETS:
        rows = levels[d]
        worst = 0.0
        for j in range(len(rows) - 1):
            source = 1.5 * rows[j].at_minus_one if d == 5 else 0.0
            defect = rows[j + 1].g - rows[j].g - (LAM / 2 - rows[j].d + source)
            worst = max(worst, abs(defect) / max(1.0, abs(rows[j + 1].g)))
        checker.check(
            f'Offset {d}: the increment of G is lambda/2 - D_j'
            f'{" + (3/2) R_j(-1)" if d == 5 else ""} for j < {len(rows) - 1}, '
            'relative defect below 1e-10',
            worst < 1e-10,
        )
    checker.check(
        f'-1 <= G(R_m) - Q_m <= 3/2 and Q_m <= m lambda/2 + 1 for m <= {depth}',
        all(
            -1.0 <= row.g - row.q <= 1.5 and row.q <= m * LAM / 2 + 1.0
            for m, row in enumerate(native)
        ),
    )
    exact_q = [
        sum((exact[m][y % 3**m] - 1) / Fraction(y) for y in range(1, 3**m + 1, 2))
        for m in range(EXACT_DEPTH + 1)
    ]
    checker.check(
        'Q_1 = -1/3 exactly, and Q_m in double precision agrees with the exact '
        'value for m <= 3 to 1e-12',
        exact_q[1] == Fraction(-1, 3)
        and all(abs(float(exact_q[m]) - native[m].q) < 1e-12 for m in range(4)),
    )
    # the flux inequality at several sites, with b_K(y) in exact arithmetic
    flux_ok = True
    for y in (1, 5, 7, 27, 31, 91, 395):
        weights = [Fraction(1)]
        site = y
        for _ in range(depth):
            weights.append(weights[-1] * Fraction(3 * site, 3 * site + 1))
            site = odd_part_step(1, site)[1]
        for j in range(depth + 1):
            mass = float(laws[j][y % 3**j]) / y
            for span in range(1, depth - j + 1):
                bound = span * LAM / 2 + native[j].g - native[j + span].g
                flux_ok &= mass * (1.0 - float(weights[span])) <= bound + 1e-10
    checker.check(
        f'u_j(y) (1 - b_K(y)) <= K lambda/2 + G(R_j) - G(R_(j+K)) at seven sites, '
        f'all 0 <= j < j + K <= {depth}',
        flux_ok,
    )
    return laws, levels


def check_values(checker: Checker, levels: dict[int, list[Level]]) -> None:
    """Check the computed values quoted on the card."""
    native = levels[1]
    # nine decimals, truncated toward zero, as quoted on the card
    quoted = {13: 668733, 14: 7317682, 15: 11762969}
    checker.check(
        'lambda/2 - D_j at j = 13, 14, 15 is 0.000668733..., 0.007317682..., '
        '0.011762969..., truncated',
        all(int(1e9 * (LAM / 2 - native[j].d)) == value for j, value in quoted.items()),
    )
    checker.check(
        'Q_14 = -1.291880823... and Q_15 = -1.284547785..., truncated; '
        'lambda/2 - D_j < 0 for j <= 12; D_13 in [0.143172, 0.143173]; '
        'floor(10^6 Q_13) = -1292457',
        int(1e9 * native[14].q) == -1291880823
        and int(1e9 * native[15].q) == -1284547785
        and all(LAM / 2 - native[j].d < 0 for j in range(13))
        and 0.143172 <= native[13].d <= 0.143173
        and int(np.floor(1e6 * native[13].q)) == -1292457,
    )
    print('  observed:  j    D_j           lambda/2 - D_j   G(R_j)        Q_j')
    for j, row in enumerate(native):
        print(
            f'            {j:>2}   {row.d:.9f}   {LAM / 2 - row.d:+.9f}   '
            f'{row.g:+.9f}   {row.q:+.9f}'
        )


def orbit_sums(
    d: int, bound: int, depth: int, tables: dict[str, np.ndarray]
) -> dict[str, np.ndarray]:
    """Sum over the odd starts x < bound, at each depth m <= depth.

    'unsigned'[m] is sum (1 - b_m(x))/x. For each table f of period 3^k,
    'f:b'[m] is sum f(x) b_m(x)/x, 'f:L'[m] is sum f(x) Lambda_m(x)/x and
    'f:u'[m] is sum f(x) (1 - b_m(x))/x.
    """
    sums = {'unsigned': np.zeros(depth + 1)}
    for name in tables:
        for kind in 'bLu':
            sums[f'{name}:{kind}'] = np.zeros(depth + 1)
    for start in range(1, bound, 2 * CHUNK):
        x = np.arange(start, min(bound, start + 2 * CHUNK), 2, dtype=np.int64)
        inverse = 1.0 / x
        weighted = {
            name: table[x % len(table)] * inverse for name, table in tables.items()
        }
        site = x.copy()
        alive = np.ones(len(x))
        lifetime = np.zeros(len(x))
        for m in range(depth + 1):
            sums['unsigned'][m] += float(np.sum((1.0 - alive) * inverse))
            for name, w in weighted.items():
                sums[f'{name}:b'][m] += float(np.sum(w * alive))
                sums[f'{name}:L'][m] += float(np.sum(w * lifetime))
                sums[f'{name}:u'][m] += float(np.sum(w * (1.0 - alive)))
            if m == depth:
                break
            lifetime += alive
            top = 3 * site + d
            alive *= (3 * site) / top
            site = top // (top & -top)
    return sums


def check_orbits(
    checker: Checker,
    laws: list[np.ndarray],
    levels: dict[int, list[Level]],
    bound: int,
    depth: int,
    tolerance: float,
) -> None:
    """Check the sums over starts against the sums over sites."""
    native = levels[1]
    tables = {
        'eps': laws[1] - 1.0,
        'r1': np.tile(laws[2], 1) - np.tile(laws[1], 3),
        'r2': laws[3] - np.tile(laws[2], 3),
        'R2': laws[2],
    }
    sums = orbit_sums(1, bound, depth, tables)
    partial = [sum(native[j].d for j in range(m)) for m in range(depth + 1)]
    gaps = [partial[m] - sums['unsigned'][m] for m in range(depth + 1)]
    checker.check(
        f'sum_(j<m) D_j = sum_x (1 - b_m(x))/x for m <= {depth}: the sum over odd '
        f'x < {bound} is below the left side and within {tolerance:g} of it',
        all(-1e-9 <= gap <= tolerance for gap in gaps),
        f'gaps {gaps}',
    )
    print('  observed:  m   sum_(j<m) D_j   sum over starts   difference')
    for m in range(depth + 1):
        print(
            f'            {m}   {partial[m]:.7f}       {sums["unsigned"][m]:.7f}'
            f'         {gaps[m]:.2e}'
        )
    signed = [abs(LAM / 2 - native[n].d - sums['eps:b'][n]) for n in range(depth + 1)]
    checker.check(
        f'lambda/2 - D_n = sum_(x<{bound}) eps(x) b_n(x)/x for n <= {depth}, to 1e-5',
        max(signed) < 1e-5,
        f'defects {signed}',
    )
    total = [abs(native[m].g - sums['eps:L'][m]) for m in range(depth + 1)]
    checker.check(
        f'G(R_m) = sum_(x<{bound}) eps(x) Lambda_m(x)/x for m <= {depth}, to 1e-5',
        max(total) < 1e-5,
        f'defects {total}',
    )
    later = []
    for k, name in ((1, 'r1'), (2, 'r2')):
        later += [
            abs(native[m].g - native[k].g - sums[f'{name}:L'][m - k])
            for m in range(k + 1, depth + 1)
        ]
    checker.check(
        f'G(R_m) - G(R_k) = sum_(x<{bound}) (R_(k+1) - R_k)(x) Lambda_(m-k)(x)/x '
        f'for k = 1, 2 and k < m <= {depth}, to 1e-5',
        max(later) < 1e-5,
        f'defects {later}',
    )
    started = [
        span * LAM / 2 + native[2].g - native[2 + span].g - sums['R2:u'][span]
        for span in range(depth + 1)
    ]
    checker.check(
        f'K lambda/2 + G(R_2) - G(R_(2+K)) = sum_x u_2(x) (1 - b_K(x)) for K <= '
        f'{depth}: one-sided and within {tolerance:g}',
        all(-1e-9 <= gap <= tolerance for gap in started),
        f'gaps {started}',
    )
    # the offset -1: the same identity, with every term 1 - b_m <= 0
    reflected = levels[-1]
    sums = orbit_sums(-1, bound, depth, {})
    partial = [sum(reflected[j].d for j in range(m)) for m in range(depth + 1)]
    gaps = [sums['unsigned'][m] - partial[m] for m in range(depth + 1)]
    scale = [max(1.0, abs(p)) for p in partial]
    checker.check(
        f'Offset -1: sum_(j<m) D_j = sum_x (1 - b_m(x))/x for m <= {depth}, one-sided '
        f'and within {tolerance:g} relative; both sides are negative for m >= 1',
        all(-1e-9 <= gap <= tolerance * s for gap, s in zip(gaps, scale, strict=True))
        and all(p < 0 for p in partial[1:]),
        f'gaps {gaps}',
    )
    stored = [
        abs(reflected[m].g - (m * LAM / 2 - sums['unsigned'][m])) / s
        for m, s in zip(range(depth + 1), scale, strict=True)
    ]
    checker.check(
        f'Offset -1: G(R_m) = m lambda/2 - sum_x (1 - b_m(x))/x for m <= {depth}, '
        f'within {tolerance:g} relative',
        max(stored) <= tolerance,
        f'defects {stored}',
    )
    # the offset 5: the identity fails without the source at 1 and holds with it
    five = levels[5]
    sums = orbit_sums(5, bound, depth, {})
    partial = [sum(five[j].d for j in range(m)) for m in range(depth + 1)]
    rho = [row.at_minus_one for row in five]
    kept = [
        1.5 * sum(rho[i] * (1 - 0.375 ** (m - 1 - i)) for i in range(m))
        for m in range(depth + 1)
    ]
    lost = [
        1.5 * sum(rho[i] * 0.375 ** (m - 1 - i) for i in range(m))
        for m in range(depth + 1)
    ]
    gaps = [partial[m] - kept[m] - sums['unsigned'][m] for m in range(depth + 1)]
    checker.check(
        f'Offset 5: sum_(j<m) D_j = sum_x (1 - b_m(x))/x + (3/2) sum_(i<m) rho_i '
        f'(1 - (3/8)^(m-1-i)) for m <= {depth}, one-sided and within {tolerance:g}',
        all(-1e-9 <= gap <= tolerance for gap in gaps),
        f'gaps {gaps}',
    )
    checker.check(
        'Offset 5: without the source term the two sides differ by 15/16 at m = 2',
        abs(partial[2] - sums['unsigned'][2] - 15 / 16) < tolerance,
    )
    stored = [
        abs(five[m].g - (m * LAM / 2 - sums['unsigned'][m] + lost[m]))
        for m in range(depth + 1)
    ]
    checker.check(
        f'Offset 5: G(R_m) = m lambda/2 - sum_x (1 - b_m(x))/x + (3/2) sum_(i<m) '
        f'rho_i (3/8)^(m-1-i) for m <= {depth}, within {tolerance:g}',
        max(stored) <= tolerance,
        f'defects {stored}',
    )


def main() -> int:
    """Run the tests."""
    args = evidence_parser('Check the finite facts behind L14723.').parse_args()
    checker = Checker()
    exact = check_exact(checker)
    laws, levels = check_laws(checker, exact, 15, 7 if args.quick else 10)
    check_values(checker, levels)
    if args.quick:
        check_orbits(checker, laws, levels, 2 * 3**12, 5, 1e-3)
    else:
        check_orbits(checker, laws, levels, 2 * 3**15, 8, 5e-4)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
