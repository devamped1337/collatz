"""Check the numerical bounds and two finite meeting examples of L15311.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15311_delayed_meetings_in_finite_visitor_sets/evidence/main.py
Both modes take a few seconds or less with Python integers, exact fractions,
and the repository checker. These checks do not show asymptotic existence.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser


def orbit(x: int) -> list[int]:
    """Keep all sites through one, with a finite bound for the examples."""
    sites = [x]
    for _ in range(200):
        if x == 1:
            return sites
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        sites.append(x)
    raise ArithmeticError('first visit not found')


def main() -> int:
    """Check the weight margins, tail rates, and exact paths."""
    evidence_parser(__doc__ or 'Check L15311.').parse_args()
    check = Checker()

    for base, lo in ((3, 3509792), (4, 4876054), (6, 7750250)):
        check.check(f'power of {base}', lo**7 < base**8 * 10**42 < (lo + 1) ** 7)

    p, q, lower, r, c = map(
        Fraction, ('0.90551', '1.99953', '0.99996', '0.205', '0.00881')
    )
    check.check('even gap sum', Fraction(3509793, 3876054) < p)
    check.check('odd gap sum', Fraction(7750251, 3876054) < q < 2)
    check.check('injection at 10000', Fraction(40001, 10000) ** 8 * r**7 < 1)
    trit_one = (1 - c) * (lower - p) - c * (q - lower)
    trit_zero = (1 - c) * (2 * lower - q) - 2 * c * (q - lower)
    check.check('positive coefficient', trit_one > 0)
    check.check(
        'remaining margin', trit_zero + r * trit_one == Fraction(160535879, 10**12)
    )
    check.check('late weight', 3125**200 * 2**28 < 3456**200)
    check.check('binary log bounds', 3**5 < 2**8 and 3**400 > 2**631)
    check.check('shallow words', 9**14 < 8**15)

    # At depth one the two odd visitors are the target and its odd parent.
    target = 1574549
    for g, center in enumerate((target, 1049699)):
        for h in range(-2, 3):
            sites = orbit(center + h)
            check.check(
                f'visit for {g}, {h}',
                (target in sites) == (h == 0) and (h != 0 or sites[g] == target),
            )
            check.check(
                f'meeting for {g}, {h}',
                len(sites) == 147 + g
                and sites[16 + g] == 17515
                and sum(x % 2 for x in sites[: 16 + g]) == 6 + g
                and sum(x % 2 for x in sites[:-1]) == 79 + g,
            )

    paths = [orbit(x) for x in (1143, 1155, 1167)]
    for i, sites in enumerate(paths):
        check.check(f'center {i}', (1733 in sites) == (i == 1))
        check.check(
            f'common image {i}',
            sites[17] == 20 and sum(x % 2 for x in sites[:17]) == 7,
        )
        for j, other in enumerate(paths):
            if i != j:
                check.check(f'avoidance {i}, {j}', set(sites[:3]).isdisjoint(other))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
