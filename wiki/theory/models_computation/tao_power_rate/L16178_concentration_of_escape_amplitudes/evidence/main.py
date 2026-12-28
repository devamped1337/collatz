"""Check escape transport and record splitting for L16178.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16178_concentration_of_escape_amplitudes/evidence/main.py

Allow up to a minute. Check 14 shortcut steps at five offsets on
16384 through 20479, and 96 steps of four increasing chains. Use
--quick for 16384 through 16447 and 16 chain steps. Use integers and
fractions with tools and the crossing_paths helper at L16176.
These checks do not certify an infinite product, concentration, a
limiting coefficient or the existence of native escape.
"""

import sys
from fractions import Fraction as Q
from pathlib import Path

from tools import Checker, evidence_parser

helpers = (
    Path(__file__)
    .resolve()
    .parents[2]
    .joinpath('L16176_growth_of_component_crossings', 'evidence', 'util')
)
sys.path.insert(0, str(helpers))
from crossing_paths import chain, check, step


def records(chk, quick):
    count = 0
    for c in (-1, 1, 5, 7, 17):
        for n in range(16384, 16448 if quick else 20480):
            x = n
            odds = 0
            transport = Q(1)
            # Compare 2^(16 W_t - t) without logs.
            seq = [(x, odds, Q(1))]
            for t in range(1, 15):
                odds += x & 1
                y = step(x, c)
                if x & 1:
                    transport *= Q(2 * y, 3 * x)
                x = y
                seq.append((x, odds, Q(1 << (15 * t), 3 ** (16 * odds))))
                if seq[-1][-1] <= max(row[-1] for row in seq[:-1]):
                    continue
                h, length = odds, t
                k = (length + 1) // 2

                def score(j):
                    return Q(1 << (31 * j), 3 ** (32 * (h - seq[length - j][1])))

                scores = {j: score(j) for j in range(k, t + 1)}
                least = min(scores.values())
                l = max(j for j, value in scores.items() if value == least)
                w, r, _ = seq[length - l]
                check(
                    l <= 32 * k
                    and all(scores[j] > scores[l] for j in range(l + 1, t + 1))
                    and all(
                        Q(1 << (15 * j), 3 ** (16 * (h - seq[t - j][1]))) > 1
                        for j in range(1, l + 1)
                    ),
                    'record split',
                )
                rhs = Q(x << l, 3 ** (h - r) * w)
                check(
                    transport == Q(x << t, 3**h * n) == rhs * Q(w << (t - l), 3**r * n),
                    'amplitude product',
                )
                count += 1
    chk.check('Strict records and transport', count > 0 if quick else count == 94802)
    print('record splits and amplitude products', count)


def main() -> int:
    """Check the selected ranges and report all completed comparisons."""
    args = evidence_parser(__doc__).parse_args()
    chk = Checker()
    chk.check('Covering exponent', Q(11, 128) ** 2 > Q(3, 4 * 128))
    records(chk, args.quick)
    length = 16 if args.quick else 96
    for q, z in ((0, 11), (3, 11), (6, 11), (12, 23)):
        edits = chain(z, q, length)
        chk.check(
            f'Transport and quadratic energy on {length} steps, q={q}', bool(edits)
        )
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
