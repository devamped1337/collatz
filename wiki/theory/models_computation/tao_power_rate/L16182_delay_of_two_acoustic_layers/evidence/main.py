"""Check L16182 on calibrated delays and disjoint paths.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16182_delay_of_two_acoustic_layers/evidence/main.py

Allow tens of seconds. Check both flux forms, all positive coprime
mechanical pairs through length 64, descent below 9 times 2^19 and the
382 rounded octaves. Use --quick for shorter words and fewer starts.
The finite checks do not establish the path counting argument.
Use Python integers and fractions with the repository checker and the
local acoustic_layers helper in L16182. No external data files are needed.
"""

from __future__ import annotations

import sys
from fractions import Fraction as F
from math import comb, gcd
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(
    0,
    str(
        Path(__file__)
        .resolve()
        .parents[2]
        .joinpath('L16182_delay_of_two_acoustic_layers', 'evidence', 'util')
    ),
)
from acoustic_layers import ceil_fraction, check, delay_list, rotation, slope


def check_layers(chk: Checker) -> None:
    """Check both real layer identities."""
    for bit in (0, 1):
        m = slope(bit)
        r = F(m - 1, m + 1)
        check(F(1 + r, 1 - r) == m, 'phase derivative')
        check((1 - r) ** 2 == F(1 - r * r, m), 'positive line')
        for v in range(-8, 9):
            for w in range(-8, 9):
                check(
                    (v - r * w) ** 2 - (w - r * v) ** 2
                    == (1 - r * r) * (v * v - w * w),
                    'flux form',
                )
        chk.check(
            f'layer {bit}, all 289 flux pairs', r == (F(1, 5) if bit else F(-1, 3))
        )


def check_words(chk: Checker, quick: bool) -> None:
    """Check selected ceilings and all short positive coprime pairs."""
    for p, n in ((1, 2), (3, 5), (5, 8), (17, 27), (41, 65)):
        check(3**p < 1 << n < 2 * 3**p and gcd(n, p) == 1, 'mechanical ceiling')
        bits = tuple((i + 1) * p // n - i * p // n for i in range(n))
        values = delay_list(bits)
        check(
            len(set(values)) == n and max(values) < 3 * min(values), 'mechanical strip'
        )
        check(values[0].denominator == (1 << n) - 3**p, 'mechanical full denominator')
        chk.check(f'ceiling pair {p}, {n}', sum(bits) == p)

    limit = 12 if quick else 64
    count = 0
    for n in range(2, limit + 1):
        for p in range(1, n):
            d = (1 << n) - 3**p
            if d <= 0 or gcd(n, p) != 1:
                continue
            bits = tuple((i + 1) * p // n - i * p // n for i in range(n))
            delays = delay_list(bits)
            check(max(delays) < 3 * min(delays), 'threefold contrast')
            check(delays[0].denominator == d, 'full denominator')
            prefixes = {}
            found = False
            for i in range(n):
                word = rotation(bits, i)
                j = prefixes.setdefault(word[:-2], i)
                if j != i:
                    check(abs(delays[i] - delays[j]) * d == 1 << n, 'two suffixes')
                    found = True
            check(found and (d != 1 or n == 2), 'mechanical exception')
            count += 1
    chk.check(
        f'{count} coprime positive pairs through length {limit}',
        count > 0 if quick else count == 794,
    )


def check_floor(chk: Checker, quick: bool) -> None:
    """Find the longest first drop and its first witness."""
    floor = 9 << 19
    limit = 9 << 11 if quick else floor
    longest, witness = 0, 0
    for x in range(3, limit, 2):
        y, t = x, 0
        while y >= x and t < 1000:
            y = (3 * y + 1) // 2 if y & 1 else y // 2
            t += 1
        check(y < x, 'floor descent')
        if t > longest:
            longest, witness = t, x
    chk.check(
        f'strict drops at all {limit // 2 - 1} odd starts from 3 below {limit}',
        longest > 0 if quick else (longest, witness) == (224, 1126015),
    )


def check_budget(chk: Checker) -> None:
    """Round each octave separately before adding the geometric tail."""
    floor = 9 << 19
    check((3 * floor + 1) ** 401 * 1000 < 1001 * (3 * floor) ** 401, 'small distortion')
    check(45 - 12 * (F(4, 3) + F(1, floor)) > F(2899, 100), 'net coefficient')
    rho = F(966, 1000)
    check(
        F(1732052, 10**6) ** 2 > 3 + F(1, floor)
        and F(1414213, 10**6) ** 2 < 2
        and F(2732052, 2 * 1414213) < rho,
        'tail ratio',
    )
    unit = 10**12
    scale = F(100 * unit, 8697)
    total = 0
    for n in range(19, 401):
        octave = F(0)
        power = 1 << n
        for j in range(1, n + 1):
            den = 1001 * 3**j
            num = 1000 * power
            if 45 * den <= 12 * num:
                continue
            cost = 266 * (45 * den - 12 * num) + 195 * (
                max(0, 45 * den - 36 * num) + max(0, 45 * den - 20 * num)
            )
            octave += F(comb(n - 1, j - 1) * cost, den)
        total += ceil_fraction(scale * octave * F(1, 1260 * power))
    tail = ceil_fraction(scale * 90 * rho**401 * F(1, 1 - rho))
    check(total + tail < unit * 14 // 25, 'joint scattering budget')
    chk.check('382 rounded octaves in trillionths', total == 553917225206)
    chk.check('geometric tail in trillionths', tail == 28788685)
    chk.check(
        'joint budget and ceiling', total + tail == 553946013891 and F(14, 25) < F(2, 3)
    )


def main() -> int:
    """Run the selected finite ranges."""
    args = evidence_parser(__doc__ or 'Check acoustic layers.').parse_args()
    chk = Checker()
    check_layers(chk)
    check_words(chk, args.quick)
    check_floor(chk, args.quick)
    check_budget(chk)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
