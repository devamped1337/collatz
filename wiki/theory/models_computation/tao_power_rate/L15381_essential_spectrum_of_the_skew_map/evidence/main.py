"""Check the radius margins and finite operator identities of L15381.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15381_essential_spectrum_of_the_skew_map/evidence/main.py
from the repository root. Both modes use exact arithmetic with tools,
fractions and python-flint. Allow a few seconds for both multipliers,
paired chains of up to three rises and compressions through depth two.
Finite tests do not determine the spectrum on any infinite space.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from math import isqrt

from flint import fmpz_mat

from tools import Checker, evidence_parser, syr_step, v2


def check_radii(checker: Checker, a: int) -> None:
    """Enclose all ratios on the half-moment strip and at the first moment."""
    two = Fraction(129, 128)
    prime = Fraction(64, 63)
    root2 = Fraction(isqrt(2 * 10**6), 1000)
    root = Fraction(isqrt(a * 10**6), 1000)
    unit = Fraction(1, 1000)
    checker.check(
        f'root bounds A={a}',
        two**128 > 2
        and prime**128 > a
        and root2**2 < 2 < (root2 + unit) ** 2
        and root**2 < a < (root + unit) ** 2,
    )

    # Bound x=2^(1+sigma+delta) and the numerator A^(sigma+delta).
    xmin = 2 * root2 / two
    xmax = 2 * (root2 + unit) * two
    lower = root / prime / (xmax - 1)
    upper = (root + unit) * prime / (xmin - 1)
    binary = prime / (xmin - 1)
    stable = prime / a / (2 / two - 1)
    checker.check(
        f'half moment A={a}',
        xmin > 1
        and max(binary, stable) < lower <= upper
        and (upper < 1 if a == 3 else lower > 1),
    )
    checker.check(
        f'first moment A={a}',
        max(1 / (2 * root2 - 1), Fraction(1, a)) < Fraction(a, 3),
    )
    # J/r_minus = (x+1)/(sqrt(2)*x-1).
    checker.check(f'annulus overlap A={a}', (root2 + unit - 1) * max(xmax, 4) < 2)


def check_inverse(checker: Checker, a: int, c: int) -> None:
    """Check the conjugate branch phases with a nonconstant binary test."""
    # At Im p=pi/(2 ln 2), after removing a common phase, the forward
    # phase is (-i)^g. Record the inverse phase in quarter turns.
    turns = ((1, 0), (0, 1), (-1, 0), (0, -1))
    q = {}
    for y in range(1, 2**13, 2):
        g = v2(a * y + c)
        if g <= 8:
            tail = ((a * y + c) >> g) % 32
            q[y] = (g, turns[g % 4], tail - 12)

    # For delta=1/2 the product of the two magnitudes is 3/4^g.
    # Scale by 4^8. The two tails contribute 1 and -3/5, respectively.
    # The second retains the wrong phase (-1)^g as a control.
    for x in range(1, 32, 2):
        real = x - 12
        imag = 0
        plain = Fraction(-3 * (x - 12), 5)
        for g in range(1, 9):
            y = ((x << g) - c) * pow(a, -1, 2**13) % 2**13
            h, (u, v), value = q[y]
            if h != g:
                raise ArithmeticError((a, c, x, y, g))
            r, s = turns[-g % 4]
            weight = 3 * 4 ** (8 - g) * value
            real += weight * (r * u - s * v)
            imag += weight * (s * u + r * v)
            plain += weight * (r * u + s * v)
        if real != 4**8 * (x - 12) or imag or 5 * plain != -3 * real:
            raise ArithmeticError((a, c, x, real, imag))
    checker.check(f'right inverse A={a} c={c}', len(q) == 2**12 - 2**4)


def check_chains(checker: Checker, a: int, c: int, k: int) -> None:
    """Construct two disjoint rising chains and cancel their final output."""
    gap = k + 2
    modulus = 2 ** (k + gap + 1)
    start = 1
    for g in [gap, *([1] * k)]:
        start = ((start << g) - c) * pow(a, -1, modulus) % modulus
    start += modulus
    first = [start]
    for _ in range(k):
        first.append((a * first[-1] + c) // 2)
    y, last = syr_step(first[-1], m=a, b=c)

    # Preserve k inverse steps by lifting the final numerator modulo A^(k+1).
    other = gap + (a - 1) * a**k
    second = []
    x = y
    for g in [other, *([1] * k)]:
        x, rem = divmod((x << g) - c, a)
        if rem or x <= 0 or x % 2 == 0:
            raise ArithmeticError((a, c, k, x))
        second.append(x)
    second.reverse()

    # Twice the residual at t=0, lambda=1/2 on the difference of chains.
    residual = Counter()
    shift = Fraction(max(c, 0), a - 2)
    for sign, chain, end in ((1, first, gap), (-1, second, other)):
        for i, x in enumerate(chain):
            z, g = syr_step(x, m=a, b=c)
            if (z, g) != ((chain[i + 1], 1) if i < k else (y, end)):
                raise ArithmeticError((a, c, x, g))
            if 2 * (z + shift) > a * (x + shift):
                raise ArithmeticError((a, c, x, z))
            residual[z] += sign * 2 ** (i + 1)
            residual[x] -= sign * 2**i

    checker.check(
        f'atomic chains A={a} c={c} k={k}',
        last == gap
        and first + second == sorted(set(first + second))
        and residual == Counter({first[0]: -1, second[0]: 1}),
    )


def check_compression(checker: Checker, k: int, p: int) -> None:
    """Sum the infinite gap tail exactly in the two finite precision matrices."""
    binary = 2**k
    ternary = 3**k
    size = binary * ternary
    period = 2 * 3 ** (k - 1)
    s = 1 + p
    denom = 2 ** (s * k) * (2 ** (s * period) - 1)
    coupled = fmpz_mat(size, size)
    scalar = fmpz_mat(ternary, ternary)
    for g in range(1, k + period + 1):
        # Beyond k the binary pullback is constant and the ternary
        # branch is periodic. Sum one geometric series per remaining gap.
        if g <= k:
            weight = 3**p * (denom >> (s * g))
        else:
            weight = 3**p << (s * (k + period - g))
        for z in range(ternary):
            target = (3 * z + 1) * pow(2, -g, ternary) % ternary
            scalar[z, target] += 3 * weight
            for i in range(binary):
                tail = 2 * i + 1
                head = ((tail << g) - 1) * pow(3, -1, 2 * binary) % (2 * binary)
                row = i * ternary + target
                column = (head // 2) * ternary + z
                coupled[row, column] += weight

    # Binary inputs 3 mod 4 force gap one, hence a final trit of two.
    for i in range(binary):
        joint = Counter()
        for j in range(1, binary, 2):
            for target in range(ternary):
                joint[target % 3] += int(coupled[i * ternary + target, j * ternary])
        if joint != Counter({2: 3**p * (denom >> s)}):
            raise ArithmeticError((k, p, i, joint))

    # In residue coordinates binary pullback lowers precision and
    # ternary push sends sibling differences to zero at the top cut.
    mass, rem = divmod(denom * 3**p, 2**s - 1)
    checker.check(
        f'shells k={k} p={p}',
        all(
            coupled[i, j] == coupled[i + size // 2, j]
            for i in range(size // 2)
            for j in range(size)
        )
        and all(
            coupled[i, j] == coupled[i, j - j % ternary + j % (ternary // 3)]
            for i in range(size)
            for j in range(size)
        ),
    )
    checker.check(
        f'characteristic polynomials k={k} p={p}',
        not rem
        and coupled.charpoly().coeffs() == [0] * (size - 1) + [-mass, 1]
        and scalar.charpoly().coeffs() == [0] * (ternary - 1) + [-3 * mass, 1],
    )


def main() -> int:
    """Check all cases in either mode."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for a in (3, 5):
        check_radii(checker, a)
        for c in (2 - a, 1, a):
            check_inverse(checker, a, c)
            for k in range(1, 4):
                check_chains(checker, a, c, k)
    for k in (1, 2):
        for p in (0, 2):
            check_compression(checker, k, p)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
