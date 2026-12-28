"""Check the deadline, entropy, and exact progression arithmetic.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16224_successive_extensions_of_a_parity_barrier/evidence/main.py
Allow two seconds. All comparisons are exact.
"""

from __future__ import annotations

from fractions import Fraction as F

from tools import Checker, collatz_t, evidence_parser


def deadline(p: F) -> F:
    """Bound the geometric sum at a rational parameter."""
    d = p * (1 - p) / (p**2 + (1 - p) ** 2)
    return 1 / (1 - d)


def log_bounds(x: F) -> tuple[F, F]:
    """Enclose the natural logarithm at x >= 1 by the odd power series."""
    z = (x - 1) / (x + 1)
    lower = 2 * sum(z**k / k for k in range(1, 26, 2))
    return lower, lower + 2 * z**27 / (27 * (1 - z**2))


def entropy(p: F) -> F:
    """A rational lower bound on binary entropy."""
    left = p * log_bounds(1 / p)[0]
    right = (1 - p) * log_bounds(1 / (1 - p))[0]
    return (left + right) / log_bounds(F(2))[1]


def matches(x0: int, k: int, m: int, ends: tuple[int, ...]) -> bool:
    """Compare every sequence of cell matches with direct parity words."""
    n = ends[-1]
    modulus = 2**n
    q = 2**m
    indices = set()
    for word in range(modulus):
        # Form the two group sums at full precision. Later terms are
        # multiples of the previous modulus.
        groups = [(-x0 * pow(3, -k, modulus)) % modulus, 0]
        j = 0
        for i in range(n):
            if word & (1 << i):
                j += 1
                groups[i % 2] -= 2**i * pow(3, -k - j, modulus)
            if i + 1 in ends:
                carry = sum(g % q for g in groups) // q
                if (carry + sum(g // q for g in groups)) % (2 ** (i + 1 - m)):
                    break
        else:
            u = sum(groups) % modulus
            if u >= q or u in indices:
                return False
            indices.add(u)
            x = x0 + 3**k * u
            for i in range(n):
                if x % 2 != (word >> i) % 2:
                    return False
                x = collatz_t(x)
    return len(indices) == q


def main() -> int:
    """Check the rate constants and several section lengths."""
    evidence_parser(__doc__ or 'Check successive matches.', quick=False).parse_args()
    checker = Checker()
    lo, hi = F(15601, 24727), F(31867, 50508)
    checker.check(
        'Bias interval',
        3**lo.numerator < 2**lo.denominator and 2**hi.denominator < 3**hi.numerator,
    )
    checker.check(
        'Deadline interval',
        F(177251467, 10**8) < deadline(hi) < deadline(lo) < F(177251468, 10**8),
    )
    checker.check('Lower exponent', 1 - F(44, 25) * (1 - entropy(hi)) > F(91192, 10**5))
    for x0, k, m, ends in (
        (1, 0, 6, (8, 9, 10)),
        (26, 3, 7, (9, 10, 11)),
        (17, 6, 7, (9, 11, 12)),
    ):
        checker.check(
            f'Cell matches from {x0} with step 3^{k}', matches(x0, k, m, ends)
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
