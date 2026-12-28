"""Check the cancellation behind the absence of Mahler equations.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14653_no_mahler_equation_in_base_two_or_three/evidence/main.py
Allow one minute. With --quick the run takes a few seconds.

Integer arithmetic. Ranks are computed modulo the prime 2^31-1; full column
rank modulo a prime gives full column rank over the rationals and the reals.

- for 3x+1: T^q(2^q n+e) = 3^J n+T^q(e) with J the odd count of the first q
  steps from e, and J = q exactly for e = -1 modulo 2^q, where
  T^q(-1+2^q w) = -1+3^q w;
- the linear system obtained by setting to zero the coefficient of each map in
  the equation sum_i P_i(z) B(z^(k^i)) = R(z) has only the zero solution, for
  the orders and degrees listed at run time, k = 2 and k = 3;
- control: for the basin of 1 under 3x-1, which has three known cycles, the
  coefficient columns of z^t B(z^(k^i)) are independent past the degree of
  R. The theorem is not proved for that map.

The proof treats every order and degree; the program treats finitely many.
"""

from __future__ import annotations

from functools import cache

from tools import Checker, evidence_parser

PRIME = 2**31 - 1
CYCLES = (1, 5, 17)


def step(x: int, sign: int) -> int:
    """Apply the shortcut map of 3x + sign to any integer."""
    return x // 2 if x % 2 == 0 else (3 * x + sign) // 2


def normalize(q: int, e: int) -> tuple[int, int]:
    """Return the map (J, T^q e) that the section 2^q n + e reduces to."""
    count = 0
    for _ in range(q):
        count += e % 2
        e = step(e, 1)
    return (count, e)


def rank(rows: list[list[int]]) -> int:
    """Return the rank modulo PRIME."""
    basis: dict[int, list[int]] = {}
    for row in rows:
        row = [x % PRIME for x in row]
        for col in range(len(row)):
            if row[col] == 0:
                continue
            if col not in basis:
                inverse = pow(row[col], -1, PRIME)
                basis[col] = [x * inverse % PRIME for x in row]
                break
            factor = row[col]
            row = [
                (x - factor * y) % PRIME for x, y in zip(row, basis[col], strict=True)
            ]
        if len(basis) == len(row):
            break
    return len(basis)


def check_normal_form(chk: Checker, top: int) -> None:
    """Check the reduction of binary sections with any integer offset."""
    exact = True
    extreme = True
    for q in range(top + 1):
        for e in range(-3 * 2**q, 3 * 2**q):
            count, site = normalize(q, e)
            for n in (1, 2, 7):
                x = 2**q * n + e
                for _ in range(q):
                    x = step(x, 1)
                exact = exact and x == 3**count * n + site
            if (e + 1) % 2**q == 0:
                w = (e + 1) // 2**q
                extreme = extreme and (count, site) == (q, -1 + 3**q * w)
            else:
                extreme = extreme and count < q
    chk.check('T^q(2^q n+e) = 3^J n+T^q(e)', exact)
    chk.check('J = q exactly for e = -1 modulo 2^q, with the stated site', extreme)


def cancellation_rank(base: int, order: int, degree: int) -> tuple[int, int]:
    """Return the rank and the number of unknown coefficients."""
    unknowns = [(i, t) for i in range(order + 1) for t in range(degree + 1)]
    rows: dict[tuple[int, tuple[int, int]], list[int]] = {}
    for rho in range(base**order):
        for col, (i, t) in enumerate(unknowns):
            if (rho - t) % base**i:
                continue
            offset = (rho - t) // base**i
            if base == 3:
                target = (order - i, offset)
            else:
                target = normalize(order - i, offset)
            rows.setdefault((rho, target), [0] * len(unknowns))[col] += 1
    return (rank(list(rows.values())), len(unknowns))


def check_cancellation(chk: Checker, quick: bool) -> None:
    """Check that only the zero equation cancels."""
    cases = ((2, 1), (2, 2), (2, 3), (3, 1), (3, 2))
    if not quick:
        cases += ((2, 4), (2, 5), (3, 3))
    for base, order in cases:
        degree = 6 if quick else 20
        found, size = cancellation_rank(base, order, degree)
        chk.check(
            f'base {base}, order {order}, degree at most {degree}: '
            f'{size} coefficients vanish',
            found == size,
        )


@cache
def label(x: int) -> int:
    """Return the least cycle member that x reaches under 3x-1, or fail."""
    start = x
    for _ in range(10_000):
        if x in CYCLES:
            return x
        x = step(x, -1)
        if x < start:
            return label(x)
    raise ValueError(f'Unresolved trajectory from {start}; no label assigned')


def check_control(chk: Checker, quick: bool) -> None:
    """Check independence of the coefficient columns on the basin of 1."""
    cases = ((2, 1, 8), (3, 1, 8)) if quick else ((2, 2, 10), (2, 3, 8), (3, 2, 8))
    rows = 1500 if quick else 6000
    for base, order, degree in cases:
        unknowns = [(i, t) for i in range(order + 1) for t in range(degree + 1)]
        matrix = []
        # coefficients of z^m past degree 40, the largest degree allowed for R
        for m in range(41, 41 + rows):
            row = []
            for i, t in unknowns:
                index, rest = divmod(m - t, base**i)
                row.append(int(rest == 0 and label(index) == 1))
            matrix.append(row)
        chk.check(
            f'control: base {base}, order {order}, degree at most {degree}: '
            f'{len(unknowns)} columns are independent',
            rank(matrix) == len(unknowns),
        )


def main() -> int:
    """Run every check."""
    args = evidence_parser(__doc__ or 'Check Mahler cancellation.').parse_args()
    chk = Checker()
    check_normal_form(chk, 5 if args.quick else 9)
    check_cancellation(chk, args.quick)
    check_control(chk, args.quick)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
