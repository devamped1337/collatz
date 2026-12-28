"""Test the rounded powers, gap drift, stopping date, and child strides.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15790_agreement_at_one_date_for_translates/evidence/main.py
from the repository root using Python and tools. Allow a few seconds.
Use --quick for smaller ranges. All tests are exact integer identities.
They do not verify the analytic or asymptotic inputs.
"""

from __future__ import annotations

from tools import Checker, evidence_parser


def rounded(checker: Checker, maximum: int) -> None:
    """Check the expansion by rounding powers with positive and negative shifts."""
    rows = discrepancies = 0
    for k in range(1, maximum + 1):
        for q in range(-3, 4):
            a = k * 3 ** max(q, 0)
            b = 3 ** max(-q, 0)
            if a < b:
                continue
            values = []
            errors = []
            while a >= b:
                y = (2 * a + b) // (2 * b)
                values.append(y)
                errors.append(7 * abs(a - b * y) >= b)
                a *= 3
                b *= 4
            m = len(values) - 1
            total = 4**m
            for j in range(m):
                digit = 3 * values[j] - 4 * values[j + 1]
                if abs(digit) > 3 or (digit and not (errors[j] or errors[j + 1])):
                    raise ArithmeticError((k, q, j, digit))
                discrepancies += digit != 0
                total += 4**j * 3 ** (m - 1 - j) * digit
            if values[-1] != 1 or total != 3**m * values[0]:
                raise ArithmeticError((k, q, total))
            rows += 1
    expected = sum(maximum - 3**j + 1 for j in (3, 2, 1, 0, 0, 0, 0))
    checker.check('eligible powers', rows == expected)
    checker.check('nonzero discrepancy', discrepancies > 0)
    print(f'{rows} rounded rows, {discrepancies} nonzero discrepancies')


def row(x: int, t: int) -> tuple[int, int]:
    """Read the shortcut site and the count of odd departures."""
    count = 0
    for _ in range(t):
        if x % 2:
            x = 3 * x + 1
            count += 1
        x //= 2
    return x, count


def prefixes(checker: Checker, depth: int) -> None:
    """Check conditional gap drift and each real restart stride."""
    seen = departures = 0
    strides = set()
    for t in range(depth):
        for y in range(1, 2**t + 1):
            for k in range(1, 10):
                sites = [y, y + k]
                left, right = [row(x, t)[1] for x in sites]
                gap = right - left
                lower = min(left, right)
                gaps = []
                for bit in (0, 1):
                    u = bit * 2**t
                    first = [row(x + u, t + 1) for x in sites]
                    second = [row(x + u + 2 ** (t + 1), t + 1) for x in sites]
                    gaps.append(first[1][1] - first[0][1])
                    smaller = min(count for _, count in first)
                    steps = []
                    for (x, i), (z, j) in zip(first, second, strict=True):
                        if i != j or z - x != 3**i:
                            raise ArithmeticError((k, t, y, bit, i, j))
                        steps.append((z - x) // 3**lower)
                    if min(steps) != 3 ** (smaller - lower):
                        raise ArithmeticError((k, t, y, bit, steps))
                    strides.add(min(steps))
                leave = int(gap == 0 and gaps[0] != 0)
                drift = sum(map(abs, gaps)) - 2 * abs(gap)
                if sum(gaps) != 2 * gap or drift != 2 * leave:
                    raise ArithmeticError((k, t, y, gap, gaps))
                departures += leave
                seen += 1
    checker.check('all prefix tests', seen == 9 * (2**depth - 1))
    checker.check('both strides at a split', strides == {1, 3})
    checker.check('both drift cases', 0 < departures < seen)
    print(f'{seen} prefix tests, {departures} departures')


def deadlines(checker: Checker, maximum: int) -> None:
    """Bracket actual first agreement on all lifts through the exact fair date."""
    pairs = expected = hits = 0
    for scale in range(2, maximum + 1):
        h = 0
        while 4 ** (h + 1) <= scale**2 * 3 ** (h + 1):
            h += 1
        expected += scale * 2**h
        for k in range(1, scale + 1):
            for x in range(1, 2**h + 1):
                y, z = x, x + k
                a = b = 0
                first = h + 1
                for t in range(1, h + 1):
                    y, i = row(y, 1)
                    z, j = row(z, 1)
                    a += i
                    b += j
                    if y == z and a == b:
                        first = min(first, t)
                end = row(x + 2**h, h) == row(x + k + 2**h, h)
                if end != (first <= h):
                    raise ArithmeticError((scale, k, x, first))
                hits += first == h
                pairs += 1
    checker.check('all fair pairs', pairs == expected)
    checker.check('final date matters', hits > 0)
    checker.check('earlier disagreement', row(2, 3) != row(3, 3))
    checker.check('first agreement at four', row(2, 4) == row(3, 4) == (2, 2))
    checker.check(
        'equal sites without equal counts', row(1, 1) == (2, 1) and row(4, 1) == (2, 0)
    )
    print(f'{pairs} fair pairs, {hits} agree first at the deadline')


def main() -> int:
    """Use both directions of every comparison, including under optimization."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    rounded(checker, 32 if args.quick else 256)
    prefixes(checker, 6 if args.quick else 9)
    deadlines(checker, 4 if args.quick else 7)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
