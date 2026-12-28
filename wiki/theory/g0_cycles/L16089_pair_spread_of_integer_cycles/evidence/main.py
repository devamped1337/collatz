"""Check the two-step carries, all relevant jumps, rank returns, and numerical bounds.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L16089_pair_spread_of_integer_cycles/evidence/main.py
The rank checks take 32 <= N <= 400, or 32 <= N <= 160 with --quick.
Both modes take a few seconds or less with integers, fractions, and
the repository evidence helpers. The checks test parts of the proof.
They neither exhibit a nontrivial cycle nor verify the inputs from
other claims, the general recurrence argument, or the limiting ranges.
"""

from __future__ import annotations

from fractions import Fraction
from math import gcd

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Take one shortcut step."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def carries(word: str) -> dict[tuple[int, ...], int]:
    """Recover all orientations and carries from integer starting sites."""
    q = len(word)
    values = {}
    for start in range(1, 4**q + 1):
        x = start
        bits = []
        for w in word:
            y = step(x)
            if x % 2 + y % 2 != int(w):
                break
            if w == '1':
                bits.append(y % 2)
            x = step(y)
        else:
            values[tuple(bits)] = 4**q * x - 3 ** sum(map(int, word)) * start
    return values


def table() -> tuple[int, int]:
    """Check (3), the six-pair table, and the complete signed carry tests."""
    expected = [(0, 0), (1, 1), (1, 2), (2, 5)]
    for x in range(1, 17):
        w, c = expected[x % 4]
        if x % 2 + step(x) % 2 != w or 4 * step(step(x)) != 3**w * x + c:
            raise ArithmeticError((x, 'pair rule'))
    for q in (2, 3):
        raw = carries('1' * q)
        width = max(raw.values()) - min(raw.values())
        if len(raw) != 2**q or width != 4**q - 3**q or 4 * width >= 9 * 3**q:
            raise ArithmeticError((q, 'ordinary return'))
    patterns = [
        ('112111', 6229, (729, 972, 576, 768, 1024)),
        ('111211', 7669, (729, 972, 1296, 768, 1024)),
    ]
    choices = []
    for is_high, (word, base, coeff) in enumerate(patterns):
        raw = carries(word)
        if len(raw) != 32:
            raise ArithmeticError((word, 'coverage'))
        for bits, value in raw.items():
            if base + sum(a * b for a, b in zip(coeff, bits, strict=True)) != value:
                raise ArithmeticError((word, bits, value))
            choices.append((is_high, value))
    pairs = {(0, 0)}
    sizes = []
    for h in range(1, 5):
        pairs = {(n + i, s + v) for n, s in pairs for i, v in choices}
        if h == 2 and len({s for _, s in pairs}) != len(pairs):
            raise ArithmeticError('two-term tie with unequal counts')
        if h in (2, 4):
            sizes.append(len(pairs))
    totals = {s for _, s in pairs}
    if max(totals) - min(totals) >= 2 * 3**9:
        raise ArithmeticError('four-term spread')
    jumps = {(n, m) for n, s in pairs for m in range(5) if (m, s - 3**9) in pairs}
    if jumps != {(4, 0)}:
        raise ArithmeticError(jumps)
    return sizes[0], sizes[1]


def returns(limit: int) -> tuple[int, int, int]:
    """Read the weights directly up to the first return for each offset."""
    counts = {2: 0, 3: 0, 6: 0}
    for n in range(32, limit + 1):
        for d in range(261 * n // 1000 + 1, (263 * n - 1) // 1000 + 1):
            if gcd(d, n) != 1:
                continue
            for span in range(1, n // 32 + 1):
                interval = range(n - d, n - span)
                cuts = set()
                for j in interval:
                    if j + span >= n:
                        raise ArithmeticError((n, d, j, span))
                    after = (j + d) % n
                    ranks = [after]
                    while (ranks[-1] + d) % n not in interval:
                        ranks.append((ranks[-1] + d) % n)
                        if len(ranks) > 6:
                            raise ArithmeticError((n, d, 'long return'))
                    q = len(ranks)
                    counts[q] += 1
                    cut = n - after - 3 * d
                    if q == 6:
                        cuts.add(cut)
                    for a in range(span + 1):
                        w = ''.join('2' if (r + a) % n >= n - d else '1' for r in ranks)
                        expected = '1' * q
                        if q == 6:
                            expected = '111211' if a < cut else '112111'
                        if w != expected:
                            raise ArithmeticError((n, d, span, j, a, w))
                if cuts != set(range(1, span + 1)):
                    raise ArithmeticError((n, d, span, cuts))
    return counts[2], counts[3], counts[6]


def margins(check: Checker) -> None:
    """Bound the constants in (4), both finite ranges, and the large range."""
    lower = Fraction(69, 100)
    ratio = Fraction(1263, 1000)
    rate = Fraction(739, 1000)
    check.check(
        'pair weight interval',
        3**53 > 2**84
        and 3**41 < 2**65
        and 2 * (Fraction(1, 3) + Fraction(1, 81)) > lower
        and 2 / (Fraction(65, 41) + 1 / (3 * 2**40 * lower)) > 2 - rate
        and Fraction(106, 84) < ratio
        and 17087915 > 2**24,
    )
    for b, c, height, shift, bits in [(23, 57, 28, 6, 15), (47, 8230, 4000, 10, 38)]:
        t = b + shift
        check.check(
            f'time and code bounds from b={b}',
            c / (3 * lower) < height
            and 12 * height * ratio**2 + 9 < 4 ** (shift - 1)
            and 5 * (t + 2) < 2 ** (b - bits)
            and 13 * bits - 11 > 8 * (rate * t + 1)
            and 13 * (1 - 1 / ((t + 2) * lower)) > 8 * rate,
        )
    b = 8191
    check.check(
        'height and recurrence estimates at the large-range boundary',
        2**54 * ratio**6 + 4 < 2**57
        and 2**b > (2**150 * b**8) ** 25
        and b > 200 / lower
        and 4320 * b**2 * 2**200 < 2**b
        and 1600 * (9 * b) ** 5 * b < 3 * 2**150 * b**8
        and 3 * 255**128 > 256**128,
    )
    check.check(
        'fourfold count',
        3**5 < 2**8
        and 5**3 < 2**7
        and Fraction(24, 25) * b > 70
        and rate * (Fraction(31, 12) * b + 31) + 1 < Fraction(48, 25) * b,
    )


def main() -> int:
    """Run the selected finite checks."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    sizes = table()
    check.check(f'carry totals by type count {sizes}', sizes == (810, 17129))
    counts = returns(160 if args.quick else 400)
    expected = (208, 1350, 121) if args.quick else (7638, 47805, 3989)
    check.check(f'first returns after 2, 3, 6 pairs {counts}', counts == expected)
    margins(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
