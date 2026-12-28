"""Check translated series determinants, margins, and parity expansions.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16061_translated_tschakaloff_values/evidence/main.py
Exact integers, fractions, python-flint, and repository tools. Both modes
take a few seconds or less. Use --quick for three phase counts in the
determinant and word tests. The tests do not establish asymptotic orders
or linear independence.
"""

from __future__ import annotations

from collections.abc import Callable
from fractions import Fraction as Q

from flint import fmpq, fmpq_mat

from tools import Checker, evidence_parser


def integral(f: Callable[[Q], Q], left: Q, right: Q) -> Q:
    """Integrate one quadratic piece by its endpoint and midpoint values."""
    return (right - left) * (f(left) + 4 * f((left + right) / 2) + f(right)) / 6


def bounds(phases: int, a: Q, b: Q, *, joint: bool) -> tuple[Q, Q, Q]:
    """Return R+E, D, and K by integrating the row and column costs."""
    c, u = 1 + a + b, 1 - b
    zero, one = Q(0), Q(1)

    def p(x: Q) -> Q:
        return x * x / (2 * phases)

    def filtered(x: Q) -> Q:
        y = c + (phases - 1) * x
        h = phases * (phases + 1)
        w = min(x / phases, y / h)
        return w * y - h * w * w / 2

    def upper(x: Q) -> Q:
        y = a + (phases + 1) * x
        return max(p(y), p(y + b))

    r = integral(lambda x: p(1 + a) - p(a + x) + x * (1 - x), zero, one)
    r -= integral(lambda x: p(1 + a + x + phases * (u + x)), zero, b)
    t = max(zero, -(a + b / 2) / (phases + 1))
    e = integral(upper, zero, t) + integral(upper, t, one)
    e -= integral(lambda x: p(a + b) - p(a + x) + x * (1 - x), zero, b)
    q = integral(filtered, zero, c / 2) + integral(filtered, c / 2, one)
    q += integral(lambda x: p(a + x + phases * (1 - x)), zero, b)
    extra = (
        (b + u / 2) ** 3 / (6 * (phases + 1) ** 2) if joint else b**3 / (6 * phases**2)
    )
    cost = b**3 / 3 + b * u / 2 + u**3 / 24 + extra
    loss = p(1 + a) + (1 + a) / phases + phases * u * u / 2 + (1 + a) * u
    return r + e, e - q - cost, loss + u * (1 - u / 2)


def check_margins(check: Checker) -> None:
    """Check both parameter choices and the example with two three-bit words."""
    ratio = Q(4701, 2966)
    check.check('binary logarithm bound', 3**ratio.denominator < 2**ratio.numerator)
    delta = 2 * ratio / 3 - 1
    check.check(
        '110 and 101',
        delta > 0
        and 2 / delta - Q(11, 8) > 0
        and 1151 < (2 / delta - Q(11, 8)) ** 2 < 1152,
    )
    for x in range(1, 14):
        w, d, k = bounds(x * x, Q(0), 1 - Q(1, x), joint=False)
        margin = w - (1 + Q(16, 8 * x + 11)) * d
        value = 24 * x**7 * (8 * x + 11) * (x * x + 1) * margin
        coefficients = (-108, 292, -474, 572, -301, 264, 119)
        check.check(
            f'square-root range at x={x}',
            value == sum(c * x**i for i, c in enumerate(coefficients))
            and k == Q(1, 2) + Q(2, x) + Q(1, x * x)
            and d > 0,
        )
    rows = (
        (2, 6, 31, 15, 10, Q(90101527, 540000000)),
        (3, -4, 42, 27, 15, Q(878123, 12000000)),
        (4, -17, 48, 47, 23, Q(6728603, 187500000)),
        (5, -27, 53, 86, 36, Q(12204853, 720000000)),
        (6, -37, 56, 201, 67, Q(7367933, 1102500000)),
        (7, -45, 59, 4761, 241, Q(3500723, 13440000000)),
    )
    for phases, start, end, general, fixed, target in rows:
        a, b = Q(start, 100), Q(end, 100)
        w, d, k = bounds(phases, a, b, joint=True)
        margin = w - Q(8, 5) * d
        check.check(
            f'parameters at L={phases}',
            a > -1
            and 0 < b < 1
            and 0 < 1 + a + b < 2
            and phases * (1 - b) + a > 1
            and d > 0
            and margin == target
            and k < general * margin
            and (1 - b) * k < fixed * (w - ratio * d),
        )


def check_order(check: Checker, phases: int, *, sparse: bool) -> None:
    """Compare a rational determinant directly with the unique product order."""
    n = phases + 2
    b = n // 2
    theta = phases + int(sparse)
    start = theta - n
    q = fmpq(3, 2)

    def exponent(s: int) -> int:
        w, r = divmod(s, phases)
        return phases * w * (w + 1) // 2 + (w + 1) * r

    def coefficient(s: int) -> fmpq:
        r = s % phases
        if sparse and r != 1 % phases:
            return fmpq(0)
        return fmpq(2) ** s * (-1) ** r

    order = n * (exponent(theta) + theta)
    order += sum(j * (phases + n - j) - exponent(start + j) for j in range(n))
    order -= sum(exponent(theta + j + phases * (n - b + j)) for j in range(b))
    indices = [*range(n), *range(n - b, n)]
    loss = sum(
        max(exponent(start + i + phases * j) for i in range(n + b)) for j in indices
    )
    bits = max(order + loss + n + b + 1, 1)
    modulus = 1 << bits
    seed = 0
    s = 0
    while exponent(s) + s < bits:
        seed += int(coefficient(s)) * pow(2 * pow(3, -1, modulus), exponent(s), modulus)
        s += 1
    values = {-1: fmpq(seed % modulus)}
    for s in range(start + n + b + phases * n):
        values[s] = q ** (-(-s // phases)) * values[s - 1] - coefficient(s)
    for s in range(-1, start, -1):
        values[s - 1] = (values[s] + coefficient(s)) * q ** (-s // phases)
    matrix = []
    for i in range(n + b):
        row = [values[start + i + phases * j] for j in range(n)]
        row.extend(q ** exponent(start + i + phases * j) for j in range(n - b, n))
        matrix.append(row)
    det = fmpq_mat(matrix).det()
    num, den = abs(int(det.numerator)), int(det.denominator)
    actual = (num & -num).bit_length() - (den & -den).bit_length()
    check.check(
        f'order L={phases}, sparse={sparse}',
        num != 0 and actual == order,
        f'expected {order}, got {actual}',
    )


def check_word(check: Checker, phases: int, unit: str, offset: int) -> None:
    """Compare two complete periods of the series with direct branch inversion."""

    def apply(word: str, x: Q) -> Q:
        for bit in word:
            x = (3 * x + offset) / 2 if bit == '1' else x / 2
        return x

    def slope(word: str) -> Q:
        return Q(3 ** word.count('1'), 2 ** len(word))

    words = [('0', '101', '', '0011')[j % 4] for j in range(phases)]
    k = 2
    lengths = [3 - (j % phases) % 3 + k * (j // phases) for j in range(2 * phases)]
    block = ''.join(unit * n + words[j % phases] for j, n in enumerate(lengths))
    a = slope(unit)
    y = apply(unit, Q(0)) / (1 - a)
    q = a**k
    z = a ** (phases * k - sum(lengths[1 : phases + 1]))
    for word in words:
        z /= slope(word)
    value = Q(0)
    product = Q(1)
    for r, word in enumerate(words):
        product /= slope(word)
        coeff = (y - apply(word, y)) * product * a ** (-sum(lengths[: r + 1]))
        value += coeff * (1 + z / q ** (phases + r))
    x = y
    for bit in reversed(block):
        x = (2 * x - offset) / 3 if bit == '1' else 2 * x
    check.check(f'word L={phases}, U={unit}, c={offset}', x == y + value)


def main() -> int:
    """Run the parameter, order, and parity checks."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    check_margins(check)
    for phases in (1, 4, 7) if args.quick else range(1, 8):
        for sparse in (False, True):
            check_order(check, phases, sparse=sparse)
        for unit, offset in (('1', 1), ('110', -5)):
            check_word(check, phases, unit, offset)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
