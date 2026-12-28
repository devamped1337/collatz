"""Check the response estimates of L16192.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L16192_response_gap_on_integer_cycles/evidence/main.py

Allow a few seconds. Use integers, fractions and the ceiling_words helper
of L16191 to check the energy constants and all forward arcs on ceiling
necklaces through eight odd departures (five with --quick). These finite
returns do not establish the limiting separation on integer cycles.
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
        .joinpath('L16191_spread_from_eight_sums', 'evidence', 'util')
    ),
)
from ceiling_words import check, green_products, labels, necklaces


def energy():
    # Positive terms suffice for both lower bounds on logarithms.
    for q, target in ((3, F(693147, 10**6)), (2, F(10986, 10000))):
        check(2 * sum(F(1, j * q**j) for j in range(1, 21, 2)) > target, 'logarithm')
    check(3 * 1268**2 < 4 * F(10986, 10) ** 2, 'cosh difference')
    check(
        sum(F((-1) ** (j + 1), j * j) for j in range(1, 10)) < F(83, 100),
        'alternating bound',
    )
    check(F(2, 2**21 - 1) < F(1, 10**5), 'outer translates')
    bound = (F(693147, 10**6) * F(100, 547) - F(1660, 21 * 1268) - F(1, 10**5)) * F(
        1, 21
    )
    check(
        bound > F(3, 1000)
        and 4 < 3 * F(10986, 10000) ** 2 * F(106, 100) ** 2
        and F(3, 1000) > F(26, 10000) * F(106, 100) * F(1063, 1000),
        'energy gap',
    )

    return bound


def main() -> int:
    args = evidence_parser(__doc__ or 'Check response.').parse_args()
    chk = Checker()
    for r, m in ((F(-1, 3), F(1, 2)), (F(1, 5), F(3, 2))):
        chk.check(
            f'Delay coefficient for reflection {r}', r != 1 and 1 + r == m * (1 - r)
        )
    chk.check(
        'Energy increment and reciprocal gap', energy() == F(23438654411, 7646895900000)
    )
    limit = 5 if args.quick else 8
    cases = 0
    for w in necklaces(limit):
        _, q, z, _, _ = labels(w)
        green_products(w, z, q)
        cases += 1
    chk.check(
        f'Delay recurrence, rows, columns and arcs through p={limit}',
        cases == (17 if args.quick else 204),
    )
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
