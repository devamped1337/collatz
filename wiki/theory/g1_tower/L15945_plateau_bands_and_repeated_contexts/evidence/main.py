"""Check block laws, carries, matched intervals and tile residues.

Run uv run --no-sync python wiki/theory/g1_tower/L15945_plateau_bands_and_repeated_contexts/evidence/main.py
from the repository root with Python and the shared tools.
Use --quick for smaller ranges. The full run takes a few seconds.
Finite identities do not verify the asymptotic estimates.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import accumulate, product

from tools import Checker, evidence_parser


def heads(bits: tuple[int, ...], depth: int, a: int) -> list[int]:
    """Solve the last divisibility condition and read the actual parity."""
    d = 3**depth
    modulus = 1 << (a * len(bits) + sum(bits))
    weights = accumulate(bits, initial=0)
    offset = sum(
        (1 << (a * j + b)) * pow(d, -j - 1, modulus)
        for j, b in zip(range(len(bits)), weights)
    )
    x = -(d - 2**depth) * offset % modulus
    values = [x]
    for bit in bits:
        for expected in [1] * depth + [0] * (a - depth + bit):
            if x % 2 != expected:
                raise ArithmeticError(f'wrong parity for {bits} at depth {depth}')
            x = (3 * x + 1) // 2 if expected else x // 2
        if (x << (a + bit)) != d * (values[-1] + 1) - 2**depth:
            raise ArithmeticError('block endpoint')
        values.append(x)
    return values


def carries(bits: tuple[int, ...], values: list[int], depth: int, a: int) -> int:
    """Force a two-column collision, then check every final truncation."""
    d = 3**depth
    b = list(accumulate(bits, initial=0))
    y = [x << count for x, count in zip(values, b)]
    checks = 0
    for left in range(1, len(bits)):
        # Use f=0 at both columns so the minimum in the row is zero.
        u, v = y[left + 1], -y[left]
        row = [(u << b[j]) + (v << b[j + 1]) for j in range(left)]
        c, rem = divmod(u * y[0] + v * y[1], d - 2**depth)
        if rem:
            raise ArithmeticError('nonintegral carry')
        for p in range(1, len(bits) + 1):
            total = d**p * c + sum(
                (row[k] << (a * k)) * d ** (p - 1 - k)
                for k in range(min(p, left))
            )
            if total % (1 << (a * p)) or (p >= left and total):
                raise ArithmeticError('carry congruence')
            checks += 1
    return checks


def reverse(depth: int, a: int, start: int, offsets: tuple[int, ...]) -> None:
    """Compare the transformed and original laws on rational earlier heads."""
    d = 3**depth
    previous = Fraction(start)
    scaled = previous
    slope, shift = Fraction(1), Fraction(0)
    for step, r in enumerate(offsets, 1):
        duration = a - r + step % 2
        s = Fraction(2**a, 2**duration)
        past = (2**duration * previous + 2 ** (depth - r)) / 3 ** (depth - r) - 1
        forcing = slope * s * Fraction(1, 2) ** r - 2 ** (a - depth) * shift
        slope *= s * Fraction(1, 3) ** r
        shift = slope - forcing
        new = slope * past + shift
        if 2**a * scaled != d * new + (d - 2**depth) * forcing:
            raise ArithmeticError('preceding depth')
        previous, scaled = past, new


def intervals(bits: tuple[int, ...], values: list[int], depth: int, a: int) -> int:
    """Expand a difference at two starts by maximal nonzero gaps."""
    d = 3**depth
    b = list(accumulate(bits, initial=0))
    checks = 0
    for s in range(1, len(bits)):
        end = len(bits) - s
        f = [(1 << b[j]) - (1 << (b[s + j] - b[s])) for j in range(end)]
        total = d**end * (values[0] - values[s])
        p = 0
        while p < end:
            if not f[p]:
                p += 1
                continue
            q = p + 1
            while q < end and f[q]:
                q += 1
            error = (d - 2**depth) * sum(
                (f[j] << (a * (j - p))) * d ** (q - j - 1) for j in range(p, q)
            )
            total += (error << (a * p)) * d ** (end - q)
            checks += 1
            p = q
        z = (values[end] << b[end]) - (values[-1] << (b[-1] - b[s]))
        if z == 0 or total != z << (a * end):
            raise ArithmeticError('gap expansion')
    return checks


def tiles(bits: tuple[int, ...], values: list[int], depth: int, a: int) -> int:
    """Recover both residues independently from the surrounding tiles."""
    d = 3**depth
    checks = 0
    for i in range(len(bits) + 1):
        for t in range(1, 4):
            for past in (False, True):
                count = (i if past else len(bits) - i) // t
                if not count:
                    continue
                modulus = (d if past else 2**a) ** (count * t)
                weight = total = 0
                for j in range(count):
                    start = i - (j + 1) * t if past else i + j * t
                    tile = bits[start : start + t]
                    correction = (d - 2**depth) * sum(
                        (1 << (a * k + sum(tile[:k]))) * d ** (t - k - 1)
                        for k in range(t)
                    )
                    if past:
                        exponent = -a * (j + 1) * t - weight - sum(tile)
                        total += d ** (j * t) * pow(2, exponent, modulus) * correction
                    else:
                        power = pow(d, -(j + 1) * t, modulus)
                        total -= (power * correction) << (a * j * t + weight)
                    weight += sum(tile)
                if (total - values[i]) % modulus:
                    raise ArithmeticError('tile residue')
                checks += 1
    return checks


def main() -> int:
    """Test all words at each selected depth."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    size = 4 if args.quick else 7
    words = rows = gaps = residues = paths = 0
    for depth in range(6, 9):
        a = (3**depth).bit_length() - 3
        for bits in product(range(2), repeat=size):
            values = heads(bits, depth, a)
            words += 1
            rows += carries(bits, values, depth, a)
            gaps += intervals(bits, values, depth, a)
            residues += tiles(bits, values, depth, a)
            for offsets in product((-1, 1), repeat=4):
                reverse(depth, a, values[0], offsets)
                paths += 1
    checker.check('parity and endpoints', words == 3 * 2**size)
    checker.check('carry truncations', rows == words * (size - 1) * size)
    checker.check('four preceding blocks', paths == 16 * words)
    checker.check('nonempty gaps', gaps > 0)
    checker.check('tile residues', residues == words * 2 * sum(size + 1 - t for t in range(1, 4)))
    print(f'{words} words, {rows} rows, {paths} paths, {gaps} gaps, {residues} residues')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
