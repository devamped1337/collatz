"""Check the digit and orbit constructions for L16076.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16076_weak_min_plus_tuples/evidence/main.py
Use integers and the repository evidence tools. Take d=1,2 for paths,
d=3 through 7 for periods, and n through 4096 for a tuple. Quick mode
uses d=1, d=3 through 4, and n through 128. Allow a few seconds.
These are finite tests of the proof, not tests of normality in the limit.
"""

from __future__ import annotations

from tools import Checker, evidence_parser


def shortcut(x: int, length: int) -> tuple[int, str]:
    """Return the endpoint and the chronological parity string."""
    bits = []
    for _ in range(length):
        bits.append(str(x % 2))
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return x, ''.join(bits)


def odd_map(x: int, count: int) -> int:
    """Iterate on odd sites without recording intermediate even sites."""
    for _ in range(count):
        x = 3 * x + 1
        x //= x & -x
    return x


def path(check: Checker, d: int, b: int, contract: bool) -> None:
    """Start with the merging block 8v+4, 8v+5 and choose a free part."""
    k = 6 ** (2 * d)
    s = k if contract else 0
    t, h, r = d + 4, d + 1, 2 ** (d + 3) - 4
    power = 3**h
    c = (power - 1) // 2
    modulus = 2 ** (s + k)
    u = (-(c + 2**s) * pow(power, -1, modulus)) % modulus
    v0 = (power * u + c + 2**s) // modulus
    a = ((1 - 3**k * v0) * pow(3**k * power, -1, 2**d)) % 2**d
    length = t + s + k + d
    block = 2**length
    shift = 2 ** (t + s + k) * a + 2**t * u + r
    scale = 3 ** (h + k)
    final = (3**k * (power * a + v0) - 1) // 2**d
    label = f'b={b}, d={d}, s={s}'
    check.check(f'offsets {label}', 0 <= shift < block and 0 <= final < scale)
    check.check(f'prescribed trits {label}', (2**d * final + 1) % 3**k == 0)
    first = (shift >> t) % 2**s
    shifted, rem = divmod(power * first + c, 2**s)
    second = (shift >> (t + s)) % 2**k
    check.check(f'first bits {label}', rem == 0 and shifted % 3 == 1)
    check.check(f'second bits {label}', (power * second + shifted + 1) % 2**k == 0)

    # Pick an odd unit start in the second position and an odd endpoint.
    size = b ** (12 * k)
    low = (5 * size // 4 - shift + block - 1) // block
    high = (3 * size // 2 - shift) // block
    check.check(f'sample size {label}', high - low + 1 >= max(block, scale) ** 2)
    w = next(
        w
        for w in range(low, low + 6)
        if (block * w + shift + 1) % 3 and (scale * w + final) % 2
    )
    x, y = block * w + shift, scale * w + final
    check.check(f'range {label}', w <= high and y % 3 != 0)
    check.check(f'direction {label}', y < x if contract else y > x + 1)
    suffix = '1' * d + '0' + '0' * s + '1' * k + '0' * d
    for i, prefix in enumerate(('001', '100')):
        check.check(
            f'path {i} {label}', shortcut(x + i, length) == (y, prefix + suffix)
        )
    check.check(f'odd map {label}', odd_map(x + 1, h + k) == y)


def period(check: Checker, p: int, modulus: int, seed: int, expected: set[int]) -> None:
    """Compare one digit period with the indicated classes of remainders."""
    value = seed
    seen = set()
    for _ in range(len(expected)):
        seen.add(value)
        digit = next(i for i in range(p) if (value + modulus * i) % p == 0)
        value = (value + modulus * digit) // p
    check.check(f'period {p}, {modulus}', value == seed and seen == expected)


def readouts(n: int) -> tuple[int, int]:
    """Use the language of a single one and a constant-cost fallback."""
    numeral = f'{n:b}'
    if '1' in numeral[1:]:
        return 1, 0
    return 0, len(numeral)


def main() -> int:
    """Check both path directions and a tuple with an unbounded later entry."""
    args = evidence_parser(__doc__).parse_args()
    depth, periods, limit = (1, 4, 128) if args.quick else (2, 7, 4096)
    print(f'paths through d={depth}, periods through d={periods}, n through {limit}')
    check = Checker(quiet=True)
    for d in range(1, depth + 1):
        for b in (2, 3, 6):
            for contract in (False, True):
                path(check, d, b, contract)
    for d in range(3, periods + 1):
        period(check, 2, 3**d, 2, {i for i in range(3**d) if i % 3})
        period(check, 3, 2**d, 1, {i for i in range(2**d) if i % 8 in (1, 3)})

    for n in range(2, limit + 1):
        if n % 3:
            y, _ = shortcut(n, 1)
            check.check(f'weak tuple at {n}', readouts(y) <= readouts(n))
            check.check(
                f'exception at {n}', (readouts(n) < (1, 0)) == (n & (n - 1) == 0)
            )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
