"""Check the normalized sums, errors, cycle extrema, and rational certificates.

From the repository root run
nice -n 19 uv run --no-sync python wiki/theory/g0_cycles/L16027_extremal_heights_of_mechanical_words/evidence/main.py
Allow about ten seconds for the full run. It checks six base pairs
to K=48, every binary word with a one to A=13, and repeated traversals
through K=10,000,062,254. With --quick the limits are 12, 8, and 1,000,160.
Use exact integers and rationals, 256-bit Arb enclosures, and the repository
helpers. The proof supplies uniformity beyond these examples.
"""

from __future__ import annotations

from fractions import Fraction
from math import gcd

from flint import arb, ctx, fmpq, fmpz

from tools import Checker, evidence_parser


def logs(x: int) -> tuple[Fraction, Fraction]:
    """Bound ln(x) by integrating a geometric series."""
    t = Fraction(x - 1, x + 1)
    lower = 2 * sum(t**i / i for i in range(1, 65, 2))
    return lower, lower + 2 * t**65 / (65 * (1 - t**2))


def certificates(check: Checker) -> None:
    """Verify the rational comparisons of Sections 5 and 6."""
    l2, u2 = logs(2)
    l3, u3 = logs(3)
    low = Fraction('1.584962500721156')
    high = Fraction('1.584962500721157')
    mu = Fraction('0.721347521')
    check.check(
        'logarithm enclosures and the rational-slope obstruction',
        low < l3 / u2 < u3 / l2 < high
        and Fraction('.6931471805') < l2 < u2 < Fraction('.7')
        and 1 / (2 * Fraction('.6931471805')) < mu
        and 3 * u2 / 4 < 3 / (8 * u2),
    )
    rows = (
        (1054, 665, 10**6, '.743', '.72385'),
        (50508, 31867, 10**10, '.495', '.72139'),
    )
    for p, q, k, c, bound in rows:
        gap = q * max(abs(q * low - p), abs(q * high - p))
        check.check(
            f'K >= {k}, q={q}, c < {c}, Q^- < {bound}',
            gcd(p, q) == 1
            and gap + q * q * high / k < Fraction(c) < 1
            and mu + Fraction(1, q) + Fraction(3 * q, 2 * k) < Fraction(bound),
        )


def numerators(alpha: fmpq, beta: fmpq, k: int, a: int) -> tuple[fmpq, fmpq]:
    """Accumulate the two word sums by Horner's rule."""
    lower = upper = fmpq(0)
    for j in range(k):
        lower = lower * beta + alpha ** (j * a // k)
        upper = upper * beta + alpha ** -(-j * a // k)
    return lower, upper


def grid(limit: int) -> tuple[int, int]:
    """Test the two means and both discrepancy estimates."""
    pairs = ((2, 3), (2, 5), (fmpq(3, 2), fmpq(7, 3)), (2, fmpq(1, 3)), (4, 2), (2, 1))
    types = tests = 0
    for base, multiplier in pairs:
        alpha, beta = fmpq(base), fmpq(multiplier)
        x, y = arb(alpha), arb(beta)
        slope = y.log() / x.log()
        for k in range(1, limit + 1):
            center = 0
            while alpha ** (center + 1) <= beta**k:
                center += 1
            while alpha**center > beta**k:
                center -= 1
            for a in range(center - 1, center + 3):
                d = alpha**a - beta**k
                if not d:
                    continue
                types += 1
                lower, upper = numerators(alpha, beta, k, a)
                scale = abs(x ** fmpq(a, k) - y) / arb(abs(d))
                left, right = arb(lower) * scale, arb(upper) * scale
                if a % k == 0:
                    gap = abs(alpha ** (a // k) - beta)
                    if lower != upper or lower * gap != abs(d):
                        raise ArithmeticError((alpha, beta, k, a, 'equality'))
                elif not (1 / x < left < 1 < right < x):
                    raise ArithmeticError((alpha, beta, k, a, 'strict bounds'))
                delta = a - k * slope
                weights = [x ** (j * delta / k) for j in range(k)]
                total = sum(weights, arb(0))
                largest = weights[-1] if d > 0 else weights[0]
                if not largest / total < x ** abs(delta) / k:
                    raise ArithmeticError((alpha, beta, k, a, 'weight ratio'))
                for sign, value, width in ((-1, left, 1 - 1 / x), (1, right, x - 1)):
                    numerator = sum(
                        w * x ** fmpq(sign * ((-sign * j * a) % k), k)
                        for j, w in enumerate(weights)
                    )
                    diff = value - numerator / total
                    if not (diff.contains(0) and diff.rad() < arb(2) ** -150):
                        raise ArithmeticError((alpha, beta, k, a, sign, 'mean'))
                    error = abs(value - width / x.log())
                    for q in range(1, 14):
                        # Include shifts spanning more than a whole period.
                        near = {a * q // k, -(-a * q // k)}
                        if q == 2:
                            near.update((-3, 3))
                        for p in sorted(near):
                            if gcd(p, q) != 1:
                                continue
                            count = max(1, (q * abs(a * q - p * k) + k - 1) // k)
                            if count > 2 and not (
                                q * abs(q * slope - p) > 1 or q * q * abs(delta) > k
                            ):
                                raise ArithmeticError((k, a, p, q, 'count'))
                            tail = q * largest / (2 * total)
                            if not error < 2 * width * (arb(count) / q + tail):
                                raise ArithmeticError((alpha, beta, k, a, p, q, sign))
                            tests += 1
    return types, tests


def cycles(limit: int) -> tuple[int, int]:
    """Realize every parity word by actual rational steps on one denominator."""
    words = 0
    extrema = {}
    attained = set()
    for a in range(1, limit + 1):
        for word in range(1, 1 << a):
            k = word.bit_count()
            d = 2**a - 3**k
            start = 0
            for j in range(a):
                if word >> j & 1:
                    start = 3 * start + (1 << j)
            x = start
            low, high = start, 0
            for j in range(a):
                if x <= 0 or (x & 1) != (word >> j & 1):
                    raise ArithmeticError((a, word, j, 'site'))
                low = min(low, x)
                if x & 1:
                    high = max(high, x)
                    x = (3 * x + d) // 2
                else:
                    x //= 2
            if x != start:
                raise ArithmeticError((a, word, 'closure'))
            if (a, k) not in extrema:
                extrema[a, k] = numerators(fmpq(2), fmpq(3), k, a)
            lower, upper = extrema[a, k]
            if low > lower or high < upper:
                raise ArithmeticError((a, word, 'odd extrema'))
            if low == lower and high == upper:
                attained.add((a, k))
            words += 1
    return words, len(attained)


def traversal(
    k: int, a: int, copies: int, threshold: int, bound: str, sign: int
) -> bool:
    """Follow one exact lower mechanical lap and certify a repeated traversal."""
    count = copies * k
    lam = arb(3).log() / arb(2).log()
    delta = copies * (a - k * lam)
    d = (fmpz(1) << a) - fmpz(3) ** k
    if not (count >= threshold and sign * d > 0 and 0 < sign * delta < lam):
        return False

    lower = upper = fmpz(0)
    for j in range(k):
        power, residue = divmod(j * a, k)
        lower = 3 * lower + (fmpz(1) << power)
        upper = 3 * upper + (fmpz(1) << (power + int(residue != 0)))
    x, high = lower, lower
    for j in range(k):
        if x < lower or not x & 1:
            return False
        high = max(high, x)
        gap = (j + 1) * a // k - j * a // k
        x, residual = divmod(3 * x + d, 1 << gap)
        if residual:
            return False
    scale = abs(arb(2) ** fmpq(a, k) - 3) / arb(abs(d))
    low_ratio, high_ratio = arb(lower) * scale, arb(high) * scale
    q = 665 if threshold == 10**6 else 31867
    error = arb(1) / q + arb(3 * q) / (2 * count)
    mu = 1 / (2 * arb(2).log())
    return bool(
        x == lower
        and high == upper
        and low_ratio < arb(bound)
        and abs(low_ratio - mu) < error
        and abs(high_ratio - 2 * mu) < 2 * error
    )


def main() -> int:
    """Run the certificates, word checks, and cycle tests."""
    args = evidence_parser(__doc__).parse_args()
    ctx.prec = 256
    check = Checker()
    certificates(check)
    limit = 12 if args.quick else 48
    types, tests = grid(limit)
    check.check(
        f'{types} normalized types, {tests} signed approximation tests',
        types == 23 * limit - limit // 2 and tests == (7838 if args.quick else 37012),
    )
    for k in range(1, 2 * limit, 2):
        lower, _ = numerators(fmpq(4), fmpq(2), k, (k + 1) // 2)
        if lower != (3 * k + 1) * fmpq(2) ** (k - 3):
            raise ArithmeticError((k, 'rational slope'))
    length = 8 if args.quick else 13
    words, cells = cycles(length)
    check.check(
        f'{words} traversals on {cells} cells',
        words == (1 << (length + 1)) - 2 - length
        and cells == length * (length + 1) // 2,
    )
    examples = (
        (971, 1539, 1030, 10**6, '.72385', 1),
        (665, 1054, 1504, 10**6, '.72385', -1),
        (79335, 125743, 126048, 10**10, '.72139', 1),
        (111202, 176251, 89927, 10**10, '.72139', -1),
    )
    for k, a, copies, threshold, bound, sign in (
        examples[:2] if args.quick else examples
    ):
        check.check(
            f'{copies} copies of ({k},{a}), K={k * copies}',
            traversal(k, a, copies, threshold, bound, sign),
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
