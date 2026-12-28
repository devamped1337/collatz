"""Test the finite lifts, decoding, and expansion factors of L15763.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15763_entropy_of_parallel_binary_windows/evidence/main.py
from the root with the shared tools package. Allow ten seconds.
Integer arithmetic tests finite identities only. Use --quick to
shorten the words and the lists of signed exponents.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import lcm

from tools import Checker, evidence_parser


def parity(x: int, n: int) -> tuple[int, int]:
    """Encode departures low bit first and return the endpoint."""
    word = 0
    for i in range(n):
        if x % 2:
            word += 1 << i
            x = 3 * x + 1
        x //= 2
    return word, x


def decoder(checker: Checker, n: int) -> None:
    """Decode the next binary block using all shorter cuts of each input."""
    tested = 0
    for x in range(1 << n):
        word, endpoint = parity(x, n)
        for cut in range(n):
            low = x % (1 << cut)
            prefix, base = parity(low, cut)
            if prefix != word % (1 << cut):
                raise ValueError('different lower branches')
            power = 3 ** prefix.bit_count()
            modulus = 1 << (n - cut)
            state = endpoint
            for t in reversed(range(cut, n)):
                state *= 2
                if (word >> t) & 1:
                    state, remainder = divmod(state - 1, 3)
                    if remainder:
                        raise ValueError('inexact inverse')
            if state != base + (x >> cut) * power:
                raise ValueError('endpoint of the prefix')
            offset = 0
            for t in reversed(range(cut, n)):
                offset *= 2
                if (word >> t) & 1:
                    offset = (offset - 1) * pow(3, -1, modulus) % modulus
            recovered = (offset - base) * pow(power, -1, modulus) % modulus
            if recovered != x >> cut:
                raise ValueError('block decoder')
            tested += 1
    checker.check(
        'all nonempty delayed blocks ending at the top bit', tested == n * (1 << n)
    )


def expansion(checker: Checker, bound: int) -> None:
    """Compare the product of local maxima to the cleared multiplier height."""
    tested = 0
    for u, v in product(range(-bound, bound + 1), repeat=2):
        for path in product(range(abs(u) + 1), repeat=3):
            a = b = 0
            exponents = [(0, 0)]
            for j in path:
                a -= u + v
                b += -j if u < 0 else j
                exponents.append((a, b))
            alpha = -min(x for x, _ in exponents)
            beta = -min(y for _, y in exponents)
            cleared = [2 ** (x + alpha) * 3 ** (y + beta) for x, y in exponents]
            for steps, direction in ((path, 1), (reversed(path), -1)):
                values = [Fraction(1)]
                for j in steps:
                    ratio = Fraction(3) ** (j if u >= 0 else -j) / Fraction(2) ** (
                        u + v
                    )
                    values.append(values[-1] * ratio**direction)
                denominator = lcm(*(y.denominator for y in values))
                if max(values) * denominator != max(cleared):
                    raise ValueError('height of signed itinerary')
            tested += 1
    checker.check(
        'signed paths including nonmonotone real expansion',
        tested
        == (2 * bound + 1) * sum((abs(i) + 1) ** 3 for i in range(-bound, bound + 1)),
    )


def main() -> int:
    """Run the finite comparisons."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    decoder(checker, 8 if args.quick else 14)
    expansion(checker, 2 if args.quick else 5)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
