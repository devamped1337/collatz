"""Test entrance weights and the outflow sign on small finite domains.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16212_positive_entrances_at_tilted_minima/evidence/main.py
Allow one second. All arithmetic is rational. This tests finite balances
including sets that are not closed. The limits require the proof.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import combinations

from tools import Checker, evidence_parser, syracuse

# The three rows through 9 from the gap recursion.
_ROWS = ((1,), (0, 1, 2), tuple(F(n, 7) for n in (0, 8, 16, 0, 11, 4, 0, 2, 22)))


def index(x: int) -> int:
    """Return ceil(log_3 x) without rounding."""
    j = 0
    while 3**j < x:
        j += 1
    return j


def w(x: int) -> F:
    """Return the value at the site's own cutoff."""
    row = _ROWS[index(x)]
    return F(row[x % len(row)], x)


def c(x: int) -> F:
    """Read the common row for all parents of the output."""
    row = _ROWS[max(0, index(syracuse(x)) - 1)]
    return F(3 * row[x % len(row)], 3 * x + 1)


def incoming(domain: tuple[int, ...]) -> dict[int, F]:
    """Subtract only parents inside the domain."""
    masses = {x: w(x) for x in domain}
    for x in domain:
        y = syracuse(x)
        if y in masses:
            masses[y] -= c(x)
    return masses


def main() -> int:
    """Check the signed and positive formulas on the same sets."""
    evidence_parser(__doc__ or 'Small domains.', quick=False).parse_args()
    checker = Checker()
    sites = tuple(range(1, 10, 2))
    for n in range(1, len(sites) + 1):
        for domain in combinations(sites, n):
            mass = incoming(domain)
            outflow = sum(c(x) for x in domain if syracuse(x) not in mass)
            charge = sum(w(x) - c(x) for x in domain)
            checker.check(
                f'Nonnegative entrances and balance on {domain}',
                min(mass.values()) >= 0 and sum(mass.values()) == charge + outflow,
            )
    resolved = (1, 3, 5)
    checker.check(
        'Resolved sites in the box through nine',
        {x for x in sites if syracuse(x) in resolved} == set(resolved)
        and syracuse(3) == 5
        and syracuse(5) == 1
        and syracuse(9) == 7
        and syracuse(7) > 9,
    )
    masses = incoming(sites)
    checker.check(
        'Resolved mass falls between three and nine',
        sum(masses[x] for x in resolved)
        == F(99, 560)
        < sum(incoming((1, 3)).values())
        == F(1, 4),
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
