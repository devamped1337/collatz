"""Check the lifting identities, phase counts and strict exponent margins.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15500_odd_spread_near_four/evidence/main.py
Both modes use integers and Arb intervals. Quick mode shortens the
finite samples. No nontrivial positive cycle is known, and these tests
do not verify any limiting argument or the logarithm hypothesis.
"""

from itertools import combinations, combinations_with_replacement
from math import gcd

from flint import arb, ctx

from tools import Checker, evidence_parser


def log(x):
    return arb(x).log() / arb(2).log()


def margins(check):
    theta = log(3)
    singles = (2 * theta - 3) / theta
    pairs = (2 - theta) / theta
    check.check('preliminary power', 2 / theta - 1 < arb('.262') < arb('.311649'))
    check.check('positive alphabet sizes', singles > 0 and pairs > 0)

    first = second = arb(0)
    for j, count, t in [(2, singles, arb('.033588')), (3, pairs, arb('.266667'))]:
        check.check(f'alphabet {j} window', 0 < t < arb(j - 1) / j)
        entropy = -t * log(t) - (1 - t) * log(1 - t)
        first += count * (entropy + t * log(j - 1))
        width = j - 1 - (j - 2) * t - 2 * ((j - 1) * t * (1 - t)).sqrt()
        second += count * log(j) * (1 + width / j) / 2
    check.check('first signed bound', first < arb('.311649'), str(first))
    check.check('second signed bound', second < arb('.311649'), str(second))
    check.check('power shortfall', 30001 * 311649 < 935 * 10**7)


def lifts(check, h):
    """Stay in [2^h,4*2^h) through at most eight returns."""
    minimum = 1 << h
    corrections = []
    for start in range(minimum + 1, 4 * minimum, 2):
        x = raw = start
        g = 0
        previous = None
        recovered = 0
        for i in range(9):
            if not minimum <= x < 4 * minimum:
                break
            floor = (x << g).bit_length() - 1 - h
            uncorrected = raw.bit_length() - 1 - h
            if floor != uncorrected:
                corrections.append((start, i, x, uncorrected, floor))
            mark = 1 if x >= 2 * minimum else 2
            y = mark * x
            if not 2 * minimum <= y < 4 * minimum or (y << floor) != x << (1 + g):
                return False
            if previous is not None:
                last_y, last_floor, last_mark = previous
                scale = 1 << (floor - last_floor)
                if scale * y != 3 * last_y + last_mark:
                    return False
                modulus = 3**i
                recovered = (3 * recovered + last_mark) * pow(scale, -1, modulus)
                recovered %= modulus
                if recovered != y % modulus:
                    return False
            previous = y, floor, mark
            raw *= 3
            value = 3 * x + 1
            exponent = (value & -value).bit_length() - 1
            x = value >> exponent
            g += exponent
    if h == 3:
        check.check('changed floor at 25', corrections == [(25, 4, 17, 7, 8)])
    return True


def clocks(k):
    """Test every coprime rank step between 3/2 and 2 and every initial rank."""
    for a in range(3 * k // 2 + 1, 2 * k):
        if gcd(a, k) != 1:
            continue
        for start in range(k):
            j = start
            first = []
            for i in range(2 * k):
                f, j = divmod(j + a, k)
                if f == 1:
                    if first and first[-1] == i - 1:
                        return False
                    first.append(i)
                elif f != 2:
                    return False
                if abs(k * len(first) - (2 * k - a) * (i + 1)) >= k:
                    return False
            if j != start:
                return False
    return True


def isolate(n):
    """Allow equal summands and one shared summand between competitors."""
    offsets = range(-n, 1)
    for left, right in combinations(combinations_with_replacement(offsets, 2), 2):
        signed = {b: left.count(b) - right.count(b) for b in left + right}
        j = -max(b for b, value in signed.items() if value)
        # Marks at positive indices are arbitrary and must cancel.
        for high in (1, 2):
            marks = {b: 1 if b + j < 0 else 2 if b + j == 0 else high for b in signed}
            diff = sum(marks[b] * value for b, value in signed.items())
            if not diff or diff != signed[-j]:
                return False
    return True


def main():
    args = evidence_parser(__doc__).parse_args()
    ctx.prec = 192
    check = Checker()
    margins(check)
    for h in range(1, 6 if args.quick else 11):
        check.check(f'corrected recurrence at 2^{h}', lifts(check, h))
    for k in range(3, 10 if args.quick else 32):
        check.check(f'isolated steps and prefix counts at period {k}', clocks(k))
    for n in (1, 4, 8 if args.quick else 16):
        check.check(f'mark separation at {n + 1} offsets', isolate(n))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
