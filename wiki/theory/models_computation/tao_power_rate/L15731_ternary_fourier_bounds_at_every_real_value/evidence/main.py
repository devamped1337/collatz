"""Test phase splitting, the binary characters and rational grid transitions.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15731_ternary_fourier_bounds_at_every_real_value/evidence/main.py
from the repository root. Use --quick for smaller ranges. This uses
integers and fractions with the repository tools. It checks finite
identities used in the Fourier argument, not the analytic estimates.
"""

from __future__ import annotations

from fractions import Fraction as Q

from tools import Checker, evidence_parser


def shortcut(x: int, length: int) -> tuple[int, tuple[int, ...]]:
    """Read a forward word from an ordinary integer."""
    bits = []
    for _ in range(length):
        bits.append(x % 2)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return x, tuple(bits)


def numerator(bits: tuple[int, ...]) -> int:
    """Compute the offset numerator directly from the one positions."""
    return sum(2**b * 3 ** sum(bits[b + 1 :]) for b, bit in enumerate(bits) if bit)


def part(x: Q, prime: int) -> Q:
    """Retain just the negative powers at the given prime."""
    den = x.denominator
    power = 1
    while den % prime == 0:
        den //= prime
        power *= prime
    return Q((x.numerator * pow(den, -1, power)) % power, power)


def splits(checker: Checker, limit: int) -> None:
    """Test all gap splits, comparing the characters as rational phases."""
    ok = signs = residual = True
    cases = 0
    detects_sign = False
    for h in range(2, limit + 1):
        for x in range(1, 2**h, 2):
            end, bits = shortcut(x, h)
            n = sum(bits)
            full = numerator(bits)
            ok &= 2**h * end == 3**n * x + full
            u = Q(full, 2**h)
            for i in range(1, h):
                if not bits[i]:
                    continue
                j = sum(bits[:i])
                inner = numerator(bits[:i])
                outer = numerator(bits[i:])
                ok &= full == 2**i * outer + 3 ** (n - j) * inner
                old = Q(outer, 2 ** (h - i))
                for odd in (-3, 1):
                    eta = Q(odd, 2**j)
                    removed = 2**h * eta
                    a = removed + 3**j
                    rest = (a - removed) / 3**n
                    residual &= part(rest * u, 3) == part(rest * old, 3)
                    phase = part(a * u / 3**n, 3)
                    binary = part(-eta * inner / 3**j, 2)
                    predicted = part(rest * old, 3) + removed * end / 3**n - eta * x
                    signs &= (phase - predicted - binary).denominator == 1
                    detects_sign |= (phase - predicted + binary).denominator != 1
                    cases += 1
    checker.check('forward identity and all proper splits', ok)
    checker.check('remaining character sees only outer gaps', residual)
    checker.check(f'{cases} signed phase comparisons', signs and detects_sign)


def swaps(checker: Checker, limit: int) -> None:
    """Compare phase changes with the initial residues after exchanging bits."""
    ok = sign = True
    pairs = 0
    for k in range(4, limit + 1):
        code = {shortcut(x, k)[1]: x for x in range(2**k)}
        for bits, x in code.items():
            sign &= (code[(*bits[:-1], 1 - bits[-1])] - x) % 2**k == 2 ** (k - 1)
            q = sum(bits[:-1])
            for a in range(k // 4):
                high = k - 2 - 2 * a
                if bits[high] == bits[high - 1]:
                    continue
                other = list(bits)
                other[high], other[high - 1] = bits[high - 1], bits[high]
                delta = code[tuple(other)] - x
                previous = sum(bits[high + 1 : -1])
                value = (2 * bits[high] - 1) * pow(3, previous - q, 2**k)
                ok &= (delta - value * 2 ** (k - 3 - 2 * a)) % 2**k == 0
                pairs += 1
    checker.check('last bit sign at each primitive denominator', sign)
    checker.check(f'{pairs} mixed pair exchanges', ok)


def grids(checker: Checker, limit: int) -> None:
    """Recover the entire inverse word from a terminal grid numerator."""
    for q in (1, 3, 5, 9):
        ok = True
        for n in range(1, 5):
            for a in range(1, limit, 2):
                b = a
                gaps = []
                for j in reversed(range(n)):
                    total = b + q * 3**j
                    gap = (total & -total).bit_length() - 1
                    b = total >> gap
                    gaps.append(gap)
                x = Q(b, q)
                u = Q()
                time = 0
                for j, gap in enumerate(reversed(gaps)):
                    time += gap
                    u += Q(3**j, 2**time)
                ok &= b % 2 == 1 and 2**time * (x - u) / 3**n == Q(a, q * 3**n)
        checker.check(f'rational grid with initial denominator {q}', ok)


def main() -> int:
    """Run the independent checks with exact arithmetic."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    splits(checker, 7 if args.quick else 10)
    swaps(checker, 7 if args.quick else 11)
    grids(checker, 32 if args.quick else 256)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
