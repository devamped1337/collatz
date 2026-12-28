"""Check constants and finite record identities for L15379.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15379_count_errors_with_an_explicit_deadline/evidence/main.py
from the repository root. Both modes take a few seconds with tools,
integer powers and rational arithmetic. They check the 6/125 saving
in the tail calculation, the propagation of constants, small signed
cells and progression samples. The exceptional set estimates at
nontrivial widths require the mathematical proof.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from functools import cache
from math import factorial, gcd

from tools import Checker, evidence_parser

OFFSETS = (-1, 1, 5, 7, -9, 9, -15, 15, -25, 25)


def check_constants(checker: Checker) -> None:
    """Clear the denominators in the tail, record and deadline bounds."""
    checker.check(
        'count threshold and Chernoff gain',
        3 ** (256 * 93) < 2 ** (255 * 148)
        and (93**93 * 55**55) ** 125 * 2 ** (119 * 148) > 148 ** (148 * 125),
    )
    checker.check(
        'unit strip and geometric ratio',
        64**125 < 2**6 * 63**125 and 93 * 64 < 55 * 256,
    )
    checker.check(
        'entropy and spacer constants',
        3**5 < 2**8 and 36 + 2 + 1 <= 40 and 2 * (8 * 32 + 3) <= 2**10,
    )
    # At step i the next length is at least n / 2^(8i).
    checker.check(
        'twelve iterations and the small length bound',
        2 * 66 <= 2**8
        and sum(10 + 4 * i for i in range(1, 13)) == 432
        and 432 <= 2 * 288
        and 3 * 96 <= 288,
    )
    checker.check(
        'residue discrepancy on a complete period',
        Fraction(1, 2) * Fraction(24, 25) + 1 + Fraction(3, 5) < 3
        and 3 * 8 * 2**288 + 9 * factorial(3) * 6**4 < 2**294,
    )
    checker.check(
        'record correction',
        513**256 < 2 * 512**256 and 7 * 512 < 3 * 2048,
    )
    cells = 4097 * (2**294 + 2 * factorial(4) * 64**5) + 4 * factorial(3) * 2**4
    checker.check(
        'record imbalance and strip convolution',
        1024**3 * max(2 * 4097, cells) < 2**340 and 256 * (1 + 4 * 2**340) < 2**352,
    )
    checker.check(
        'terminal progression, strips and shells',
        2 + Fraction(7 * 1024, 3) < 4097
        and 2 * (4097 + 1) < 2**14
        and 64 * 2 ** (14 + 352) < 2**400
        and 4**125 < 3**125 * 2**119
        and 2**401 * 2 * 4 <= 2**404,
    )


@cache
def positive(length: int, count: int) -> bool:
    """Compare W with length/256 exactly."""
    return 2 ** (255 * length) > 3 ** (256 * count)


def step(x: int, q: int) -> int:
    """Apply the shortcut on all signed integers."""
    return (3 * x + q) // 2 if x % 2 else x // 2


def ordinary_rows(checker: Checker, t: int) -> Counter[tuple[int, int]]:
    """Tabulate ordinary record words by count and terminal residue."""
    rows = Counter()
    total = weighted = 0
    for start in range(2**t):
        x = start
        counts = [0]
        for _ in range(t):
            counts.append(counts[-1] + x % 2)
            x = step(x, 1)
        j = counts[-1]
        numerator = 2**t * x - 3**j * start
        total += numerator
        weighted += numerator * 3 ** (t - j)
        if all(positive(t - i, j - counts[i]) for i in range(t)):
            rows[j, x % 3**j] += 1
    checker.check(
        f'affine numerator and scaled offset means at date {t}',
        4 * total == t * 4**t and 2 * weighted == 2**t * (4**t - 3**t),
    )
    return rows


def class_sum(rows: Counter[tuple[int, int]], q: int, y: int, j: int) -> int:
    """Sum ordinary rows over all solutions of q z = y modulo 3^j."""
    d = gcd(q, 3**j)
    if y % d:
        return 0
    modulus = 3**j // d
    z = y // d * pow(q // d, -1, modulus) % modulus
    return sum(rows[j, z + i * modulus] for i in range(d))


def check_cells(checker: Checker) -> None:
    """Build record sets by lifting sites and compare with ordinary words."""
    rows = [ordinary_rows(checker, t) for t in range(13)]
    for q in OFFSETS:
        cells = 0
        for y in range(-9, 10):
            current = [{y}]
            for t, table in enumerate(rows):
                following = [set() for _ in range(t + 2)]
                for j, starts in enumerate(current):
                    if len(starts) != class_sum(table, q, y, j):
                        raise ArithmeticError(
                            f'class sum mismatch at {q}, {y}, {t}, {j}'
                        )
                    cells += 1
                    for x in starts:
                        if 3 * abs(2**t * y - 3**j * x) > 512 * abs(q) * 2**t:
                            raise ArithmeticError('record correction')
                        if positive(t + 1, j):
                            following[j].add(2 * x)
                        if positive(t + 1, j + 1) and (2 * x - q) % 3 == 0:
                            following[j + 1].add((2 * x - q) // 3)
                # Multiply the normalized recurrence by 3R at the new date.
                for j, starts in enumerate(following):
                    if not positive(t + 1, j):
                        continue
                    even = len(current[j]) if j <= t else 0
                    odd = current[j - 1] if j else set()
                    signed = sum(3 * ((2 * x - q) % 3 == 0) - 1 for x in odd)
                    if 3 * len(starts) != 3 * even + len(odd) + signed:
                        raise ArithmeticError('signed predecessor mass')
                current = following
        checker.check(f'records at q = {q}, all dates and targets', cells == 19 * 91)


def check_progressions(checker: Checker) -> None:
    """Count parity words and low-displacement extensions on odd strides."""
    for q in OFFSETS:
        complete = True
        for d in sorted({gcd(q, 3**j) for j in range(4)}):
            for length in range(11):
                seen = set()
                low = 0
                for i in range(2**length):
                    x = d * (i - 421)
                    word = 0
                    for _ in range(length):
                        word = 2 * word + x % 2
                        x = step(x, q)
                    seen.add(word)
                    low += not positive(length, word.bit_count())
                complete &= len(seen) == 2**length and low**125 <= 2 ** (119 * length)
        checker.check(f'progression periods and tails at q = {q}', complete)


def check_grids(checker: Checker) -> None:
    """Lift translated signed classes through the whole deadline."""
    width = 17
    n = (width**256 - 1).bit_length()
    for a in (-9, -5, -3, 3, 5, 9):
        for q in (1, 5, 7):
            classes = Counter()
            for start in range(-11, -11 + width):
                u = -start * pow(2, -n, abs(a)) % abs(a)
                classes[u] += 1
                x = start
                z = (x + (u << n)) // a
                correction = u << n
                for _ in range(n):
                    if x % 2 != z % 2 or x != a * z - correction:
                        raise ArithmeticError('grid parity or site mismatch')
                    correction = correction * 3 ** (x % 2) // 2
                    x, z = step(x, a * q), step(z, q)
                if x != a * z - correction:
                    raise ArithmeticError('terminal grid site mismatch')
            checker.check(
                f'grid multiplier {a}, base offset {q}, deadline {n}',
                len(classes) == abs(a)
                and max(classes.values()) - min(classes.values()) == 1,
            )


def main() -> int:
    """Run the full checks in either mode."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    check_constants(checker)
    check_cells(checker)
    check_progressions(checker)
    check_grids(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
