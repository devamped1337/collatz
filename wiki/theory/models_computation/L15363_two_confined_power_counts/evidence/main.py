"""Check the five folded norms, interval exponents and finite codes of L15363.

Run uv run --no-sync python wiki/theory/models_computation/L15363_two_confined_power_counts/evidence/main.py
from the repository root. Both modes take a few seconds, using tools,
gmpy2 integers and exact fractions. The Mahler rates are inputs. These
checks do not establish separation or the asymptotic counts.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import ceil, comb

from gmpy2 import iroot, mpz

from tools import Checker, evidence_parser, log2_enclosure, t_step

Q = 10**15
P0 = Fraction(40, 13)
P1 = Fraction(20, 7)
WEIGHTS = tuple(Fraction(j, 130) for j in (35, 33, 32, 30))
RATES = (4397615654, 4628789488, 4582248899, 4560251947, 4518939781)


def coefficients(power: Fraction) -> dict[int, int]:
    """Round up the absolute Fourier weights in units of 1/Q."""
    # Subtract the last sine moment from each of the earlier moments.
    last = Fraction(comb(640, 320), 4**320)
    term = Fraction(1)
    integral = Fraction(0)
    for j in range(320):
        integral += term * (Fraction(comb(2 * j, j), 4**j) - last)
        term *= (j - power / 2) / (j + 1)

    # The constant and the two-sided tail are rounded separately.
    scaled = Q * integral
    weights = {}
    for j in range(97):
        weights[j] = weights[-j] = ceil(abs(scaled))
        scaled *= (power - 2 * j) / (power + 2 * j + 2)
    weights[0] += ceil(abs(scaled) * (194 + power) / power)
    return weights


def lifts(b: int, weights: dict[int, int], vector: list[int], w: int) -> list[int]:
    """Compute each scaled lift sum before taking its norm."""
    modulus = b**3
    digits = range(-96 + (w + 96) % b, 97, b)
    return [
        sum(weights[j] * vector[((17 - b) * ((z - j) // b)) % modulus] for j in digits)
        for z in range(w, b * modulus, modulus)
    ]


def check_operator(checker: Checker, index: int, order: Fraction) -> None:
    """Find a positive vector and test every row by clearing integer powers."""
    b = 9 if index == 0 else 8
    weights = coefficients(P0 if index == 0 else P1)
    num, den = order.as_integer_ratio()
    vector = [Q] * b**3

    # Seven iterations only choose a witness. No rounding from this stage
    # enters the comparison of the exact operator with the proposed rate.
    for _ in range(7):
        norms = []
        for w in range(b**3):
            row = lifts(b, weights, vector, w)
            total = sum(iroot(mpz(s) ** num, den)[0] for s in row)
            norms.append(int(iroot(total**den, num)[0]))
        vector = [1 + Q * value // norms[0] for value in norms]

    # For H = Q L_i V(w), bound each Q (S / H)^k from above by an integer.
    scale = mpz(Q) ** den
    spare = Q
    for w, value in enumerate(vector):
        bound = mpz(Q // 10**10 * RATES[index] * value) ** num
        total = 0
        for s in lifts(b, weights, vector, w):
            target = scale * mpz(s) ** num
            upper = iroot(target // bound, den)[0] + 1
            if upper**den * bound <= target:
                raise ArithmeticError(f'invalid power bound at L{index}, row {w}')
            total += int(upper)
        spare = min(spare, Q - total)
    checker.check(
        f'operator {index}, all {b**3} rows, minimum spare units {spare}',
        min(vector) > 0 and spare > 0,
    )


def log_upper(x: Fraction) -> Fraction:
    """Enclose log2 of a positive ratio from above."""
    return log2_enclosure(x.numerator, 64)[1] - log2_enclosure(x.denominator, 64)[0]


def check_exponents(checker: Checker) -> None:
    """Evaluate both exponents with positive fixed buffers."""
    alpha = log_upper(Fraction(3))
    left = log_upper(Fraction(267490555, 10**8))
    right = log_upper(Fraction(2572222258, 10**9))
    gamma = (left + 5 * alpha * right / 21) / 4
    exponent = Fraction(483463, 10**6)
    checker.check(
        'Mahler exponent with buffer',
        gamma < Fraction(483462950, 10**9) and gamma + Fraction(1, 10**8) < exponent,
    )
    checker.check('Mahler deadline', 1 + 5 * alpha / 21 < Fraction(7, 5))
    checker.check('box dimension', exponent / (1 + exponent) < Fraction(325902, 10**6))

    lam = Fraction(105664167, 10**8)
    u = 35 / (27 * lam)
    v = [lam**i / (lam + lam**2 + lam**3) for i in range(4)]
    d = 2 * u + sum(v)
    checker.check(
        'taper and separation margins',
        2 * alpha / 3 < lam
        and lam - 1 < Fraction(8, 35)
        and sum(v) > max(Fraction(129, 100), (lam - 1) * u)
        and all(lam * sum(v[:i]) + sum(v[i + 1 :]) == 1 for i in range(4)),
    )
    checker.check('triple deadline', 1 < d / (d - 1) < Fraction(7, 5))
    checker.check('Holder weights', 2 / P0 + 1 / P1 == sum(WEIGHTS) == 1)
    middle, *terminal = [log_upper(Fraction(r, 10**10)) for r in RATES]
    gain = 2 * u * middle / P0 + sum(
        length * rate / P1 for length, rate in zip(v, terminal, strict=True)
    )
    beta = (d + (1 - Fraction(1, 10**6)) * gain) / (3 * (d - 1))
    checker.check(
        'binary exponent with buffer and varying offset comparison',
        beta < Fraction(277801, 10**6) < 1 / (2 * alpha),
    )


def residue(word: tuple[int, ...], p: int, q: int, factor: int) -> int:
    """Return the start residue predicted by the word."""
    n = len(word)
    value = sum(p ** (n - 1 - i) * q**i * bit for i, bit in enumerate(word))
    return factor * pow(p, -n, q**n) * value % q**n


def check_mahler(checker: Checker) -> None:
    """Compare backward admissibility to exact forward intervals."""
    n = 12
    predicted = set()
    for word in product((0, 1), repeat=n):
        y = Fraction(0)
        for bit in reversed(word):
            y = 2 * (bit + y) / 3
            if y >= 1:
                break
        else:
            predicted.add(residue(word, 3, 2, -1))

    actual = set()
    for start in range(17, 17 + 2**n):
        # Scale [start, start + 1/2) by two. Each subsequent left endpoint
        # before clipping is integral or half-integral in unscaled units.
        lo, hi, scale = 2 * start, 2 * start + 1, 2
        for _ in range(n):
            scale *= 2
            lo = ((3 * lo + scale - 1) // scale) * scale
            hi = min(3 * hi, lo + scale // 2)
            if lo >= hi:
                break
        else:
            actual.add(start % 2**n)
    checker.check('strict Mahler floors through date 12', predicted == actual)


def shortcut_word(x: int, c: int, n: int) -> tuple[int, ...] | None:
    """Read n triples and require the odd boundary at the end."""
    bits = []
    for _ in range(n):
        y = t_step(x, b=c)
        z = t_step(y, b=c)
        if (x % 2, y % 2, z % 2) not in ((1, 0, 1), (1, 1, 0)):
            return None
        bits.append(y % 2)
        x = t_step(z, b=c)
    return tuple(bits) if x % 2 else None


def check_triples(checker: Checker) -> None:
    """Recover the words by shortcut steps on a translated complete period."""
    checker.check('101 at one fails the endpoint test', shortcut_word(1, 1, 1) is None)
    n = 4
    for c in (-1, 1, 3, 7):
        predicted = {residue(word, 9, 8, c): word for word in product((0, 1), repeat=n)}
        actual = {}
        for start in range(32, 32 + 8**n):
            word = shortcut_word(2 * start - 7 * c, c, n)
            if word is not None:
                actual[start % 8**n] = word
        checker.check(
            f'four triples with odd endpoint at c = {c}',
            len(predicted) == 2**n and predicted == actual,
        )

    # Varying the offset can place many words in one short interval.
    h, n, j = 12, 16, 10
    c = 9**j
    starts = set()
    for prefix in product((0, 1), repeat=j):
        value = 0
        for i, bit in enumerate(prefix):
            value = 9 * value + 8**i * bit
        x = 2 * (8**n + value) - 7 * c
        if shortcut_word(x, c, n) == prefix + (0,) * (n - j):
            starts.add(x)
    checker.check(
        'varying offset example at h = 12',
        len(starts) == 2**j and min(starts) > 0 and max(starts) - min(starts) < 8**h,
    )


def main() -> int:
    """Run the same complete checks in both modes."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    check_mahler(checker)
    check_triples(checker)
    check_exponents(checker)
    check_operator(checker, 0, Fraction(35, 8))
    for index, weight in enumerate(WEIGHTS, start=1):
        check_operator(checker, index, 1 / weight)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
