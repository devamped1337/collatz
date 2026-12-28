"""Check centered digits and continuation of counted meetings.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15943_low_frequencies_of_many_odd_counts/evidence/main.py
from the repository root with Python and the shared tools.
The full run takes a few seconds. Use --quick for smaller ranges.
These integer tests do not certify any asymptotic estimate.
"""

from __future__ import annotations

from tools import Checker, evidence_parser


def digits(checker: Checker, n: int, margin: int) -> None:
    """Compare centered residues with the signed list and its weighted sum."""
    modulus = 2**n
    bound = 3 ** (n // 2) // 2**margin
    scale = [pow(4, p, modulus) * pow(3, -p, modulus) for p in range(n // 2 + 1)]
    starts = set()
    tests = 0
    for r in range(-bound, bound + 1):
        if not r:
            continue
        q = [(r * x + modulus // 2) % modulus - modulus // 2 for x in scale]
        diff = [4 * x - 3 * y for x, y in zip(q, q[1:])]
        j = next(i for i, x in enumerate(diff) if x)
        starts.add(j)
        if not 4**j <= abs(q[j]) <= modulus >> margin:
            raise ArithmeticError(f'first digit at {r}')
        total = 0
        for i in range(margin // 2):
            p = j + i
            digit, remainder = divmod(diff[p], modulus)
            if remainder or abs(digit) > 3:
                raise ArithmeticError(f'digit at {r}, {p}')
            if digit and 7 * max(abs(q[p]), abs(q[p + 1])) < modulus:
                raise ArithmeticError(f'character witness at {r}, {p}')
            total = 4 * total + 3**i * digit
            if modulus * total != 4 ** (i + 1) * q[j] - 3 ** (i + 1) * q[p + 1]:
                raise ArithmeticError(f'telescoping at {r}, {p}')
            if abs(total) > 2 * 3 ** (i + 1):
                raise ArithmeticError(f'list bound at {r}, {p}')
            tests += 1
    checker.check('both signs at all lengths', tests == bound * margin)
    checker.check('delayed first digit', max(starts) >= 3)
    print(f'{tests} prefixes, {len(starts)} first positions')


def follow(x: int, steps: int) -> tuple[int, int]:
    """Use numerators with common denominator 3^5."""
    count = 0
    for _ in range(steps):
        if x % 2:
            x = 3 * x + 3**5
            count += 1
        x //= 2
    return x, count


def comparisons(checker: Checker, n: int) -> None:
    """Test all subsets in one cell and both choices of two later bits."""
    denominator = 3**5
    shifts = [4**p * 3 ** (5 - p) for p in range(1, 6)]
    meetings = continued = failures = 0
    for mask in range(1, 8):
        shift = sum(x for i, x in enumerate(shifts[:3]) if mask >> i & 1)
        for y in range(2**n):
            for slope, offset in ((1, -11), (5, 1), (9, 4)):
                x = denominator * (slope * y + offset)
                z = x + slope * shift
                a, h = follow(x, 2)
                b, k = follow(z, 2)
                if h != k or 4 * (b - a) != slope * 3**h * shift:
                    raise ArithmeticError(f'displacement at {x}, {z}')
                if follow(x, 8) != follow(z, 8):
                    failures += 1
                    continue
                meetings += 1
                for w in (0, shifts[3], shifts[4], shifts[3] + shifts[4]):
                    pair = (x + slope * w, z + slope * w)
                    if follow(pair[0], n) != follow(pair[1], n):
                        raise ArithmeticError(f'continuation at {pair}')
                    continued += 1
    checker.check('meetings and failures', min(meetings, failures) > 0)
    checker.check('all comparisons', meetings + failures == 21 * 2**n)
    checker.check('all continuations', continued == 4 * meetings)
    print(f'{meetings} meetings, {failures} failures, {continued} continuations')


def main() -> int:
    """Check the two selected finite ranges."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    digits(checker, 24 if args.quick else 32, 12)
    comparisons(checker, 9 if args.quick else 11)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
