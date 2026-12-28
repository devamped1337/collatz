"""Check exact finite identities for affine count gaps and sparse errors.

From the repository root with the shared tools, allow a few seconds for
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15785_finite_time_separation_of_affine_paths/evidence/main.py
Use --quick for shorter words and smaller denominator exponents. Enumerate
binary words to depth 10 (quick 7) and ternary units through exponent 8
(quick 5) with integer arithmetic. No asymptotic cutoff is tested.
"""

from __future__ import annotations

from tools import Checker, evidence_parser


def counts(x: int, depth: int) -> list[int]:
    """Read all prefix counts from one integer representative."""
    result = [0]
    for _ in range(depth):
        odd = x % 2
        result.append(result[-1] + odd)
        x = (3**odd * x + odd) // 2
    return result


def drift(checker: Checker, depth: int) -> None:
    """Compare separate full-period means with counts of tie departures."""
    size = 1 << depth
    rows = [counts(x, depth) for x in range(size)]
    trials = departures = 0
    for a in range(-2, 3):
        slope = pow(3, a, size)
        for z, b in ((0, 0), (1, 0), (-5, 1), (16, 2), (7, 3)):
            shift = z * pow(3, -b, size)
            signed = [0] * (depth + 1)
            absolute = [0] * (depth + 1)
            exits = [0] * depth
            for x, first in enumerate(rows):
                second = rows[(slope * x + shift) % size]
                last = a
                for t, (j, k) in enumerate(zip(first, second, strict=True)):
                    gap = a + k - j
                    signed[t] += gap
                    absolute[t] += abs(gap)
                    if t and not last and gap:
                        exits[t - 1] += 1
                    last = gap
            for t in range(depth):
                if absolute[t + 1] - absolute[t] != exits[t]:
                    raise ArithmeticError((a, z, b, t))
            if signed != [a * size] * (depth + 1):
                raise ArithmeticError((a, z, b, signed))
            trials += depth
            departures += sum(exits)
    checker.check('affine dates', trials == 25 * depth)
    checker.check('departures observed', departures > size)
    print('Affine dates, counted departures', trials, departures)


def agreement(checker: Checker, depth: int) -> None:
    """Verify first differing letters and the two possible active distances."""
    trials = 0
    for d in range(2, depth):
        s = d // 2 + 1
        modulus = 4**s
        for shift in range(1 << d, modulus, 2 << d):
            for x in range(modulus):
                left = counts(x, d + 1)
                right = counts(x + shift, d + 1)
                if left[:-1] != right[:-1] or abs(left[-1] - right[-1]) != 1:
                    raise ArithmeticError((d, shift, x))
                trials += 1
            for j in range(2 * s + 1):
                residue = shift * 3**j % modulus
                if min(residue, modulus - residue) != 1 << d:
                    raise ArithmeticError((d, shift, j))
    checker.check('both valuation parities', trials > 0 and depth >= 4)
    print('First differences', trials)


def centered(x: int, modulus: int) -> int:
    """Choose the centered residue at an odd modulus."""
    return (x + modulus // 2) % modulus - modulus // 2


def residues(checker: Checker, bound: int) -> None:
    """Test the lift, the recurrence, and every grouped truncation."""
    lifts = errors = cuts = 0
    for b in range(3, bound + 1):
        for z in range(1, 3**b):
            if z % 3 == 0:
                continue
            a = -z * pow(4, -b, 3**b) % 3**b
            lift = z * pow(3, -b, 4**b) % 4**b
            digits = [centered(a * 4**i, 3**i) for i in range(1, b + 1)]
            for i in range(1, b):
                s = b - i
                numerator = lift * 3**b - z - 4**s * digits[i - 1]
                if numerator % (4**s * 3**i):
                    raise ArithmeticError((b, z, i))
                lifts += 1

            # Begin at x_1. Work with the recurrence errors at i+1.
            terms = {}
            for i in range(1, b):
                previous, current = digits[i - 1:i + 1]
                error, remainder = divmod(current - 4 * previous, 3**i)
                if remainder or not current:
                    raise ArithmeticError((b, z, i, current))
                if error:
                    if 7 * abs(previous) < 3**i and 7 * abs(current) < 3**(i + 1):
                        raise ArithmeticError((b, z, i, error))
                    errors += 1
                    j = (i + 1) // 3
                    delta = i - 3 * j
                    # D=12 clears a shift of one in either direction.
                    terms[j] = terms.get(j, 0) + error * {-1: 16, 0: 12, 1: 9}[delta]

            # Multiply the grouped polynomial by 4^(3b). Each truncation
            # through j retains the prefix ending at i=min(3j+1,b-1).
            value = 12 * digits[0] * 4**(3 * b)
            for j in range(b // 3 + 1):
                value += terms.get(j, 0) * 3**(3 * j) * 4**(3 * (b - j))
                i = min(3 * j + 1, b - 1)
                if not value or value != 12 * digits[i] * 4**(3 * b - i):
                    raise ArithmeticError((b, z, i, value))
                cuts += 1
    checker.check('lifted centers', lifts > 0)
    checker.check('zero and nonzero errors', 0 < errors < lifts)
    checker.check('nonzero truncations', cuts > 0)
    print('Lifted positions, errors, cuts', lifts, errors, cuts)


def main() -> int:
    """Run all three finite checks."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    depth = 7 if args.quick else 10
    drift(checker, depth)
    agreement(checker, depth)
    residues(checker, 5 if args.quick else 8)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
