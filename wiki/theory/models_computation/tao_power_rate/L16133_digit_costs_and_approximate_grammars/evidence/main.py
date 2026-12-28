"""Exercise the exact updates and the pair of sign sequences of L16133.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16133_digit_costs_and_approximate_grammars/evidence/main.py
Python integers, a few seconds. Add --quick for shorter inputs.
No truncation estimate or asymptotic cost is tested.
"""

from __future__ import annotations

from collections import Counter
from itertools import product

from tools import Checker, evidence_parser


def follow(x: int, length: int) -> tuple[int, int]:
    """Return the site and the low-first parity bits."""
    word = 0
    for i in range(length):
        bit = x % 2
        word |= bit << i
        x = (3 * x + 1) // 2 if bit else x // 2
    return x, word


def lookup(prefix: int, rest: int, length: int) -> tuple[int, int]:
    """Compute both table coordinates from the retained data."""
    _, word = follow((prefix + rest) % 2**length, length)
    count = word.bit_count()
    offset = 0
    for i in range(length):
        if word >> i & 1:
            offset = 3 * offset + 2**i
    power = 3**count
    return count, ((power * prefix) % 2**length + power * rest + offset) >> length


def digits(base: int, length: int, check: Checker) -> int:
    """Check the two reading directions on all words of the given length."""
    twos = (base & -base).bit_length() - 1
    odd = base >> twos
    old, new = length - 1, length // 2
    wraps = 0
    for x in range(base**length):
        y = count = 0
        for k in range(length):
            digit = x // base**k % base
            y, word = follow(y + 3**count * odd**k * digit, twos)
            count += word.bit_count()
            site, bits = follow(x % base ** (k + 1), twos * (k + 1))
            check.check(f'low {base} {k} {x}', (y, count) == (site, bits.bit_count()))

        prefix = x - x % base**2
        change = x - prefix - x % base
        j, w = lookup(prefix + change, x % base, new)
        residue = prefix % 2**old
        wraps += prefix != residue
        predicted, suffix = follow((3**j * (residue + change) >> new) + w, old - new)
        index = j + suffix.bit_count()
        correction = predicted - (3**index * residue >> old)
        direct = follow(x, old)[0]
        check.check(
            f'high {base} {x}',
            (index, correction) == lookup(prefix, x - prefix, old)
            and (3**index * prefix >> old) + correction == direct,
        )
    check.check('nontrivial lifts', wraps > 0)
    return base**length


def tapes(a: int, b: int, depth: int) -> Counter[tuple[int, int]]:
    """Read one fair sign per date from the selected sequence."""
    result = Counter()
    for same, other in product(range(2**depth), repeat=2):
        v = left = right = 0
        for i in range(depth):
            x = follow(v + a, i)[0] % 2
            y = follow(v + b, i)[0] % 2
            if x == y:
                bit = same & 1
                same >>= 1
            else:
                bit = other & 1
                other >>= 1
            v |= (x ^ bit) << i
            left |= bit << i
            right |= (bit ^ x ^ y) << i
        result[left, right] += 1
    return result


def main() -> int:
    """Run the digit and joint parity checks."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    lengths = (7, 4, 3) if args.quick else (10, 6, 5)
    total = sum(digits(b, n, check) for b, n in zip((2, 3, 6), lengths, strict=True))
    check.check('padded inputs', total == (425 if args.quick else 9529))
    depth = 4 if args.quick else 6
    for a, b in product(range(6), repeat=2):
        direct = Counter()
        for v in range(2**depth):
            pair = follow(v + a, depth)[1], follow(v + b, depth)[1]
            direct[pair] += 2**depth
        check.check(f'joint parity {a} {b}', direct == tapes(a, b, depth))
    print('Padded inputs and joint parity depth', total, depth)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
