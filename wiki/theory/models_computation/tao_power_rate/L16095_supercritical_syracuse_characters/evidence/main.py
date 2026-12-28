"""Test reversed characters, residual factors, and groups of carries.

From the repository root run uv run --no-sync python
wiki/theory/models_computation/tao_power_rate/L16095_supercritical_syracuse_characters/evidence/main.py
with optional --quick. Both modes take a few seconds or less.
Exact integers test finite steps in the proof, not the limiting maxima.
"""

from __future__ import annotations

from itertools import accumulate, product

from tools import Checker, evidence_parser


def characters(length: int) -> int:
    """Clear both prime denominators in the phase at every composition."""
    tests = 0
    for word in range(1 << (length - 1), 1 << length):
        ones = [i + 1 for i in range(length) if word >> i & 1]
        n = len(ones)
        modulus = 3**n
        prefix = [0]
        for i, position in enumerate(ones):
            prefix.append(prefix[-1] + 3**i * pow(2, -position, modulus))
        residue = prefix[n] % modulus
        numerator = 0
        for i, position in enumerate(reversed(ones)):
            numerator += 3 ** (n - 1 - i) << (length - position)
        for k in range(length + 1):
            dyadic = numerator * pow(modulus, -1, 1 << k) % (1 << k)
            adjusted = numerator - modulus * dyadic
            if (adjusted - (residue << length)) % (modulus << k):
                return -1
            tests += 1
        for r, part in enumerate(prefix):
            correction = 3 ** (n - r)
            if (correction * (residue - part)) % modulus:
                return -1
    return tests


def groups(length: int, seed: int) -> int:
    """Sum reverse carries in every interval and test both valuations."""
    tested = 0
    for counts in product(range(3), repeat=length):
        exponents = list(accumulate(counts, initial=1))
        lifts = []
        for i, exponent in enumerate(exponents):
            modulus = 3**exponent
            x = pow(2, seed + 2 * i, modulus)
            x = 3 * x if seed == 0 else x
            lifts.append((x + modulus // 2) % modulus - modulus // 2)
        carries = []
        for j in reversed(range(length)):
            carry, remainder = divmod(4 * lifts[j] - lifts[j + 1], 3 ** exponents[j])
            if remainder:
                return -1
            carries.append(carry)

        sums = list(accumulate(reversed(counts), initial=0))
        for a in range(length):
            total = 0
            for b in range(a + 1, length + 1):
                total += carries[b - 1] * 4 ** (b - 1) * 3 ** (sums[-1] - sums[b])
                scale = 4**a * 3 ** (sums[-1] - sums[b])
                term = 4 ** (b - a) * lifts[length - b] - lifts[length - a]
                if total % scale or total * 3 ** exponents[length - b] != term * scale:
                    return -1
                growth = 3 ** (sums[b] - sums[a])
                if growth > 4 ** (b - a) and total:
                    if abs(total) >= scale * growth or total % (scale * growth) == 0:
                        return -1
                tested += 1
    return tested


def main() -> int:
    """Cover every word in both grids, including nonprimitive initial residues."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    length, steps = (8, 4) if args.quick else (12, 7)
    expected = (length + 1) * (1 << (length - 1))
    check.check(
        'two-place characters and trit corrections', characters(length) == expected
    )
    expected = 3**steps * steps * (steps + 1) // 2
    for seed in (-5, 0, 8):
        check.check(
            f'reversed carries for seed {seed}', groups(steps, seed) == expected
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
