"""Check the strict lifts, the integer injection and diagonal characters.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15599_fourier_extension_for_the_stationary_pair/evidence/main.py
from the repository root. Only Python and repository tools are needed.
This uses integer and rational arithmetic. Quick mode takes all words
through length seven and full mode through twelve, both in a few seconds
at most. These checks do not certify the infinite Fourier estimates.
"""

from __future__ import annotations

from fractions import Fraction as Q

from tools import Checker, evidence_parser


def forward(x: int, length: int, target: int) -> tuple[int, int, bool]:
    """Run the positive shortcut and test the inverse heights."""
    word = 0
    strict = True
    for i in range(length):
        strict &= x**5 * 27 ** (length - i) > target**5 * 32 ** (length - i)
        word += (x % 2) << i
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return x, word, strict


def words(length: int) -> list[tuple[int, int, bool, bool]]:
    """Build inverse words with numerator, power of three and strictness."""
    data = [(0, 1, True, False)]
    for i in range(1, length + 1):
        row = []
        for f, m, strict, tied in data:
            for bit in (0, 1):
                q = m * 3**bit
                row.append(
                    (
                        2 * f + bit * m,
                        q,
                        strict and q**5 < 27**i,
                        tied or (strict and q**5 == 27**i),
                    )
                )
        data = row
    return data


def lifts(checker: Checker, limit: int) -> None:
    """Lift every inverse word to an admissible positive target."""
    ok = True
    count = ties = 0
    for length in range(limit + 1):
        d = 2**length
        for w, (f, m, strict, tied) in enumerate(words(length)):
            target = (1 << 128) * m + (f * pow(d, -1, m)) % m
            x, rem = divmod(d * target - f, m)
            ok &= (
                x > 0 and rem == 0 and forward(x, length, target) == (target, w, strict)
            )
            if tied:
                ties += 1
                ok &= not strict
            count += 1
    checker.check(
        'full lift and forward parities', ok and count == 2 ** (limit + 1) - 1
    )
    checker.check('exact equality fails', ties == (14 if limit == 7 else 643))


def overlaps(checker: Checker, limit: int) -> None:
    """At one cut and address all real translates share an integer lift."""
    checker.check('real support below ten', 32 * 30**5 > 27 * 31**5)
    ok = True
    pairs = largest = 0
    for length in range(limit + 1):
        d = 2**length
        fibers = {}
        for w, (f, m, _, _) in enumerate(words(length)):
            if not 3 * length <= 5 * w.bit_count() < 3 * (length + 1):
                continue
            for r in range(f // d, (f + 10 * m) // d + 1):
                z = (f * pow(d, -1, m) - r) % m + 2 * m
                x, rem = divmod(d * (z + r) - f, m)
                ok &= x > 0 and rem == 0 and -d <= m * x - d * z <= 10 * m
                ok &= forward(x, length, z + r)[:2] == (z + r, w)
                seen = fibers.setdefault((m, z), set())
                ok &= x not in seen
                seen.add(x)
                largest = max(largest, len(seen))
                pairs += 1
    checker.check('common lift, range and injection', ok)
    checker.check(
        'interval multiplicity',
        largest == 11 and pairs == (361 if limit == 7 else 6500),
    )


def trit(x: Q) -> Q:
    """Return the rational represented by the negative ternary powers."""
    d = x.denominator
    power = 1
    while d % 3 == 0:
        d //= 3
        power *= 3
    return Q((x.numerator * pow(d, -1, power)) % power, power)


def periods(checker: Checker, depth: int) -> None:
    """Compare the quotient phase with the modulated unit-period phase."""
    for period in (1, 2, 3, 5, 9):
        indices = set()
        ok = True
        for k in range(3**depth):
            xi = Q(k, 3**depth)
            for n in range(-period, period):
                t = xi + Q(n, period)
                j, a = divmod(n, period)
                shift = Q(a, period)
                indices.add((t, xi))
                ok &= (period * t - trit(period * xi)).denominator == 1
                ok &= (trit(t) == xi) == (shift.denominator % 3 != 0)
                for y, v in ((Q(0), Q(0)), (Q(97, 8), Q(7, 2)), (Q(43, 16), Q(-8, 5))):
                    r = y // 1
                    direct = t * y - trit(xi * v)
                    lifted = (j + xi) * (y - r) - trit(xi * (v - r)) + shift * y
                    ok &= (direct - lifted).denominator == 1
        checker.check(
            f'period {period} phases and cosets',
            ok and len(indices) == 2 * period * 3**depth,
        )
        checker.check(
            f'period {period} characters at real zero',
            sum(t == 0 for t, _ in indices) == (period if period in (3, 9) else 1),
        )


def main() -> int:
    """Run finite checks for Sections 1, 3 and 5."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    limit = 7 if args.quick else 12
    lifts(checker, limit)
    overlaps(checker, limit)
    periods(checker, 2 if args.quick else 4)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
