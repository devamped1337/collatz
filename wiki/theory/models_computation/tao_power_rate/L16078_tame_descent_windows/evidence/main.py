"""Check the block, periodic orbit, and growing path formulas of L16078.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16078_tame_descent_windows/evidence/main.py
Use integers with the repository evidence tools. Take five fixtures and
six growing rounds, or two fixtures and two rounds with --quick. Allow
a few seconds. Finite tests do not check definability or prove the limits.
"""

from __future__ import annotations

from math import gcd, lcm

from tools import Checker, evidence_parser


def affine(word: str) -> tuple[int, int, int]:
    """Return A,C,B for the composition (Ax+C)/B."""
    a, c, b = 1, 0, 1
    for digit in word:
        if digit == '1':
            a, c = 3 * a, 3 * c + b
        b *= 2
    return a, c, b


def controls(
    check: Checker,
    u: str,
    v: str,
    prefix: str,
    a: int,
    b: int,
    primes: tuple[int, ...],
    label: str,
) -> None:
    """Trace a rational cycle with its original common denominator."""
    word = u * a + v * b
    power, start, size = affine(word)
    den = size - power
    check.check(f'positive {label}', start > 0 and den > 0)
    check.check(f'integral at 2,3 {label}', gcd(6, den) == 1)
    for p in primes:
        check.check(f'integral at {p}, {label}', den % p == 1)

    # Compare at the two junctions with the pure fixed points.
    x = start
    for index, block in enumerate((u * a, v * b)):
        factor, offset, base = affine((u, v)[index])
        gap = base - factor
        check.check(
            f'future {label}, {index}', (x * gap - offset * den) % 2 ** len(block) == 0
        )
        for digit in block:
            if x % 2 != int(digit) or 3 * x < power:
                check.check(f'parity or minimum {label}', False)
                return
            x = (3 * x + den) // 2 if x % 2 else x // 2
        check.check(
            f'past {label}, {index}',
            (x * gap - offset * den) % 3 ** block.count('1') == 0,
        )
    check.check(f'period {label}', x == start)
    repeated = word * 2
    width = len(u) + len(v)
    check.check(
        f'prefix returns {label}',
        all(prefix in repeated[i : i + width] for i in range(len(word))),
    )


def growing(check: Checker, u: str, v: str, rounds: int, label: str) -> None:
    """Lift a finite prefix at two and compare real growth and ternary pasts."""
    av, cv, bv = affine(v)
    au, cu, bu = affine(u)
    check.check(f'opposite slopes {label}', av > bv and au < bu)
    first = next(j for j in range(1, 201) if av**j * au > bv**j * bu)
    blocks = [v * j + u for j in range(first, first + rounds)]
    word = ''.join(blocks)
    power, offset, size = affine(word)
    binary = -offset * pow(power, -1, size) % size
    real, den = 1, 1
    modulus = av * au
    ternary = 0
    half = pow(2, -1, modulus)
    expected = (au * cv + cu * (bv - av)) * pow(bu * (bv - av), -1, modulus) % modulus
    count = length = 0
    deficit = len(u) * v.count('1') - len(v) * u.count('1')
    check.check(f'positive deficit {label}', deficit > 0)
    for j, block in enumerate(blocks, 1):
        previous = real
        for digit in block:
            if binary % 2 != int(digit):
                check.check(f'binary lift {label}, {j}', False)
                return
            if digit == '1':
                binary = (3 * binary + 1) // 2
                real = 3 * real + den
                ternary = (3 * ternary + 1) * half % modulus
                count += 1
            else:
                binary //= 2
                ternary = ternary * half % modulus
            den *= 2
            length += 1
        check.check(f'growth {label}, {j}', real > previous * 2 ** len(block))
        check.check(f'ternary {label}, {j}', ternary == expected)
        gap = length * v.count('1') - count * len(v)
        check.check(f'frequency {label}, {j}', gap == j * deficit)
    check.check(f'prefix affine map {label}', real == power + offset and den == size)


def main() -> int:
    """Use fixed finite examples on different sets of primes."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    fixtures = (
        ('', (), 16, 1, 5),
        ('1', (5,), 19, 1, 16),
        ('11', (), 46, 1, 6),
        ('1', (5,), 31, 5, 32),
        ('110', (5, 7), 58, 1, 12),
    )
    rounds = 2 if args.quick else 6
    cases = fixtures[:2] if args.quick else fixtures
    print(f'{len(cases)} fixtures, {rounds} growing rounds per fixture')
    for marker, primes, m, a, b in cases:
        label = f'{marker!r}, {primes}, m={m}'
        r = '0' * (2 * len(marker) + 1) + marker
        modulus = lcm(*(p - 1 for p in primes))
        z = (2 * r.count('1') - len(r)) % modulus + 1
        u = r + '10' * m + '0' * z
        v = r + '110' * m
        check.check(
            f'u residues {label}', (len(u) - 1) % modulus == u.count('1') % modulus == 0
        )
        check.check(f'run residues {label}', (a - 1) % modulus == b % modulus == 0)
        controls(check, u, v, r, a, b, primes, label)
        growing(check, u, v, rounds, label)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
