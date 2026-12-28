"""Check the incoming mass and classify first odd exits on small intervals.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16216_entrance_mass_of_an_unresolved_class/evidence/main.py
Allow a few seconds. Infinite gap sums use their exact geometric tails.
"""

from __future__ import annotations

from fractions import Fraction as F

from tools import Checker, evidence_parser, syracuse


def incoming(y: int, ceiling: int, row: list[F]) -> F:
    """Sum exterior parents over a full period starting just beyond the cutoff."""
    period = 2 * len(row)
    first = 1
    while y << first <= 3 * ceiling + 1:
        first += 1
    total = F(0)
    for gap in range(first, first + period):
        v, rem = divmod((y << gap) - 1, 3)
        if not rem:
            total += 3 * row[v % len(row)] / (y << gap)
    return total * (1 << period) / ((1 << period) - 1)


def label(x: int, ceiling: int) -> tuple[int, int]:
    """Use a positive outlet or a negative least cycle site, and the exit date."""
    path = []
    while x <= ceiling and x not in path:
        path.append(x)
        x = syracuse(x)
    if x > ceiling:
        return path[-1], len(path)
    return -min(path[path.index(x) :]), ceiling + 1


def check_box(n: int, rows: list[list[F]]) -> bool:
    """Compare raw parent sums with component charges and the single outlet."""
    ceiling = 3**n
    raw, charge, survivors, initial = {}, {}, {}, {}
    for x in range(1, ceiling + 1, 2):
        j = next(i for i in range(n + 1) if 3**i >= x)
        parent_row = rows[max(0, j - 1)]
        mass = incoming(x, ceiling, parent_row)
        initial[x] = mass
        if (mass > 0) != (x % 3 != 0) or mass < 0:
            return False
        w = rows[j][x % 3**j] / x
        z, duration = label(x, ceiling)
        raw[z] = raw.get(z, 0) + mass
        charge[z] = charge.get(z, 0) + w
        if syracuse(x) <= ceiling:
            k = next(i for i in range(n) if 3 ** (i + 1) >= syracuse(x))
            charge[z] -= 3 * rows[k][x % 3**k] / (3 * x + 1)
        if duration > n:
            survivors[z] = survivors.get(z, 0) + mass
    if charge != raw:
        return False
    # Instead of reading the exit dates, kill the mass that passes the ceiling.
    mass_at = initial
    for _ in range(n):
        updated = {}
        for x, mass in mass_at.items():
            y = syracuse(x)
            if y <= ceiling:
                updated[y] = updated.get(y, 0) + mass
        mass_at = updated
    by_label = {}
    for x, mass in mass_at.items():
        z, _ = label(x, ceiling)
        by_label[z] = by_label.get(z, 0) + mass
    return by_label == survivors


def main() -> int:
    """Compute the periodic rows before grouping incoming weights."""
    evidence_parser(__doc__ or 'Check finite class weights.', quick=False).parse_args()
    checker = Checker()
    rows = [[F(1)]]
    for n in range(1, 6):
        row = rows[-1]
        rows.append([incoming(x, 0, row) * x for x in range(3**n, 2 * 3**n)])
        if n >= 3:
            checker.check(
                f'Class and survivor masses at ceiling {3**n}', check_box(n, rows)
            )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
