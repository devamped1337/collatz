"""Test stable ideals, orders, fixed spans, and survival indices for L16140.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/burst_compression/L16140_stable_ideals_for_binary_followers/evidence/main.py
Both modes use Python integers and tools. The full run takes a few seconds,
testing degrees to 10, orders to 24, and four steps of the binomial expansion.
Use --quick for degrees to 6, orders to 8, and three steps. Neither mode
settles infinite survival or tests arbitrary sets of roots.
"""

from __future__ import annotations

from math import comb, gcd

from tools import Checker, evidence_parser

BINARY = (-2, -1)
# Digit sets and orders at one. Include each possible order and two
# complete alphabets with additional nonzero roots.
CASES = (
    ((0,), 0),
    (BINARY, 1),
    ((6, 7), 1),
    ((0, 2), 2),
    ((0, 1, 2, 3), 3),
    ((0, 4), 4),
    ((0, 1, 4, 5), 5),
    ((0, 2, 4, 6), 6),
    (tuple(range(-2, 6)), 7),
    (tuple(range(-21, 1, 3)), 7),
    (tuple(range(-35, 1, 5)), 7),
)


def remainder(a: int, b: int) -> int:
    """Divide binary polynomials represented by coefficient masks."""
    while a.bit_length() >= b.bit_length():
        a ^= b << (a.bit_length() - b.bit_length())
    return a


def order(a: int, factor: int) -> int:
    """Count exact divisions of a nonzero polynomial by a monic factor."""
    if not a:
        raise ValueError('zero has no finite order')
    v = 0
    while True:
        q = 0
        while a.bit_length() >= factor.bit_length():
            j = a.bit_length() - factor.bit_length()
            a ^= factor << j
            q |= 1 << j
        if a:
            return v
        a = q
        v += 1


def image(poly: int, digits: tuple[int, ...]) -> int:
    """Apply the monomial rule to a polynomial, allowing cancellation."""
    out = 0
    while poly:
        i = (poly & -poly).bit_length() - 1
        poly ^= 1 << i
        for d in digits:
            if (i - d) % 8 == 0:
                out ^= 1 << ((9 * i - d) // 8)
    return out


def predicted(poly: int, digits: tuple[int, ...]) -> bool:
    """Test the root conditions without applying the digit operator."""
    q = poly // (poly & -poly)
    if q == 1:
        return True
    if len(digits) < 8:
        return False
    # The gcd is odd, so t^g+1 has only simple roots.
    g = gcd(*(d - digits[0] for d in digits))
    ninth = sum(1 << (9 * i) for i in range(q.bit_length()) if (q >> i) & 1)
    return remainder((1 << g) + 1, q) == remainder(ninth, q) == 0


def check_ideals(check: Checker, digits: tuple[int, ...], degree: int) -> None:
    """Compare direct polynomial division and the root test."""
    bad = []
    for q in range(1, 1 << (degree + 1)):
        stable = all(not remainder(image(q << i, digits), q) for i in range(8))
        if stable != predicted(q, digits):
            bad.append(q)
    check.check(f'ideals through degree {degree}, {digits}', not bad, str(bad[:3]))

    bad = []
    for c in range(1, 2 * degree + 1):
        span = {1 << i for i in range(c)}
        for _ in range(c):
            span = {image(p, digits) & ((1 << c) - 1) for p in span}
        span.discard(0)
        expected = {1 << d for d in digits if 0 <= d < c}
        if span != expected or any(image(p, digits) != p for p in span):
            bad.append(c)
    check.check(f'fixed span modulo t^c, {digits}', not bad, str(bad))


def check_orders(check: Checker, digits: tuple[int, ...], m: int, bound: int) -> None:
    """Use the roots of t+1 and t^2+t+1, both mapping to one."""
    shifted = sum(1 << (max(digits) - d) for d in digits)
    check.check(f'order at one, {digits}', order(shifted, 3) == m)
    bad = []
    for e in range(bound + 1):
        q = sum((comb(e, j) % 2) << j for j in range(e + 1))
        outputs = {image(q << i, digits) for i in range(8)} - {0}
        for factor in (3, 7):
            got = min((order(p, factor) for p in outputs), default=-1)
            if got != (e + order(shifted, factor)) // 8:
                bad.append((e, factor, got))
    check.check(f'local orders, {digits}', not bad, str(bad[:3]))


def check_expansion(check: Checker, digits: tuple[int, ...], m: int, n: int) -> None:
    """Recover binomial coefficients by the subset transform on binary digits."""
    values = []
    for s in range(8**n):
        p = 1 << s
        for _ in range(n):
            p = image(p, digits)
        values.append(int(bool(p)))
    coeff = values.copy()
    for bit in range(3 * n):
        mask = 1 << bit
        for j in range(len(coeff)):
            if j & mask:
                coeff[j] ^= coeff[j - mask]
    indices = [j for j, a in enumerate(coeff) if a]
    ok = bool(indices) and indices[-1] == (7 - m) * (8**n - 1) // 7
    check.check(f'upper index at {n}, {digits}', ok)
    if digits == BINARY:
        starts = []
        for s in range(len(values)):
            x = 2 * (s + 2) - 7
            for _ in range(n):
                bits = 0
                for _ in range(3):
                    bits = 2 * bits + x % 2
                    x = (3 * x + 1) // 2 if x % 2 else x // 2
                if bits not in (5, 6) or x % 2 == 0:
                    break
            else:
                starts.append(s)
        check.check(
            f'block and lower index at {n}',
            bool(starts)
            and bool(indices)
            and starts == [s for s, value in enumerate(values) if value]
            and indices[0] == starts[0],
        )


def main() -> int:
    """Run every check, including the nonconsecutive complete alphabets."""
    args = evidence_parser(__doc__ or '').parse_args()
    check = Checker()
    for digits, m in CASES:
        check_ideals(check, digits, 6 if args.quick else 10)
        check_orders(check, digits, m, 8 if args.quick else 24)
        for n in range(4 if args.quick else 5):
            check_expansion(check, digits, m, n)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
