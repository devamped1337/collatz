"""Check finite frequency windows, lags and edited periodic tails.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16180_escape_energy_on_thin_windows/evidence/main.py

Allow a few seconds. Full mode checks Fejer degrees 1 to 98 and 32
representatives. Use --quick for degrees 1 to 10 and eight representatives.
Both modes check ten finite exits and seven edited periodic prefixes.
They do not prove energy growth or exhibit an escaping native start.
Use Python integers and fractions, the repository harness, odd_paths.py and
scripts/collatz_controls.py. No external data files are required.
"""

from __future__ import annotations

import sys
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(
    0,
    str(
        Path(__file__).resolve().parents[2].joinpath(
            'L16179_poles_from_reflected_cycles', 'evidence', 'util'
        )
    ),
)
from odd_paths import check, difference, loss, norm_sq, oracle, read_path, step


def periodic_comparison():
    # Fixed rays and the feed-free switch, using the native loss on edited sites.
    cases = 0
    for inc in (-1, 3, 6, 12, 24, 72, 0):
        modulus = 2 * (inc & -inc) if inc else 1
        x = (
            217
            if not inc
            else next(
                t for t in range(301, 1001, 2) if (t + 1) % modulus == 0 and t % 3
            )
        )
        bits, coeff = [], []
        w = Q(1)
        while len(bits) < 192:
            if inc:
                t = oracle.shortcut_step(x)
                y = t if (t + 1) % modulus == 0 else t + inc
                g = 1
            else:
                y, g = step(x)
                if g == 2:
                    y += next(k for k in range(6, 49, 6) if (y + k) % 16 == 11)
            bits.extend([1] + [0] * (g - 1))
            coeff.extend([w] + [0] * (g - 1))
            w *= loss(x)
            x = y
        check(bits[3:] == bits[:-3], 'periodic comparator')
        check(norm_sq(difference(coeff, 3)) <= 6, 'ray variation')
        cases += 1
    return cases


def arc_minorant(coeff, degree):
    # Multiply by ((1-z)/2)^degree, then integrate against -cos(theta).
    front = coeff
    for _ in range(degree):
        front = [Q(v, 2) for v in difference(front, 1)]
    return -sum(a * b for a, b in zip(front, front[1:]))


def differences_and_bands(degree, count):
    # Coefficients of a normalized Fejer kernel. Its use to thicken
    # intervals and the exponential filter bounds are analytic.
    for d in range(2, degree + 2):
        kernel = [Q(d - abs(j), d) for j in range(1 - d, d)]
        check(sum(kernel) == d and kernel[d - 1] == 1, 'Fejer normalization')
        check(
            all(
                kernel[j] == Q(sum(1 for i in range(d) if 0 <= i + j + 1 - d < d), d)
                for j in range(2 * d - 1)
            ),
            'kernel square',
        )
    # An arc minorant in a finite exit and the exact lag identity.
    lower = []
    for p in (7, 27, 31, 41, 73, 97, 129, 171, 231, 313):
        path, last = read_path(p, 2 * p, {})
        check(last > 2 * p, 'exit sample')
        coeff, w = [], Q(1)
        for x, _, g in path:
            coeff += [w] + [Q(0)] * (g - 1)
            w *= loss(x)
        lower.append(arc_minorant(coeff, 4))
        for h in (1, 2, 3):
            delta = difference(coeff, h)
            corr = [
                sum(x * y for x, y in zip(delta, delta[j:])) for j in range(len(delta))
            ]
            check(
                corr[0] == norm_sq(delta) and corr[0] + 2 * sum(corr[1:]) == 0,
                'zero-frequency identity',
            )
            check(corr[0] <= 4 * norm_sq(coeff), 'difference contraction')
    check(min(lower) > Q(52652, 10**6), 'half-circle minorant')
    # Paired clusters separated by powers of eight. Compare fourth
    # moment of the isolated representatives with full local pairs.
    reps = [8**j for j in range(1, count + 1)]
    diffs = Counter(i - j for i in reps for j in reps)
    check(
        sum(v * v for v in diffs.values()) == 2 * len(reps) ** 2 - len(reps),
        'large sieve',
    )
    return len(lower), min(lower) * 10**6 // 1


def main() -> int:
    """Test finite coefficient identities on native and edited words."""
    args = evidence_parser(__doc__ or 'Check escape energy.').parse_args()
    chk = Checker()
    degree, count = (10, 8) if args.quick else (98, 32)
    chk.check('Lag three on seven periodic edited prefixes', periodic_comparison() == 7)
    chk.check(
        f'Fejer degrees through {degree}, ten exits and {count} representatives',
        differences_and_bands(degree, count) == (10, 52653),
    )
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
