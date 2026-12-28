"""Check exact binary crossings and the first-step phase recursion.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15647_loss_at_a_binary_threshold/evidence/main.py
Add --quick for shorter rows. Both modes use integer and rational
arithmetic. Finite identities do not give a bound on the lower limit.
"""

from fractions import Fraction as Q
from functools import cache

from tools import Checker, evidence_parser


def height(x, n):
    """Compute the normalized endpoint by forward iteration."""
    power = 1
    for _ in range(n):
        if x % 2:
            x = 3 * x + 1
            power *= 3
        x //= 2
    return Q(x << n, power)


def crossing(x, n, phase):
    """The phase argument is a multiplier, equal to 2 to the phase."""
    lo = height(x, n)
    hi = height(x, n + 1)
    b = phase
    while b / 2 >= lo:
        b /= 2
    while b < lo:
        b *= 2
    return 1 / b if b < hi else 0


@cache
def ancestors(y, n, j):
    """Count inverse branches of the prescribed odd count."""
    if j < 0 or j > n:
        return 0
    if not n:
        return 1
    total = ancestors(2 * y, n - 1, j)
    if y % 3 == 2:
        total += ancestors((2 * y - 1) // 3, n - 1, j - 1)
    return total


def scaled_loss(n):
    total = 1  # The all-even word at input 2**n.
    for j in range(1, n + 1):
        power = 3**j
        for m in range(1, power.bit_length()):
            y, remainder = divmod(power, 1 << m)
            if y % 2 and 3 * remainder < 1 << m:
                total += ancestors(y, n, j) << m
    return total


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    depth, last = (7, 12) if args.quick else (13, 48)
    for n in range(depth + 1):
        actual = sum(crossing(x, n, Q(1)) for x in range(1, (1 << n) + 1))
        check.check(f'dyadic formula at {n}', actual * (1 << n) == scaled_loss(n))
        for y in range(1, last + 1):
            for phase in (Q(1), Q(3, 2), Q(7, 4)):
                lhs = crossing(2 * y, n + 1, phase)
                rhs = crossing(y, n, phase)
                if y % 3 == 2:
                    lhs += crossing((2 * y - 1) // 3, n + 1, phase)
                    rhs += 3 * crossing(y, n, 3 * phase)
                check.check(f'parents at {n}, {y}, {phase}', 2 * lhs == rhs)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
