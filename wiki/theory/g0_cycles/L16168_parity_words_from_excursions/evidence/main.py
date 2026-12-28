"""Check the excursion and phase arguments of L16168.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L16168_parity_words_from_excursions/evidence/main.py

Allow a few seconds. Use Python integers, fractions, and the gap arithmetic
of L16167. Check first drops below 294912, the 386-row comparison, finite
excursions through start 511, and phase support through word length 12.
Use --quick for odd starts below 4096, excursions through 63 and length 8.
No nontrivial closed integer lap or asymptotic claim is tested.
"""

from __future__ import annotations

import sys
from fractions import Fraction as F
from math import comb
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(
    0,
    str(
        Path(__file__)
        .resolve()
        .parents[2]
        .joinpath('L16167_radial_gap_polynomial', 'evidence', 'util')
    ),
)
from gap_words import check, marked_words, phase_check, step


def ceil_ratio(a, b):
    return -((-a) // b)


def dates_bound(quick):
    """Check a separate finite ceiling estimate by rounding each row up."""
    N = 9 << 15
    longest = 0
    for x in range(3, 4096 if quick else N, 2):
        y = x
        for j in range(1, 1001):
            y = step(y)
            if y < x:
                break
        check(y < x, 'finite descent')
        longest = max(longest, j)
        if x >= 9:
            n = (x // 9).bit_length() - 1
            a = (step(x) // 9).bit_length() - 1
            check(a - n == int(x >= 12 << n), 'date width')
    check(
        2 * sum(F(1, j * 3**j) for j in range(1, 20, 2)) > F(693147, 10**6), 'log two'
    )
    check(1000 * (3 * N + 1) ** 401 < 1001 * (3 * N) ** 401, 'short drift')
    check(45 - 12 * (F(4, 3) + F(1, N)) > F(2899, 100), 'net weight')
    check(
        1732052**2 * N > (3 * N + 1) * 10**12
        and 1414213**2 < 2 * 10**12
        and 2732052 * 1000 < 2 * 1414213 * 966,
        'tail tilt',
    )
    K = F(10**8, 2079441 * 2899)
    total = 0
    for n in range(15, 401):
        den = 1001 * 3**n
        row = 0
        for j in range(1, n + 1):
            z = (1000 << n) * 3 ** (n - j)
            first = 266 * max(0, 45 * den - 12 * z)
            second = 195 * (max(0, 45 * den - 36 * z) + max(0, 45 * den - 20 * z))
            row += comb(n - 1, j - 1) * (first + second)
        total += ceil_ratio(
            10**12 * K.numerator * row, (K.denominator * 1260 * den) << n
        )
    tail = 90 * K * F(966, 1000) ** 401 * F(1000, 34)
    extra = ceil_ratio(10**12 * tail.numerator, tail.denominator)
    check(
        (total, extra) == (961919560568, 41533303) and total + extra < 10**12, 'ceiling'
    )
    return longest


def parity(x, t):
    word = 0
    for j in range(t):
        word |= (x & 1) << j
        x = step(x)
    return word


def excursions(limit):
    """Use first drops as the lower ends of the descending arcs."""
    seen = 0
    for x in range(3, limit + 1, 2):
        sites = [x]
        while sites[-1] >= x:
            check(len(sites) <= 1000, 'first drop')
            sites.append(step(sites[-1]))
        check(len(set(sites)) == len(sites), 'simple path')
        for t in range(x.bit_length(), max(sites).bit_length()):
            cutoff = 1 << t
            high = [j for j, y in enumerate(sites) if y >= cutoff]
            first, last = high[0], high[-1]
            ascent = sites[:first]
            descent = sites[last + 1 : -1]
            odd = sum(y % 2 for y in ascent)
            even = sum(1 - y % 2 for y in descent)
            check(
                sites[last] == 2 * sites[last + 1]
                and (sites[-1] << (even + 1)) >= cutoff,
                'last halving',
            )
            low = ascent + descent
            words = {parity(y, t) for y in low}
            check(max(low) < cutoff and len(words) == len(low), 'distinct words')
            check(
                sum(w % 2 for w in words) >= odd and len(words) >= odd + even,
                'two word counts',
            )
            # The exact correction on the rising arc is numerator / denominator.
            numerator = sites[first] << first
            denominator = x * 3**odd
            check(
                numerator >= denominator
                and x * 3**odd * numerator >= (cutoff * denominator) << odd,
                'odd departures on the ascent',
            )
        seen += 1
    return seen


def main() -> int:
    """Separate arithmetic, simple paths, and formal phase checks."""
    args = evidence_parser(__doc__ or 'Check excursions.').parse_args()
    chk = Checker()
    longest = dates_bound(args.quick)
    chk.check(
        'First drops and rounded comparison',
        0 < longest <= 164 if args.quick else longest == 164,
    )
    chk.check(
        'Both sides of first-drop excursions',
        excursions(63 if args.quick else 511) == (31 if args.quick else 255),
    )
    limit = 8 if args.quick else 12
    count = null = 0
    for _, gaps in marked_words(limit):
        count += 1
        null += len(phase_check(gaps)[1])
    chk.check(
        f'{count} marked words and {null} missing orders',
        count == (1 << limit) - 1 and (null > 0 if args.quick else null == 166),
    )
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
