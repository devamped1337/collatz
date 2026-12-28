"""Test common words, cancellation by later shifts, and the cut intercept.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15791_a_fair_word_for_fixed_lists_of_shifts/evidence/main.py
from the repository root with Python and the shared tools.
Enumerate through ten bits (six with --quick). These exact integer
checks take about a second and do not test asymptotic error bounds.
"""

from __future__ import annotations

from tools import Checker, collatz_t, evidence_parser


def run(x: int, n: int) -> tuple[int, int]:
    """Return the shortcut site and count at a common date."""
    count = 0
    for _ in range(n):
        count += x % 2
        x = collatz_t(x)
    return x, count


def rational(x: int, den: int, n: int) -> tuple[int, int]:
    """Read the shortcut from a numerator over an odd denominator."""
    count = 0
    for _ in range(n):
        if x % 2:
            count += 1
            x = 3 * x + den
        x //= 2
    return x, count


def lifts(checker: Checker, limit: int) -> None:
    """Check lift independence and exact dependence between disjoint pairs."""
    hits = words = 0
    for n in range(1, limit + 1):
        size = 1 << n
        for u in range(1, size + 1):
            a, b, c, d = [run(u + k, n) for k in (0, 1, size, size + 1)]
            for (site, count), lifted in ((a, c), (b, d)):
                if lifted != (site + 3**count, count):
                    raise ArithmeticError(f'lift at {(n, u)}')
            if (a == b) != (c == d):
                raise ArithmeticError(f'paired comparisons at {(n, u)}')
            if a == b and run(u, n + 1) != run(u + 1, n + 1):
                raise ArithmeticError(f'persistence at {(n, u)}')
            if n == 3:
                hits += a == b
            words += 1
    checker.check('every positive lift representative', words == (1 << (limit + 1)) - 2)
    checker.check('one joint hit at three bits', hits == 1)
    checker.check(
        'three-bit sites and counts at four',
        [run(x, 3) for x in (4, 5, 12, 13)] == [(2, 1), (2, 1), (5, 1), (5, 1)],
    )
    print(f'{words} words, {hits} joint hit out of eight at three bits')


def later_shifts(checker: Checker, limit: int) -> None:
    """Add a rational shift after an earlier comparison in the mixed difference."""
    total = hits = 0
    for s in range(4, limit + 1, 2):
        den = 3 ** (s // 2)
        for p in range(1, s // 2):
            step = 4**p * (den // 3**p)
            for u in range(1, (1 << s) + 1):
                x = den * u
                y = x + step
                site, count = run(u, 2 * p)
                pair = rational(y, den, 2 * p)
                if pair != (den * site + 3**count * (den // 3**p), count):
                    raise ArithmeticError(f'rational displacement at {(s, p, u)}')
                a = rational(x, den, s)
                b = rational(y, den, s)
                if a == b:
                    hits += 1
                    later = 1 << s
                    if rational(x + later, den, s + 3) != rational(y + later, den, s + 3):
                        raise ArithmeticError(f'later translation at {(s, p, u)}')
                total += 1
    expected = sum((s // 2 - 1) * (1 << s) for s in range(4, limit + 1, 2))
    checker.check('all initial rational shifts', total == expected)
    checker.check('meetings before the later shift', hits == {6: 15, 10: 740}[limit])
    print(f'{total} comparisons, {hits} cancellations')


def cuts(checker: Checker, limit: int) -> None:
    """Test the ideal common anchor and actual sites at two different lifts."""
    rows = negative = 0
    for t in range(1, limit + 1):
        size = 1 << t
        shifts = (0, 1, 1, 3, size + 5)
        for u in range(1, size + 1):
            states = [run(u + k, t) for k in shifts]
            p = min(count for _, count in states)
            a = next(k for k, (_, count) in zip(shifts, states, strict=True) if count == p)
            anchor = 3**p * (u + a) // size
            for k, (site, count) in zip(shifts, states, strict=True):
                offset = size * site - 3**count * (u + k)
                ratio = 3 ** (count - p)
                for j in range(3):
                    term = (ratio * j * size + 3 * 3**count * (k - a)) // (3 * size)
                    diff = ratio * anchor + term - site
                    if size * abs(diff) > size * (1 + ratio) + offset:
                        raise ArithmeticError(f'cut bound at {(t, u, a, k, j)}')
                    v = anchor + 3**p * 7
                    actual = run(u + size * 7 + k, t)
                    if actual != (ratio * v + term - diff, count):
                        raise ArithmeticError(f'cut slope at {(t, u, a, k, j)}')
                    rows += 1
                    negative += k < a
    checker.check('all rows and common fractions', rows == 15 * ((1 << (limit + 1)) - 2))
    checker.check('shifts below the anchor', negative == {6: 489, 10: 8019}[limit])
    print(f'{rows} cut comparisons, {negative} shifts below the anchor')


def main() -> int:
    """Compare complete words at each included depth."""
    args = evidence_parser(__doc__).parse_args()
    limit = 6 if args.quick else 10
    checker = Checker()
    lifts(checker, limit)
    later_shifts(checker, limit)
    cuts(checker, limit)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
