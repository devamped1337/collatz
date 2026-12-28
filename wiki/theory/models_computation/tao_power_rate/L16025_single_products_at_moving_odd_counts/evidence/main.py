"""Check the cyclic and angular calculations for a single product.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/evidence/main.py
Allow a few seconds with Python integers, fractions, mpmath, and tools.
Both modes test all odd starts through 255 and all angular vertices.
The cyclic samples stop at 15 bits (8 with --quick). Normal integrals
are numerical diagnostics. No probability limit is tested.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction as F
from itertools import pairwise, product

from mpmath import mp

from tools import Checker, evidence_parser


def _sites(check: Checker) -> None:
    for x in range(1, 256, 2):
        y = x
        for _ in range(128):
            y = 3 * y + 1
            y //= y & -y
        check.check(f'odd map from {x}', y == 1)
    check.check('smallest cyclic mean bound', 772**1000 < 257**1000 * 2**1587)
    check.check('largest cyclic mean bound', 3**1000 > 2**1584)
    check.check('growth on triples', 772**3 < 32 * 257**3)

    # A separate control changes the odd rule only at site 1201.
    y = 1201
    sites = set()
    bits = []
    steps = 0
    for _ in range(41):
        sites.add(y)
        z = 3 * y + (35 if y == 1201 else 1)
        steps += (z & -z).bit_length() - 1
        bits.append(2 + y.bit_length() - z.bit_length())
        y = z // (z & -z)
    check.check('altered lap', y == 1201 and len(sites) == 41 and steps == 65)
    pairs = list(zip(bits, bits[2:] + bits[:2], strict=True))
    check.check(
        'altered pair counts',
        Counter(pairs) == {(1, 1): 10, (1, 0): 7, (0, 1): 7, (0, 0): 17},
    )
    signs = Counter((a - c) * (b - d) for (a, b), (c, d) in product(pairs, repeat=2))
    check.check('altered ordered products', signs[1] == 340 and signs[-1] == 98)


def _words(check: Checker, limit: int) -> None:
    totals = (0, 2, 3, 2, 5, 5, 7, 10, 12, 17, 22, 29, 39, 51, 68)
    for n in range(1, limit + 1):
        count = 0
        for bits in product('01', repeat=n):
            word = ''.join(bits)
            if '11' in word * 2 or '000' in word * 3:
                continue
            count += 1
            k = word.count('1')
            pairs = Counter(word[i] + word[(i + 2) % n] for i in range(n))
            check.check(
                f'ordered counts for {word}',
                [pairs[p] for p in ('11', '10', '01', '00')]
                == [3 * k - n, n - 2 * k, n - 2 * k, k],
            )
        check.check(f'cyclic words at length {n}', count == totals[n - 1])


def _log(x: F) -> int:
    k = x.numerator.bit_length() - x.denominator.bit_length()
    return k - (x < F(2) ** k)


def _fold(x: F) -> F:
    return x / F(2) ** _log(x)


def _reading(x: F) -> tuple[int, int]:
    return 2 + _log(x) - _log(3 * x), 2 + _log(9 * x) - _log(27 * x)


def _masses(q: F, r: F) -> tuple[F, F, F, F]:
    # Cut z in [1,2) whenever one of the eight uncorrected floors changes.
    scales = (q, q / r)
    cuts = {F(1), F(2)}
    for scale in scales:
        cuts.update(_fold(1 / (scale * 3**i)) for i in range(4))
    same = split = pos = neg = F(0)
    for left, right in pairwise(sorted(cuts)):
        x = q * (left + right) / 2
        a, b = _reading(x)
        c, d = _reading(x / r)
        width = right - left
        same += width * (a == b == 1)
        split += width * (a != b)
        sign = (a - c) * (b - d)
        pos += width * (sign == 1)
        neg += width * (sign == -1)
    return same, split, pos, neg


def _angles(check: Checker) -> None:
    base = {_fold(F(1, 3**i)) for i in range(4)}
    check.check('bit cuts', base == {1, F(32, 27), F(4, 3), F(16, 9)})
    expected = [(5, 10, 27), (5, 5, 16), (5, 7, 18), (5, 7, 24)]
    means = (F(413, 1000), F(416, 1000))
    mixed = []
    for q, (x, y, den) in zip(sorted(base), expected, strict=True):
        a, b, _, _ = _masses(q, F(1))
        check.check(f'angular probabilities at {q}', (a * den, b * den) == (x, y))
        for m in means:
            pos = m * a + (3 * m - 1) * (1 - a - b)
            neg = (1 - 2 * m) * b
            check.check(f'cycle against angle {m},{q}', 31 * neg < 11 * pos)
            mixed.append(neg / pos)
    check.check('maximum mixed ratio', max(mixed) == F(1740, 4933))
    cyclic = []
    for m, n in product(means, repeat=2):
        pos = (3 * m - 1) * n + (3 * n - 1) * m
        neg = 2 * (1 - 2 * m) * (1 - 2 * n)
        check.check(f'cycle against cycle {m},{n}', 31 * neg < 11 * pos)
        cyclic.append(neg / pos)
    check.check('maximum cyclic ratio', max(cyclic) == F(30276, 98707))

    ratios = sorted({_fold(x / y) for x, y in product(base, repeat=2)})
    check.check(
        'relative scales',
        ratios == [1, F(9, 8), F(32, 27), F(4, 3), F(3, 2), F(27, 16), F(16, 9)],
    )
    rows = []
    for r in ratios:
        gaps = []
        for q in sorted(base | {_fold(b * r) for b in base}):
            _, _, pos, neg = _masses(q, r)
            check.check(f'two marks {q},{r}', 25 * neg <= 12 * pos)
            gaps.append(12 * pos - 25 * neg)
        rows.append((len(gaps), min(gaps)))
    check.check(
        'vertex table',
        rows
        == [(4, 0), (6, 0), (7, F(364, 243)), (5, 0), (5, 0), (7, F(364, 243)), (6, 0)],
    )
    _, _, pos, neg = _masses(F(4, 3), F(4, 3))
    check.check('nonzero equality case', pos > 0 and 25 * neg == 12 * pos)


def _arrival(check: Checker) -> None:
    # Integrate the normal center after taking the Rayleigh tail exactly.
    with mp.workdps(35):
        for numerator in (-8, -3, 0, 3, 8):
            xi = mp.mpf(numerator) / 4
            t = mp.sqrt(2) * xi
            below = mp.quad(
                lambda g, t=t: mp.npdf(g) * (1 - mp.exp(-((g - t) ** 2) / 2)),
                [-mp.inf, t],
            )
            split = mp.quad(
                lambda g, t=t: mp.npdf(g) * mp.exp(-((g - t) ** 2) / 2),
                [-mp.inf, t, mp.inf],
            )
            s = mp.sqrt(mp.pi) * mp.npdf(xi)
            a = mp.ncdf(t) - s * mp.ncdf(xi)
            check.check(f'both late at {xi}', abs(a - below) < mp.mpf('1e-20'))
            check.check(f'split at {xi}', abs(s - split) < mp.mpf('1e-20'))


def main() -> int:
    """Run both exact comparisons and numerical arrival diagnostics."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    limit = 8 if args.quick else 15
    _sites(check)
    _words(check, limit)
    _angles(check)
    _arrival(check)
    print('Cyclic words through length', limit, 'and angular and arrival tables')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
