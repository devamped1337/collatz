"""Finite checks for displacement, translated grids and residues.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L15823_residues_of_offsets_times_the_odd_count/evidence/main.py
Uses shared tools and integer arithmetic. No input files.
Tests all binary words through seven letters in quick mode, ten in full.
Longer examples exercise the nontrivial grid including exact coincidence.
The asymptotic estimates depend on the proof, not the tests.
"""

from itertools import product
from math import gcd

from tools import Checker, evidence_parser


def residue(x, n):
    y = x % n
    return y if 2 * y <= n else y - n


def translated(bits, shift, trace):
    n = len(bits)
    k = sum(bits)
    d = sum(bit != bits[(i + shift) % n] for i, bit in enumerate(bits))
    if not d:
        return True
    # Width of the centered prefix sums is n times the maximum
    # absolute discrepancy over intervals on the circle.
    prefix = [0]
    for bit in bits:
        prefix.append(prefix[-1] + bit * n - k)
    width = max(prefix) - min(prefix)
    if width <= 0:
        return False
    length = abs(prefix.index(max(prefix)) - prefix.index(min(prefix)))
    sums = [sum(bits[(j + h) % n] for h in range(length)) for j in range(n)]
    if max(abs(n * z - length * k) for z in sums) != width:
        return False
    if sum(sums) != length * k or any(
        2 * abs(sums[i] - sums[(i + shift) % n]) > d for i in range(n)
    ):
        return False
    cap = width // (2 * d * n)
    if cap:
        q = min(range(1, cap + 1), key=lambda j: abs(residue(j * shift, n)))
    else:
        q = 1
    b = (q * shift - residue(q * shift, n)) // n
    g = gcd(b, q)
    b, q = b // g, q // g
    r = q * shift - b * n
    if gcd(b, q) != 1 or q * width > 2 * n * n or abs(r) * width > 2 * n * n * d:
        return False
    if cap:
        if q > cap or abs(r) * (cap + 1) > n:
            return False
        if {j * b % q for j in range(q)} != set(range(q)):
            return False
        if any(
            2 * q * min(abs(residue(i - j * shift, n)) for j in range(q)) > 3 * n
            for i in range(n)
        ):
            return False
        if 2 * q * width > q * q * d * n + 3 * n * n:
            return False
        if q > 1:
            trace.add('exact' if r == 0 else 'near')
    else:
        trace.add('rounding')
    for a in (-1, 0, 1, k - 1, k, k + 1, n + 1):
        v = residue(a * shift, n)
        if (a * r - q * v) % n:
            return False
        h = (a * r - q * v) // n
        if a * r - n * h != q * v:
            return False
        if not r and v:
            trace.add('zero displacement')
            if q * abs(v) < n:
                return False
        if not v:
            trace.add('zero residue')
    return True


def units(n):
    for k in range(1, n):
        g = gcd(k, n)
        solutions = [j for j in range(n) if (k * j - g) % n == 0]
        if len(solutions) != g or any(abs(residue(j * k, n)) != g for j in solutions):
            return False
        a = next(t for t in range(k, n + 2) if gcd(t, n) == 1)
        inverse = pow(a, -1, n)
        if abs(residue(a * inverse, n)) != 1:
            return False
    return True


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    trace = set()
    for n in range(2, 8 if args.quick else 11):
        checker.check(
            f'all binary words at length {n}',
            all(
                translated(bits, shift, trace)
                for bits in product((0, 1), repeat=n)
                for shift in range(1, n)
            ),
        )
    base = (0,) * 32 + (1,) * 32
    one_error = base + (1,) + base[1:]
    for bits, shift in ((base, 1), (one_error, 64), (base + base, 65)):
        checker.check(f'long block at shift {shift}', translated(bits, shift, trace))
    checker.check(
        'grid cases covered',
        trace == {'exact', 'near', 'rounding', 'zero displacement', 'zero residue'},
    )
    checker.check(
        'all solutions and nearby units',
        all(units(n) for n in range(2, 51 if args.quick else 101)),
    )
    checker.check('numerical exponent', 2 * (103 + 25) == 256)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
