"""Check arithmetic for L15338 by inverse lists and finite sample windows.

From the root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15338_component_tests_at_missed_sites/evidence/main.py
Only tools and the standard library are needed. Both modes check the sharp
cutoff, two forced hits, a clock lift and the balance of neighboring windows.
Both modes run the certificate for all inverse endpoints. Full mode also
checks three ternary periods, three sets of shifts and actual graphs.
These calculations do not check any limiting density or infinite orbit.
"""

from __future__ import annotations

from math import gcd
from random import Random

from tools import Checker, evidence_parser
from util.intervals import check_intervals
from util.powers import check_tails

M = 1458


def target(j: int) -> int:
    return 223 + M * j


def lower(j: int) -> int:
    return 3171 + 20736 * j


def shortcut(x: int) -> int:
    return (3 * x + 1) // 2 if x % 2 else x // 2


def counted(j: int, q: int) -> tuple[int, int]:
    x = target(j)
    count = 0
    for _ in range(q):
        count += x % 2
        x = shortcut(x)
    return x, count


def together(j: int, q: int, shifts: tuple[int, ...]) -> bool:
    return len({counted(j + h, q) for h in shifts}) == 1


def endpoints(checker: Checker) -> None:
    checker.check(
        'Equality and the exact date-one sites',
        all(
            9 * lower(j) == 128 * target(j) - 5
            and gcd(target(j), 6) == 1
            and shortcut(target(j)) == 335 + 2187 * j
            for j in (0, 1, 14, 23, 2**50)
        ),
    )
    checker.check(
        'The upper graph bound and the early comparison',
        lower(2) + 1 < 32 * M and 32 * 3**20 < 2**37 and 512 < 15 * 64,
    )
    valid = True
    for residue, first in [(14, 412231), (23, 674375)]:
        for k in (0, 1, 2, 100, 2**40):
            x = first + 6 * 2**17 * k
            j = residue + 27 * k
            valid &= lower(j) <= x and 2 * x < 3 * lower(j)
            for gap in (1, 1, 2, 2, 1, 4, 2, 4):
                valid &= gcd(x, 6) == 1
                x, rem = divmod(3 * x + 1, 2**gap)
                valid &= rem == 0 and x % 2 == 1
            valid &= x == target(j)
    checker.check('The eight-return witnesses in both progressions', valid)
    checker.check(
        'The affine changes under translation by 27',
        3**8 * 6 == 27 * M and 27 * 20736 < 6 * 2**17 and 12 * 2**17 < 3 * 27 * 20736,
    )
    checker.check(
        'Every eighteen consecutive indices include a forced hit',
        all(any((j + h) % 27 in (14, 23) for h in range(18)) for j in range(27)),
    )


def lifting(checker: Checker) -> None:
    rng = Random(82)
    good, obstruction = True, True
    for q in (5, 18, 100, 200):
        mod = 1 << (q - 1)
        for _ in range(8):
            j = 2 ** (q + 2) + rng.randrange(mod)
            step = rng.randrange(1, 500)
            for h in (0, 27, 54, 81):
                x, k = counted(j + h, q)
                good &= counted(j + h + mod * step, q) == (x + 3 ** (6 + k) * step, k)
        j = (-112 * pow(M // 2, -1, mod)) % mod + mod * 2**20
        ends = [counted(i, q) for i in (j, j + mod)]
        obstruction &= all(k == q for _, k in ends)
        obstruction &= sum(x % 2 for x, _ in ends) == 1
        if q >= 100:
            obstruction &= min(x for x, _ in ends) > 2**18 * M * j
    checker.check('The lifted slope after a fixed parity prefix', good)
    checker.check('A premature odd readout can exceed the whole graph', obstruction)


def averages(checker: Checker) -> None:
    n = 8
    bound, balanced = True, True
    for word in range(1 << (n + 2)):
        bits = [(word >> j) & 1 for j in range(n + 2)]
        old, new = sum(bits[:n]), sum(bits[1:])
        bound &= abs((n + 1) * old - n * new) <= 2 * n
        if n <= 3 * old <= 2 * n:
            for chosen in (0, 1):
                balanced &= 3 * sum(abs(b - chosen) for b in bits[:n]) >= n
    checker.check('Bound on changes of a moving window over 1024 words', bound)
    checker.check('Either choice of reference bit in a balanced window', balanced)


def direct_miss(j: int, depth: int) -> bool:
    """Check finite admission with both the actual band and limiting signs."""
    y, cutoff = target(j), lower(j)
    max_duration = 2 * (depth - 1) + 4
    current = [(y, 0)]
    found = False
    for k in range(depth):
        new = []
        for x, b in current:
            if b <= 2 * k + 4:
                offset = (y << b) - 3**k * x
                low = 9 * 2**b - 128 * 3**k
                high = 18 * 2**b - 384 * 3**k
                lower_pass = low > 0 or (low == 0 and 9 * offset <= 5 * 3**k)
                upper_pass = high < 0 or (high == 0 and 18 * offset > 15 * 3**k)
                if not 0 <= offset <= (3**k << b):
                    raise ArithmeticError((j, k, b, offset))
                if lower_pass != (x >= cutoff) or upper_pass != (2 * x < 3 * cutoff):
                    raise ArithmeticError((j, k, b, x))
                found |= cutoff <= x and 2 * x < 3 * cutoff
            if k + 1 == depth:
                continue
            for g in range(1, max_duration - b + 1):
                w, rem = divmod((x << g) - 1, 3)
                if rem == 0 and w % 3:
                    if w <= 0 or w % 2 == 0:
                        raise ArithmeticError(w)
                    new.append((w, b + g))
        current = new
    return not found


def finite_marks(checker: Checker) -> list[bool]:
    markers = {}
    for depth, hits in ((7, 0), (9, 2), (10, 6)):
        period = 3 ** (depth - 6)
        base = period * 2**48
        mask = [direct_miss(base + j, depth) for j in range(period)]
        again = [direct_miss(base + period + j, depth) for j in range(period)]
        checker.check(
            f'Two periods at depth {depth}', mask == again and mask.count(False) == hits
        )
        markers[depth] = mask
    mask = markers[9]
    checker.check(
        'The depth-nine hits are precisely 14 and 23 modulo 27 on this period',
        [i for i, val in enumerate(mask) if not val] == [14, 23],
    )
    return mask


def joint_classes(checker: Checker, mask: list[bool]) -> None:
    q = 128
    power = 1 << (q - 1)
    length = len(mask)
    base = length * power * 2**12
    rng = Random(19)
    for shifts, count in (((0, 1), 23), ((0, 1, 2, 3), 19), ((0, 2, -1, 7), 19)):
        chosen: dict[bool, set[int]] = {True: set(), False: set()}
        for _ in range(4096):
            b = rng.getrandbits(q - 1)
            outcome = together(base + b, q, shifts)
            if len(chosen[outcome]) < 8:
                chosen[outcome].add(b)
            if all(len(group) == 8 for group in chosen.values()):
                break
        ternary = [all(mask[(j + h) % length] for h in shifts) for j in range(length)]
        good = all(len(group) == 8 for group in chosen.values())
        total = 0
        for outcome, group in chosen.items():
            for b in group:
                residues = set()
                for lift in range(length):
                    j = base + b + lift * power
                    residues.add(j % length)
                    matched = together(j, q, shifts)
                    good &= matched == outcome
                    total += int(matched and ternary[j % length])
                good &= len(residues) == length
        checker.check(
            f'Joint lifts for shifts {shifts}',
            good and sum(ternary) == count and total == 8 * count,
        )


def reconstruction(checker: Checker) -> None:
    """Test the two comparisons on arbitrary bit strings of length twelve."""
    n = 12
    tail_ok = side_ok = overlap_ok = True
    for word in range(1 << n):
        bits = [(word >> i) & 1 for i in range(n)]
        # Interpret a zero last bit as eventual clearing in this sample.
        if not bits[-1]:
            for i in range(n):
                last = int(any(bits[i:]))
                changes = sum(
                    x != y for x, y in zip(bits[i:-1], bits[i + 1 :], strict=True)
                )
                tail_ok &= last <= changes <= n * last
        for cycles in (0, 1):
            primary, secondary = (bits, [1] * n) if cycles else ([1] * n, bits)
            for a, b, x, y, l, r in zip(
                bits[:-1],
                bits[1:],
                primary[:-1],
                primary[1:],
                secondary[:-1],
                secondary[1:],
                strict=True,
            ):
                side_ok &= abs(a - b) == abs(x - y) + abs(l - r) and l == 1 - x + a
        for a in range(1, n // 2):
            for b in range(a + 1, n // 2 + 1):
                missed = a - sum(bits[a - 1 : 2 * a - 1])
                ones = sum(bits[b - 1 : 2 * b - 1])
                overlap_ok &= max(0, 2 * a - b) <= missed + ones
    checker.check('A last one and the remaining changes', tail_ok)
    checker.check('Two disjoint cycle families count changes additively', side_ok)
    checker.check('Intersection of two index windows', overlap_ok)


def main() -> int:
    args = evidence_parser('Check the finite calculations of L15338.').parse_args()
    checker = Checker()
    endpoints(checker)
    lifting(checker)
    averages(checker)
    reconstruction(checker)
    check_tails(checker)
    if not args.quick:
        joint_classes(checker, finite_marks(checker))
    check_intervals(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
