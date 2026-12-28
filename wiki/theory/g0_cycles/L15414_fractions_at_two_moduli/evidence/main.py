"""Check finite summation and projective identities for L15414.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L15414_fractions_at_two_moduli/evidence/main.py
The only dependency outside Python is the repository evidence harness.
Both modes take a few seconds or less. All counts use integers. The
tests do not check the external estimates or any asymptotic bound.
"""

from collections import Counter
from math import gcd

from tools import Checker, evidence_parser


def mobius(n):
    value = 1
    for p in range(2, n + 1):
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            value = -value
    return value


def numerator_sum(p, q, limit):
    """Compare direct reduced numerators with inversion in the real interval."""
    direct = Counter()
    inverted = Counter()
    for d in range(1, limit + 1, 2):
        if d % 3 == 0:
            continue
        for n in range(-2 * d, 3 * d):
            if gcd(n, d) == 1:
                direct[n * pow(d, -1, p) % p, n * pow(d, -1, q) % q] += 1
        for r in range(1, d + 1):
            if d % r == 0:
                weight = mobius(d // r)
                for m in range(-2 * r, 3 * r):
                    x = m * pow(r, -1, p * q) % (p * q)
                    inverted[x % p, x % q] += weight
    return direct == inverted and sum(direct.values()) > 0


def centered(q, coarse):
    """Center a set on each fiber, multiplying by the fiber size."""
    selected = {x for x in range(q) if x % 5 in (0, 2)}
    counts = Counter(x % coarse for x in selected)
    return [(q // coarse) * (x in selected) - counts[x % coarse] for x in range(q)]


def shifts(check, q, coarse):
    g = centered(q, coarse)
    units = [v for v in range(2 * q) if gcd(v, 6) == 1]
    for k in sorted({1, coarse // 3, coarse}):
        h = gcd(k, q)
        shifts = Counter(8 * k * pow(35 * v, -1, q) % q for v in units)
        wanted = Counter({x: h for x in range(q) if gcd(x, q) == h})
        check(f'shift distribution q={q}, k={k}', shifts == wanted)
        totals = [sum(g[(x - y) % q] * n for y, n in shifts.items()) for x in range(q)]
        check(
            f'zero line or boundary control q={q}, k={k}',
            any(x * y for x, y in zip(g, totals)) == (h >= coarse),
        )


def matrices(q, p):
    """All invertible matrices modulo q with determinant p."""
    for a in range(q):
        for c in range(q):
            if a % 3:
                for b in range(q):
                    yield a, b, c, (p + b * c) * pow(a, -1, q) % q
            elif c % 3:
                for d in range(q):
                    yield a, (a * d - p) * pow(c, -1, q) % q, c, d


def projective(check, q, coarse, p):
    """Average over all matrices with one determinant, using both charts."""
    # Choose one lift of each coarse point. The centered test is supported
    # on the first chart and evaluates to zero on the second.
    w = [(i + coarse * (i % 3), 1) for i in range(coarse)]
    w += [(1, i + coarse) for i in range(0, coarse, 3)]
    v = centered(q, coarse)
    inverse = {i: pow(i, -1, q) for i in range(q) if i % 3}
    count = total = square = 0
    for a, b, c, d in matrices(q, p):
        inner = 0
        for r, s in w:
            y = (c * r + d * s) % q
            if y in inverse:
                x = (a * r + b * s) * inverse[y] % q
                inner += v[x]
        count += 1
        total += inner
        square += inner * inner
    label = f'Q={q}, Q0={coarse}, P={p}'
    check(f'full determinant class {label}', count == 8 * q**3 // 9)
    check(f'centered average {label}', total == 0)
    check(f'positive second moment {label}', square > 0)
    check(
        f'projective bound {label}',
        q * square <= 3 * count * len(w) * sum(x * x for x in v),
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    for p, q in ((1, 1), (1, 9), (8, 1), (16, 27)):
        checker.check(
            f'Mobius count P={p}, Q={q}',
            numerator_sum(p, q, 25 if args.quick else 101),
        )
    levels = [(9, 3, 8)]
    if not args.quick:
        levels.extend([(27, 3, 8), (27, 9, 16)])
    for q, coarse, p in levels:
        shifts(checker.check, q, coarse)
        projective(checker.check, q, coarse, p)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
