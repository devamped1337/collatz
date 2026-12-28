"""Check the two-row identities, source tails and numerical bounds.

Use uv run --no-sync python and this file from the repository root.
Allow a few seconds for the exact integer and rational calculations.
Add --quick for smaller depths. No check tests an escape, an additional
cycle, the asymptotic estimates or convergence of the optima.
"""

from fractions import Fraction
from math import comb, factorial

from tools import Checker, evidence_parser


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def d(x):
    return Fraction(3 * x, 3 * x + 1) if x % 2 else 1


def period(j):
    """Compute k_j from the integer endpoint law on a full period."""
    counts = [0] * 3**j
    for x in range(1, (len(counts) << j) + 1):
        y = x
        for _ in range(j):
            y = step(y)
        counts[y % len(counts)] += 1
    return [Fraction(count, 1 << j) for count in counts]


def rows(n, escape, check):
    q = 3**n
    size = 3 * q
    level = n // 2
    cutoff = 3**level
    periods = [period(j) for j in range(level + 2)]

    def k(j, x):
        return periods[j][x % 3**j]

    def rho(x):
        return 0 if escape else 1 - d(x)

    def mass(x):
        j = 0
        while 3**j < x:
            j += 1
        return k(j, x) / x

    # Accumulate G on the short box, including every incoming edge.
    signed = {y: (rho(y) - 1) * mass(y) for y in range(1, cutoff + 1)}
    for x in range(1, 2 * cutoff + 1):
        y = step(x)
        if y <= cutoff:
            signed[y] += d(x) * mass(x)

    label = f'n={n}, escape={escape}'
    for feasible in (False, True):
        if feasible:
            u = {
                x: Fraction((-1) ** x * size + 1, q * size**2)
                for x in range(1, size + 1)
            }
            z = Fraction(1, q)
        else:
            u = {
                x: Fraction((-1) ** x * (x + 2), size * x**2)
                for x in range(1, size + 1)
            }
            z = Fraction(1, 7)
        lower = {i: u[i] + u[i + q] + u[i + 2 * q] for i in range(1, q + 1)}
        residual = {}
        for i in lower:
            even = (i * pow(2, -1, q) - 1) % q + 1
            odd = ((3 * i + 1) * pow(2, -1, size) - 1) % size + 1
            residual[i] = (
                (1 - rho(i)) * lower[i] - lower[even] / 2 - 3 * u[odd] / 2 + z / q
            )
        if feasible:
            error = Fraction(n**2, size)
            check.check(
                f'{label} feasible example',
                sum(u.values()) == 0
                and all(-error <= v <= Fraction(1, x) + error for x, v in u.items())
                and u[1] <= error
                and sum(map(abs, residual.values())) <= Fraction(n**3, q),
            )

        delta = {x: k(level + 1, x) - k(level, x) for x in u}
        value = sum(u[x] * delta[x] for x in u)
        value += sum((rho(i) * lower[i] + residual[i]) * k(level, i) for i in lower)
        check.check(f'{label}, feasible={feasible} full residual pairing', value == z)

        retained = sum(u[x] * (delta[x] + rho(x) * k(level, x)) for x in signed)
        p = {x: x * u[x] for x in range(1, 2 * cutoff + 1)}
        pairing = sum(p[y] * signed[y] for y in signed)
        inside = sum(
            (k(level, x) / x - mass(x)) * (d(x) * p[step(x)] - (1 - rho(x)) * p[x])
            for x in range(1, cutoff // 3 + 1)
        )
        incoming = sum(
            -delta[x] / x * d(x) * p[step(x)]
            for x in range(cutoff + 1, 2 * cutoff + 1)
            if step(x) <= cutoff
        )
        check.check(
            f'{label}, feasible={feasible} internal and incoming corrections',
            retained == pairing + inside + incoming,
        )


def source_tails(q, check):
    """Use unit values to maximize each nonnegative source coefficient."""

    def first_odd(i, end):
        x = i + end
        return x if x % 2 else x + q

    def tail_bound(s):
        return Fraction(1, 3 * s**2) + Fraction(1, 6 * q * s)

    valid = 0
    for i in range(1, q + 1):
        s = first_odd(i, q)
        t = first_odd(i, 3 * q)
        extra = sum(Fraction(1, x * (3 * x + 1)) for x in range(s, t, 2 * q))
        cap = Fraction(1, (6 if i % 2 else 2) * q**2)
        valid += extra + tail_bound(t) <= tail_bound(s) <= cap
    check.check(f'source bounds modulo {q}', valid == q)


def lift(t, check):
    """Test the trit read from the gap numerator, including wrapped lifts."""
    length = 1 << t
    valid = wrapped = 0
    for m in (1, 3, 9):
        for i in range(1, 10):
            for u in range(length):
                y = m * u + i
                k = numerator = 0
                for j in range(t):
                    if y % 2:
                        k += 1
                        numerator = 3 * numerator + (1 << j)
                    y = step(y)
                if 3 * k < t:
                    continue

                modulus = m * 3**k
                first = (3**k * i - 1) // length + 1
                endpoint = first + (y - first) % modulus
                trit, low = divmod(
                    numerator * pow(length, -1, 3 * modulus) % (3 * modulus), modulus
                )
                base, remainder = divmod(length * (endpoint - low) - 3**k * i, modulus)
                lifted = u
                if y != endpoint:
                    wrapped += 1
                    if (length - u) * 2**k > length:
                        continue
                    lifted -= length
                valid += (
                    length * y == 3**k * (m * u + i) + numerator
                    and remainder == 0
                    and (base - length * trit - lifted) % 3 == 0
                )
    expected = 27 * sum(comb(t, j) for j in range((t + 2) // 3, t + 1))
    check.check(f'index trit for {t} steps', valid == expected and wrapped > 0)


def constants(check):
    check.check(
        'square root moment',
        1414**2 < 2 * 1000**2
        and 1733**2 > 3 * 1000**2
        and 11 * (2 * 1414 - 1000 - 1733) > 1000,
    )
    check.check(
        'entropy and rounding',
        3**5 < 2**8
        and sum(Fraction(7**j, 10**j * factorial(j)) for j in range(4)) > 2
        and Fraction(8, 5) + Fraction(20 * 5, 16) < 8
        and 3 * 7 * 36 <= 10 * 80
        and 3 * 7 * 2 <= 10 * 5,
    )
    check.check(
        'three digit iterations',
        2**16 >= 36 * 1728 and 2 * 1728**2 * 36**3 < 2600**2 * 35**3,
    )
    check.check(
        'first term and ratio',
        2600**2 * 165**3 < 22000**2 * 2**16
        and 170**3 * 16 < 9 * 2 * 165**3
        and 4 * 22000 < 100000,
    )
    check.check(
        'small counts and wraps',
        Fraction(54, 64) < Fraction(19, 20) ** 3
        and Fraction(1, 2) < Fraction(4, 5) ** 3
        and 40 * (Fraction(19, 20) ** 100 + Fraction(4, 5) ** 100) < 1,
    )
    check.check(
        'entry estimate',
        Fraction(33, 10) * 200001 + 1 < 660005
        and 1 + 6 * 2**16 * Fraction(7, 10) < 10**6
        and 6 * 1728 * Fraction(7, 10) + 660005 < 10**6,
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    depth = 4 if args.quick else 7
    for n in range(depth + 1):
        source_tails(3**n, check)
        if n >= 2:
            for escape in (False, True):
                rows(n, escape, check)
    for t in range(3, depth + 2):
        lift(t, check)
    constants(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
