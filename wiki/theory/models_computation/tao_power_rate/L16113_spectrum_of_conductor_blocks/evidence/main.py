"""Check finite character polynomials and both frequency constructions.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16113_spectrum_of_conductor_blocks/evidence/main.py
Use exact integers and the shared checker. Allow a few seconds.
Full mode tests determinants through conductor 13, transient powers
through 10, and rectangles through side 16. Quick mode uses 7, 5, 4.
This does not check an infinite operator spectrum.
"""

from __future__ import annotations

from collections import Counter
from functools import cache
from math import comb, gcd

from tools import Checker, evidence_parser


def order(a: int, e: int) -> int:
    """Find the order by walking a unit orbit."""
    j = 1
    x = a % e
    while x != 1:
        x = x * a % e
        j += 1
    return j


@cache
def primitive_sum(d: int) -> int:
    """Sum all primitive roots of unity of order d by divisor subtraction."""
    if d == 1:
        return 1
    return -sum(primitive_sum(i) for i in range(1, d) if d % i == 0)


def determinant(e: int, check: Checker) -> Counter[tuple[int, int]]:
    """Accumulate signed permutation terms as polynomials in the phase."""
    units = [j for j in range(e) if gcd(j, e) == 1]
    half = pow(2, -1, e)
    states = Counter({(0, 0, 0, 0): 1})
    for column in units:
        h = half * column % e
        entries = [(column, 0, 0, 0), (h, 1, 0, 0), (3 * h % e, 1, 1, h)]
        new = Counter()
        for (mask, n, k, phase), value in states.items():
            for row, step, odd, angle in entries:
                if mask & (1 << row):
                    continue
                sign = (-1) ** (step + (mask >> row).bit_count())
                key = mask | (1 << row), n + step, k + odd, (phase + angle) % e
                new[key] += sign * value
        states = new

    counts = Counter()
    for (_, n, k, phase), value in states.items():
        counts[n, k, phase] += value
    coeff = Counter()
    for n, k in {(n, k) for n, k, _ in counts}:
        for d in range(1, e + 1):
            if e % d:
                continue
            group = [counts[n, k, j] for j in range(e) if e // gcd(e, j) == d]
            check.check(f'unit orbit {e}, {n}, {k}, {d}', len(set(group)) == 1)
            coeff[n, k] += group[0] * primitive_sum(d)
    return coeff


def check_polynomial(e: int, check: Checker) -> None:
    """Test the two edge polynomials, support, and commutator phases."""
    p = determinant(e, check)
    units = [j for j in range(e) if gcd(j, e) == 1]
    d = len(units)
    o, m = order(2, e), order(3, e)
    for n in range(d + 1):
        edge = (-1) ** (n // o) * comb(d // o, n // o) if n % o == 0 else 0
        check.check(f'even edge {e}, {n}', p[n, 0] == edge)
        j = n // m
        target = (-1) ** (d - d // o + j + n) * comb(d // m, j) if n % m == 0 else 0
        check.check(f'top edge {e}, {n}', (-1) ** d * p[d, n] == target)
    for (n, k), value in p.items():
        if value:
            check.check(f'support {e}, {n}, {k}', (2**n - 3**k) % e == 0)
    for j in units:
        p_q = j * pow(2, -1, e) % e
        q_p = p_q * pow(2, -1, e) % e
        check.check(f'commutator {e}, {j}', (p_q - q_p) % e == q_p != 0)


def check_powers(n: int, check: Checker) -> None:
    """Follow each branch choice and keep phases as integer numerators."""
    e = 8 * 3**n + 1
    half = pow(2, -1, e)
    counts = Counter()
    for word in range(1 << n):
        site, phase = 2**n, 0
        for j in range(n):
            site = (site * half) % e
            if word >> j & 1:
                phase += site
                site = (3 * site) % e
        check.check(f'angle {n}, {word}', 8 * phase < e)
        counts[site] += 1
    expected = Counter({3**j: comb(n, j) for j in range(n + 1)})
    check.check(f'final rows {n}', counts == expected)


def check_rectangle(n: int, check: Checker) -> None:
    """Test both boundary norms with the phase removed and bound its size."""
    e = 6 ** (2 * n + 2) + 1
    half = pow(2, -1, e)
    sites = {(a, b): 2**a * 3**b for a in range(n + 1) for b in range(n + 1)}
    check.check(
        f'rectangle {n}',
        len(set(sites.values())) == (n + 1) ** 2
        and all(0 < x < e and gcd(x, e) == 1 for x in sites.values()),
    )
    wave_sites = []
    for a in range(1, n + 1):
        for b in range(n):
            site = sites[a, b]
            h = site * half % e
            check.check(f'phase {n}, {a}, {b}', 0 < h <= 6**n)
            wave_sites.append((a, b, site, h))
    for x, y in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
        even, odd = Counter(), Counter()
        for a, b, site, h in wave_sites:
            value = x**a * y**b
            even[h] += value
            even[site] -= x * value
            odd[3 * h % e] += value
            odd[site] -= x * y * value
        check.check(
            f'shift residual {n}, {x}, {y}',
            sum(v**2 for v in even.values()) == 2 * n
            and sum(v**2 for v in odd.values()) == 4 * n - 2,
        )


def main() -> int:
    """Run each finite test at the selected cutoff."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    limit, power, side = (7, 5, 4) if args.quick else (13, 10, 16)
    orders = [e for e in range(2, limit + 1) if gcd(e, 6) == 1]
    for e in orders:
        check_polynomial(e, check)
    for n in range(1, power + 1):
        check_powers(n, check)
    for n in range(1, side + 1):
        check_rectangle(n, check)
    print(
        f'Conductors {orders}, powers through {power}, rectangle sides through {side}'
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
