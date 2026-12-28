"""Check L16206 on contraction of random gap laws.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16206_contraction_for_random_gaps/evidence/main.py

Allow a few seconds. Check injections and all nonzero relative
shifts through precision seven, expanding the rows through five.
Use --quick to stop at three. This checks finite identities only,
without optimizing over arbitrary input laws or testing trajectories.
Use exact Python integers and fractions, the repository checker and
the local gap_records helper in L16206. No external files are needed.
"""

from __future__ import annotations

import sys
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(
    0,
    str(
        Path(__file__)
        .resolve()
        .parents[2]
        .joinpath('L16206_contraction_for_random_gaps', 'evidence', 'util')
    ),
)
from gap_records import check, phases


def sdpi(chk: Checker, quick: bool) -> None:
    """Compare shifted rows of the reference channel."""
    for k in range(1, 4 if quick else 8):
        m = 3 ** (k - 1)
        pos = phases(k)
        check(
            sorted(pos[((3 * x + 1) * pow(2, -1, 3 * m)) % (3 * m)] for x in range(m))
            == list(range(1, 2 * m, 2)),
            'injections',
        )
        if m == 1:
            chk.check('single input', len(pos) == 2 and (4 ** (m // 2) - 1) == 0)
            continue
        mid = m // 2
        den = 4**m - 1
        vals = []
        for h in range(1, m):
            a = (4**h - 1) * (4 ** (m - h) - 1)
            vals.append(a)
            if k <= 5:
                row = [1 << (2 * m - 1 - i) for i in range(2 * m)]
                other = row[-2 * h :] + row[: -2 * h]
                u = sum(row[: 2 * h])
                v = sum(other[: 2 * h])
                check(sum(row) == sum(other) == den and u - v == a, 'TV')
                check(
                    all(
                        x == y * 4 ** (m - h)
                        for x, y in zip(row[: 2 * h], other[: 2 * h])
                    )
                    and all(
                        y == x * 4**h for x, y in zip(row[2 * h :], other[2 * h :])
                    ),
                    'two likelihoods',
                )
                check(
                    u * (den - v) == a * 4**m and v * (den - u) == a,
                    'binary root products',
                )
        top = max(vals)
        check(
            [i + 1 for i, a in enumerate(vals) if a == top] == [mid, mid + 1], 'extrema'
        )
        tv, eta = F(top, den), F(top, (2**m + 1) ** 2)
        if k == 2:
            check((tv, eta) == (F(5, 7), F(5, 9)), 'mod 9')
        if k == 3:
            check((tv, eta) == (F(28985, 29127), F(28985, 29241)), 'mod 27')
        chk.check(f'k={k}, maximal shifts {mid} and {mid + 1}', 0 < eta < tv < 1)


def main() -> int:
    """Run the selected finite checks."""
    args = evidence_parser(__doc__ or 'Check gap records.').parse_args()
    chk = Checker()
    sdpi(chk, args.quick)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
