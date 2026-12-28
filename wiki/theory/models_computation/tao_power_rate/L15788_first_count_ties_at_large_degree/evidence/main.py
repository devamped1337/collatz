"""Check residue classes, finite restarts and reflection for affine pairs.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15788_first_count_ties_at_large_degree/evidence/main.py
from the repository root with Python and the shared tools. Use --quick for
fewer bits. Integer enumeration takes a few seconds and tests finite
identities only. It gives no asymptotic probability or distance bound.
"""

from __future__ import annotations

from collections import Counter
from itertools import product
from math import comb

from tools import Checker, evidence_parser

# Initial gap, numerator and denominator exponent.
PAIRS = ((1, 0, 0), (1, 1, 1), (2, -7, 2), (3, 19, 0), (1, 17, 0))


def word(start: int, denominator: int, bits: int) -> tuple[int, int, int]:
    """Return the scaled site, odd count and unscaled word numerator."""
    site, count, offset = start, 0, 0
    for t in range(bits):
        if site % 2:
            site = (3 * site + denominator) // 2
            count += 1
            offset = 3 * offset + 2**t
        else:
            site //= 2
    return site, count, offset


def residues(checker: Checker, limit: int) -> None:
    """Check both orders and witness the nonzero translate explicitly."""
    total = upper = lower = 0
    for degree, z, b in PAIRS:
        den = 3**b
        lift = z * pow(den, -1, 2**limit) % 2**limit
        valid = True
        for t in range(1, limit + 1):
            for x in range(2**t):
                total += 1
                y = 3**degree * x + lift
                u, j, cu = word(x, 1, t)
                v, k, cv = word(y, 1, t)
                w, h, cw = word(den * 3**degree * x + z, den, t)
                gap = degree + k - j
                power = 3 ** abs(gap)
                valid &= (h, cw) == (k, cv)
                if gap >= 0:
                    upper += 1
                    intercept = v - power * u
                    scaled = w - power * den * u
                    valid &= (2**t * intercept - 3**k * lift - cv) % power == 0
                else:
                    lower += 1
                    intercept = u - power * v
                    scaled = den * u - power * w
                    valid &= (2**t * intercept - cu) % power == 0
                if min(j, k) >= b:
                    valid &= scaled % den == 0
        checker.check(f'lift, residue and clearance at {(degree, z, b)}', valid)
    checker.check('both orders occur', min(upper, lower) > 0)
    u, j, _ = word(1, 1, 1)
    v, k, _ = word(10, 3, 1)
    checker.check('nonintegral first tie', 1 + k == j and v - 3 * u == -1)
    for t in range(1, limit + 1, 2):
        lift = (2 ** (t + 1) - 1) // 3
        v, k, cv = word(lift, 1, t)
        translated = (2**t * v - cv) % 9 != 0
        checker.check(f'translation at t={t}', k == 1 and translated == (t % 6 != 5))
    print(f'{total} paired prefixes, {upper} V upper, {lower} U upper')


def restart(checker: Checker, limit: int) -> None:
    """Check (3) at fixed finite horizon, splitting at the middle bit."""
    cut = limit // 2
    histories = 0
    for degree, z, b in PAIRS:
        den = 3**b
        cost = signed = residual = 0
        for x in range(2**limit):
            _, j, _ = word(x, 1, limit)
            _, k, _ = word(den * 3**degree * x + z, den, limit)
            cost += abs(degree + k - j) - degree
        for x in range(2**cut):
            histories += 1
            u, j, _ = word(x, 1, cut)
            v, k, _ = word(den * 3**degree * x + z, den, cut)
            gap = degree + k - j
            g = abs(gap)
            intercept = v - 3**g * den * u if gap >= 0 else den * u - 3**g * v
            tail = limit - cut
            signed += 2 * max(-gap, 0) * 2**tail
            for fresh in range(2**tail):
                y = den * 3**g * fresh + intercept
                j1 = word(fresh, 1, tail)[1]
                k1 = word(y, den, tail)[1]
                residual += abs(g + k1 - j1) - g
        checker.check(f'signed restart at {(degree, z, b)}', cost == signed + residual)
    print(f'{histories} restart prefixes, {len(PAIRS) * 2**limit} full words')


def reflection(checker: Checker, limit: int) -> None:
    """Check both parities of the barrier and the tilted density."""
    cases = 0
    for q in range(1, limit + 1):
        tilted = Counter()
        minima = Counter()
        for signs in product((-1, 1), repeat=q):
            position = low = 0
            for sign in signs:
                position += sign
                low = min(low, position)
            minima[low] += 1
            tilted[position] += 3 ** signs.count(-1)
        checker.check(f'tilted denominator q={q}', sum(tilted.values()) == 4**q)
        checker.check(f'tilt at q={q}', all(
            tilted[q - 2 * j] == comb(q, j) * 3**j for j in range(q + 1)
        ))
        for d in range(1, q + 1):
            cases += 1
            hits = sum(count for low, count in minima.items() if low <= -d)
            terminal = sum(comb(q, j) * (1 + (2 * j > q + d))
                           for j in range((q + d + 1) // 2, q + 1))
            checker.check(f'reflection at q={q}, d={d}', hits == terminal)
    print(f'{cases} walk barriers')


def main() -> int:
    """Run a finite binary enumeration."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    limit = 6 if args.quick else 10
    residues(checker, limit)
    restart(checker, limit)
    reflection(checker, limit)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
