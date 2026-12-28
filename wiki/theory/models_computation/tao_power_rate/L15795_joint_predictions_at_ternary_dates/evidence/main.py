"""Check phase lifts, ternary dates, counted ties, and local resampling.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15795_joint_predictions_at_ternary_dates/evidence/main.py
from the repository root with Python and the shared tools. The full integer
checks take a few seconds. Use --quick for smaller depths. These checks
do not establish any limiting law, mixing estimate, or theorem about
eventual integer orbits.
"""

from __future__ import annotations

from collections import Counter
from itertools import product
from math import prod

from tools import Checker, evidence_parser


def centered(value: int, modulus: int) -> int:
    """Return the signed residue for an odd modulus."""
    return (value + modulus // 2) % modulus - modulus // 2


def phases(checker: Checker, bound: int) -> None:
    """Check the phase and integer carry in the last-trit calculation."""
    lifts = carries = 0
    signs = set()
    for e in range(1, bound + 1):
        power = 3**e
        for z in range(-power, power + 1):
            if z % 3 == 0:
                continue
            lift = z * pow(power, -1, 4 ** (2 * e)) % (4 ** (2 * e))
            for q in range(-((e + 1) // 2), e + 1):
                a = -z * pow(4, q - e, power) % power
                previous = 0
                for i in range(1, e + 1):
                    residue = centered(a * 4**i, 3**i)
                    digit, rem = divmod(residue - 4 * previous, 3 ** (i - 1))
                    if rem or abs(digit) > 3 or (i == 1 and abs(digit) != 1):
                        raise ArithmeticError(f'carry at {e}, {z}, {q}, {i}')
                    previous = residue
                    carries += 1
                    s = e - q - i
                    if 0 <= s <= 2 * e:
                        diff = power * lift - z - 4**s * residue
                        if diff % (4**s * 3**i):
                            raise ArithmeticError(f'phase at {e}, {z}, {q}, {i}')
                        signs.add(z > 0)
                        lifts += 1
    checker.check('both orientations', len(signs) == 2)
    checker.check('lifted phases', lifts == (50072 if bound == 6 else 2444))
    checker.check('centered carries', carries == (76680 if bound == 6 else 3780))
    print(f'{lifts} lifts, {carries} carries')


def arrival(n: int, z: int) -> tuple[int, int]:
    """Use the unreduced denominator and stop on exact divisibility."""
    modulus = 3**n
    value = z % modulus or modulus
    steps = 0
    while value % modulus:
        if value % 2:
            value = 3 * value + modulus
        value //= 2
        steps += 1
    return steps, value // modulus


def grids(checker: Checker, bound: int) -> None:
    """Compare reduced-denominator evolution and the arrival parity."""
    starts = units = both = unequal = 0
    for n in range(1, bound + 1):
        power = 3**n
        for z in range(1, power + 1):
            starts += 1
            time, site = arrival(n, z)
            value, modulus = z, power
            while modulus > 1 and value % 3 == 0:
                value //= 3
                modulus //= 3
            if modulus > 1:
                units += 1
                if ((-1) ** time * value * (2 * site - 1) + 1) % 3:
                    raise ArithmeticError(f'parity at {n}, {z}')
            initial = value
            for i in range(time):
                if modulus == 1:
                    raise ArithmeticError(f'premature integer at {n}, {z}')
                if value % 2:
                    modulus //= 3
                    value += modulus
                value //= 2
                if (2 ** (i + 1) * value - initial) % modulus:
                    raise ArithmeticError(f'trit transport at {n}, {z}, {i}')
            if (value, modulus) != (site, 1):
                raise ArithmeticError(f'first integer at {n}, {z}')
            other, mark = arrival(n, z + 1)
            if n == 7 and time == other:
                both += 1
                if site != mark:
                    unequal += 1
    checker.check('positive grid', 2 * starts == 3 ** (bound + 1) - 3)
    checker.check('nonintegral starts', units == starts - bound)
    if bound == 7:
        checker.check('finite ties with unequal marks', (both, unequal) == (154, 133))
    print(f'{starts} grid points, {units} parity tests')


def record(z: int, n: int) -> tuple[int, int]:
    """Return the numerator over 3^n and count at date 2n."""
    count = 0
    for _ in range(2 * n):
        if z % 2:
            z = 3 * z + 3**n
            count += 1
        z //= 2
    return z, count


def partitions(checker: Checker, bound: int) -> None:
    """Check common lifts and the distinction between two tie tests."""
    pairs = same_count = meetings = 0
    for n in range(1, bound + 1):
        modulus = 3**n
        for u in range(4**n):
            for b in {1, 3 ** (n - 1), modulus - 1}:
                row = [record(modulus * u + x, n) for x in (0, b)]
                new = [record(modulus * (u + 4**n) + x, n) for x in (0, b)]
                if (row[0] == row[1]) != (new[0] == new[1]):
                    raise ArithmeticError(f'partition at {n}, {u}, {b}')
                for (x, p), (y, q) in zip(row, new):
                    if p != q or y - x != 3**p * modulus:
                        raise ArithmeticError(f'slope at {n}, {u}, {b}')
                pairs += 1
                meetings += row[0] == row[1]
                same_count += row[0][1] == row[1][1]
    checker.check('all paired lifts', pairs == 4 ** (bound + 1) - 8)
    checker.check('count ties alone can overcount', 0 < meetings < same_count)
    print(f'{pairs} paired lifts, {same_count} count ties, {meetings} meetings')


def resampling(checker: Checker, depth: int) -> None:
    """Count equal outputs by local shifts and by edge signs."""
    shifts = (0, 1, 2)
    delays = (-2, 1, 0)
    h, s = 2, 5
    signs = list(product((-1, 1), repeat=3))
    totals = Counter()
    for a in range(3**depth):
        rows = []
        for b, u in zip(shifts, delays):
            elapsed, _ = arrival(depth, pow(2, -u, 3**depth) * (a + b))
            outcomes = []
            for v in range(s):
                p = u + elapsed + v - 2 * h
                z = pow(2, -p, 3**h) * (a % (3**h) + b)
                extra, w = arrival(h, z)
                outcomes.append((p + extra + w + a % 3) % 3)
            rows.append(outcomes)
        hits = sum(x == y == z for x, y, z in product(*rows))
        signed = 0
        for f, g in product(signs, repeat=2):
            signed += prod((
                sum(f[x] for x in rows[0]),
                sum(f[y] * g[y] for y in rows[1]),
                sum(g[z] for z in rows[2]),
            ))
        if signed != len(signs) ** 2 * hits:
            raise ArithmeticError(f'edge signs at {a}')
        totals[hits] += 1
    checker.check('all common bases', sum(totals.values()) == 3**depth)
    checker.check('nonconstant agreement counts', len(totals) > 1)
    print(f'{3**depth * s**3} draws, {sum(t * c for t, c in totals.items())} ties')


def main() -> int:
    """Compare exact finite observations on the chosen ranges."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    phases(checker, 4 if args.quick else 6)
    grids(checker, 4 if args.quick else 7)
    partitions(checker, 4 if args.quick else 6)
    resampling(checker, 3 if args.quick else 5)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
