"""Check the rotation piece counts, binary coding and aligned gains.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15936_copying_dates_at_the_least_minimizer/evidence/main.py
from the repository root with Python and the shared tools. Allow a few
seconds. Use --quick to reduce the exhaustive binary depth from 10 to 7
and the alignment range from 16 to 8. All comparisons are integral or
rational. There is no simulation of a minimizing escape or its visitors.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def floor_alpha(i: int) -> int:
    """Compare powers to floor i log_3 2, using irrationality for negative i."""
    if i < 0:
        return -1 - floor_alpha(-i)
    count = 0
    while 3 ** (count + 1) <= 2**i:
        count += 1
    return count


def factors(n: int) -> set[str]:
    """Use phases ceil(j alpha)-j alpha, including zero."""
    words = set()
    for j in range(n + 1):
        floors = [floor_alpha(i - j) for i in range(n + 1)]
        words.add(''.join(str(y - x) for x, y in zip(floors, floors[1:])))
    return words


def balanced(bits: str) -> bool:
    """Every difference of two prefix discrepancies must have modulus below one."""
    for start in range(len(bits)):
        odds = 0
        for i in range(start, len(bits)):
            odds += int(bits[i])
            power = 2 ** (i - start + 1)
            if not (3**odds < 3 * power and power < 3 ** (odds + 1)):
                return False
    return True


def orbit(x: int, n: int) -> tuple[list[int], list[int], str]:
    sites = [x]
    counts = [0]
    word = ''
    for _ in range(n):
        bit = x % 2
        word += str(bit)
        x = (3 * x + 1) // 2 if bit else x // 2
        sites.append(x)
        counts.append(counts[-1] + bit)
    return sites, counts, word


def pieces(checker: Checker, depth: int) -> None:
    for n in range(1, depth + 1):
        rotations = factors(n)
        direct = {''.join(w) for w in product('01', repeat=n) if balanced(''.join(w))}
        checker.check(f'phase cuts at length {n}', rotations == direct and len(rotations) == n + 1)
        words = set()
        for start in range(1, 2**n + 1):
            sites, _, word = orbit(start, n)
            words.add(word)
            if word in rotations and len(set(sites[:-1])) == n:
                if n > 2 * max(sites[:-1]).bit_length():
                    raise ArithmeticError('low piece too long')
        checker.check(f'parity bijection at length {n}', len(words) == 2**n)


def climb(checker: Checker, repeat: int) -> None:
    """Force separate climbs and optimize the partition by dynamic programming."""
    bits = '1' * 12 + '0' * 7
    word = bits * repeat
    n = len(word)
    allowed = [factors(i) for i in range(20)]
    # No rotation factor can include three consecutive ones or two consecutive zeros.
    best = [[]]
    for end in range(1, n + 1):
        choices = [
            best[i] + [end]
            for i in range(max(0, end - 19), end)
            if word[i:end] in allowed[end - i]
        ]
        best.append(min(choices, key=len))
    boundaries = set(best[n][:-1])
    used = set()
    crossings = 0
    low = 0
    armed = True
    for date in range(n):
        gain = 3 ** word[:date].count('1')
        if gain <= 2 ** (date + 4):
            low = date
            armed = True
        if armed and gain > 2 ** (date + 6):
            inside = {i for i in boundaries if low < i < date}
            if used & inside or 3 ** (len(inside) + 1) <= 4:
                raise ArithmeticError('disjoint boundary count')
            used.update(inside)
            crossings += 1
            armed = False
    checker.check('all forced climbs witnessed', crossings == repeat and len(used) >= repeat)


def align(checker: Checker, n: int) -> None:
    """Compare the two formulas allowing either sign of lag and ternary offset."""
    x, j, _ = orbit(27, 2 * n)
    y, r, _ = orbit(31, 2 * n)
    signs = set()
    for d in range(-n, n + 1):
        if not d:
            continue
        b = -floor_alpha(-d)
        lam = Fraction(2) ** d / Fraction(3) ** b
        if lam < Fraction(1, 2):
            continue
        signs.add(d > 0)
        for i in range(max(0, -d), min(2 * n, 2 * n - d) + 1):
            k = i + d
            g = Fraction(3 ** j[i], 2**i)
            h = Fraction(3 ** r[k], 2**k)
            exponent = r[k] - j[i] - b
            left = Fraction(3) ** (-exponent) * y[k] - x[i]
            right = g * (y[k] / h / lam - x[i] / g)
            if left != right:
                raise ArithmeticError(f'alignment at {i}, {d}')
    checker.check('both lag signs represented', signs == {True, False})


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    pieces(checker, 7 if args.quick else 10)
    climb(checker, 3 if args.quick else 6)
    align(checker, 8 if args.quick else 16)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
