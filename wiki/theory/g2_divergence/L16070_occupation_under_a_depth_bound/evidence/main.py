"""Check depth-restricted counts, reciprocal bounds, and the two dip thresholds.

At the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16070_occupation_under_a_depth_bound/evidence/main.py
Both modes use the repository tools and exact integers and fractions.
Allow a few seconds. No escaping orbit or extra cycle is tested.
"""

from __future__ import annotations

from fractions import Fraction as Q

from tools import Checker, evidence_parser


def series(u: Q) -> tuple[Q, Q]:
    """Bound the natural logarithm on the interval from one to two."""
    w = (u - 1) / (u + 1)
    p = 48
    lower = sum(2 * w ** (2 * i + 1) / (2 * i + 1) for i in range(p))
    return lower, lower + 2 * w ** (2 * p + 1) / ((2 * p + 1) * (1 - w * w))


def log_bounds(x: Q) -> tuple[Q, Q]:
    """Remove powers of two before applying the series."""
    k = 0
    while x > 2:
        k += 1
        x /= 2
    lo, hi = series(x)
    a, b = series(Q(2))
    return lo + k * a, hi + k * b


def exponents(check: Checker) -> None:
    """Check the pressure inequalities and the occupation constants."""
    rows = [
        (2, '80.471', '20.438676177', '0.359194', 2160),
        (3, '6.212', '5.246264294', '0.728755', 53),
        (4, '3.291', '3.810391605', '0.845671', 24),
        (5, '2.489', '3.307329389', '0.895637', 17),
    ]
    for depth, weight, radius, exponent, bound in rows:
        y, r, b = Q(weight), Q(radius), Q(exponent)
        total = sum(y**i / r ** (i + 1) for i in range(depth + 1))
        c = max(Q(1), ((1 + y) / r) ** depth)
        upper = (
            log_bounds(r)[1] / log_bounds(Q(2))[0]
            - log_bounds(y)[0] / log_bounds(Q(3))[1]
        )
        delta, power = (Q(2, 15), Q(5, 14)) if depth == 2 else (Q(1, 4), Q(18, 25))
        check.check(f'depth {depth} weight sum and exponent', total < 1 and upper < b)
        check.check(
            f'depth {depth} geometric series',
            b > power and Q(2, 3) ** power.numerator < (1 - delta) ** power.denominator,
        )
        check.check(f'depth {depth} constant', 4 * c**2 * y < (bound * delta) ** 2)


def counts(depth: int, limit: int) -> list[list[int]]:
    """Count by initial run followed by the first zero, allowing a final run."""
    rows = []
    for m in range(limit + 1):
        row = [0] * (m + 1)
        if m <= depth:
            row[m] = 1
        for i in range(min(m, depth + 1)):
            for k, value in enumerate(rows[m - i - 1]):
                row[k + i] += value
        rows.append(row)
    return rows


def eligible(m: int, k: int, d: int, lam: Q) -> bool:
    """Clear the denominators in the necessary test (1)."""
    return 2 ** (m + k) * lam.denominator <= lam.numerator * (
        6**k + 2**d * (3**k - 2**k)
    )


def direct(check: Checker, limit: int) -> None:
    """Compare integer trajectories with the word counts and the cutoff test."""
    for depth in range(2, 6):
        table = counts(depth, limit)
        for m in range(1, limit + 1):
            row = [0] * (m + 1)
            words = set()
            for x in range(1, 2**m + 1):
                y = x
                word = 0
                run = longest = 0
                for _ in range(m):
                    bit = y % 2
                    word = 2 * word + bit
                    run = run + 1 if bit else 0
                    longest = max(longest, run)
                    y = (3 * y + 1) // 2 if bit else y // 2
                words.add(word)
                k = word.bit_count()
                if longest <= depth:
                    row[k] += 1
                if depth != 2:
                    continue
                for d in range(min(4, m)):
                    start = 2 ** (m - d)
                    for n, end in ((x, y), (x + 2**m, y + 3**k)):
                        v = max(start, n)
                        if v >= 2 * start:
                            continue
                        for lam in (Q(3, 2), Q(19, 16), Q(17, 12)):
                            if (
                                v * lam.denominator <= end * lam.numerator
                                and not eligible(m, k, d, lam)
                            ):
                                raise ArithmeticError((n, m, k, d, lam, end))
            if len(words) != 2**m or table[m] != row:
                raise ArithmeticError((depth, m, len(words), row))
    check.check(
        f'parity counts and cutoff test through length {limit}', len(words) == 2**limit
    )


def mass(check: Checker) -> None:
    """Compute the minimum of the four counts on every required interval."""
    table = counts(2, 162)
    tail = Q(1, 2**89)
    check.check('series tail', Q(144 * 8, 2**100) / (1 - Q(1, 2**5)) < tail)
    rows = [
        (68, Q(19, 16), 2776654, Q('1.05e-13'), Q('5.1e-14')),
        (71, Q(17, 12), 13834990, Q('2.8e-14'), Q('1.35e-14')),
    ]
    for floor, lam, first, bound, margin in rows:
        total = tail
        for j in range(floor, 160):
            choices = []
            for d in range(4):
                terms = table[j + d]
                hits = sum(
                    v for k, v in enumerate(terms) if v and eligible(j + d, k, d, lam)
                )
                choices.append((1 if d else 2) * hits)
            if j == floor:
                check.check(f'first interval at {floor}', min(choices) == first)
            total += Q(min(choices), 2 ** (j + 1))
        upper = total * lam / (lam - 1)
        print('floor, upper bound on reciprocal sum', floor, upper)
        check.check(f'reciprocal sum at {floor}', upper < bound)
        check.check(
            f'binary margin at {floor}', bound < margin * 3 * log_bounds(Q(2))[0]
        )


def dips(check: Checker) -> None:
    """Verify the separating integer bases on both sides of log base two of three."""
    lo, hi = log_bounds(Q(3))
    a2, b2 = log_bounds(Q(2))
    rows = [
        (68, 9767196315401, 6162414764360, 8573543875303, 5409303924479, Q('5.1e-14')),
        (
            71,
            83130157078217,
            52449289519716,
            184601054347138,
            116470297728271,
            Q('1.35e-14'),
        ),
    ]
    for floor, a, b, c, d, margin in rows:
        check.check(f'determinant at {floor}', c * b - a * d == 1)
        check.check(
            f'signed errors at {floor}', a < b * lo / b2 and c - d * hi / a2 > margin
        )
        print('floor, total and odd departures', floor, a + c, b + d)


def main() -> int:
    """Run the complete certificates and the selected finite trajectory checks."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    exponents(check)
    direct(check, 7 if args.quick else 12)
    mass(check)
    dips(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
