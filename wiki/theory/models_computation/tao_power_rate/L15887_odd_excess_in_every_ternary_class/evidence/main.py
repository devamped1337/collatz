"""Check ternary classes at exact height crossings.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15887_odd_excess_in_every_ternary_class/evidence/main.py
Use n<=12, 0<=m<=n and three trits, or --quick for n<=8 and two
trits. Both use integer and rational arithmetic on six phases with
the repository evidence tools. Expect a few seconds or less.
These checks do not establish the signed input or any limit.
"""

from fractions import Fraction as Q

from tools import Checker, evidence_parser


def direct(n, m, rho, modulus):
    """Count each initial parity by iterating U to clock m."""
    limit = rho * 2 ** (n - m)
    counts = [0] * modulus
    for x in range(1, int(rho * 2**n / 3**m) + 1):
        y = x
        for _ in range(m):
            y = (3 * y + (y & -y)) // 2
        if y <= limit:
            counts[x % modulus] += 2 * (x % 2) - 1
    return counts


def leaves(t, length, count, modulus):
    """Enumerate legal inverse paths with exactly count odd steps."""
    if count < 0 or count > length:
        return
    if length == 0:
        yield t % modulus
        return
    yield from leaves(2 * t, length - 1, count, modulus)
    if t % 3 == 2:
        yield from leaves((2 * t - 1) // 3, length - 1, count - 1, modulus)


def crossings(n, m, rho, modulus):
    """Remove each crossing, splitting even starts by a shorter tree."""
    last = int(rho * 2**n / 3**m)
    counts = [0] * modulus
    for first in range(1, min(modulus, last) + 1):
        if (last - first) // modulus % 2 == 0:
            counts[first % modulus] = 2 * (first % 2) - 1
    for r in range(1, n + 1):
        for d in range(1, m + 1):
            v = rho * 2**r / 3**d
            t = int(v)
            if t % 2 and v - t < Q(1, 3):
                length, count = n - r, m - d
                for a in leaves(t, length, count, modulus):
                    counts[a] -= 1
                if length:
                    for a in leaves(t, length - 1, count, modulus):
                        counts[2 * a % modulus] += 2
    return counts


def main():
    """Compare the full rows and certify the three covering intervals."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    depth, trits = (8, 2) if args.quick else (12, 3)
    left = Q(1)
    for r, d in ((5, 3), (3, 2), (1, 1)):
        start = Q(3**d, 2**r)
        check.check(f'left edge {r}, {d}', max(start, Q(1)) == left)
        left = start * Q(4, 3)
    check.check('right edge', left == 2)
    phases = (Q(1), Q(9, 8), Q(4, 3), Q(3, 2), Q(7, 4), Q(31, 16))
    for n in range(1, depth + 1):
        for m in range(n + 1):
            for rho in phases:
                for h in range(trits + 1):
                    expected = direct(n, m, rho, 3**h)
                    actual = crossings(n, m, rho, 3**h)
                    check.check(f'row {n}, {m}, {rho}, {h}', actual == expected)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
