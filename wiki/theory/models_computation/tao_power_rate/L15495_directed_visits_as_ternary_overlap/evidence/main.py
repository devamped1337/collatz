"""Test finite prefix decoding and the synchronization construction of L15495.

Use uv run --no-sync python and this path from the repository root.
Both modes take a few seconds or less. The full mode uses words through
length six and translations through 200 in absolute value. The quick
mode uses length four and translations through 32. All arithmetic is
exact. No run tests mutual singularity or forces a visit to one.
"""

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def coefficients(word):
    """Return the duration and numerator, evaluating the defining sum."""
    total = sum(word)
    remaining = total
    numerator = 0
    for i, gap in enumerate(word):
        remaining -= gap
        numerator += 3**i << remaining
    return total, numerator


def decode(n, total, numerator):
    gaps = []
    for j in range(n - 1, 0, -1):
        numerator -= 3**j
        gap = (numerator & -numerator).bit_length() - 1
        gaps.append(gap)
        numerator >>= gap
        total -= gap
    gaps.append(total)
    return tuple(reversed(gaps))


def check_words(limit, check):
    for n in range(1, limit + 1):
        words = set()
        for word in product(range(1, 5), repeat=n):
            total, m = coefficients(word)
            address = m * pow(2, -total, 3**n) % 3**n
            recovered = address * 2**total % 3**n + 3**n * (m // 3**n)
            if decode(n, total, recovered) == word:
                words.add(word)
        check.check(f'length {n} recovers all gap words', len(words) == 4**n)
    first = coefficients((3, 3, 1))
    second = coefficients((1, 4, 2))
    check.check(
        'equal duration and trits do not determine the two words',
        first == (7, 31) and second == (7, 85) and first[1] % 27 == second[1] % 27,
    )


def advance(x, count, steps):
    for _ in range(steps):
        if x & 1:
            x = 3 * x + 1
            count += 1
        x //= 2
    return x, count


def odd_path(y, length):
    gaps = []
    for _ in range(length):
        u = 3 * y + 1
        g = (u & -u).bit_length() - 1
        y = u >> g
        gaps.append(g)
    return y, tuple(reversed(gaps))


def synchronize(e, b):
    """Choose low bits, then recompute the paths on a positive lift."""
    y, free = 1, 1
    states = [advance(start, 0, e + 1) for start in (1 << e, (1 << e) + b)]
    previous = None
    while True:
        (x, i), (z, j) = sorted(states, key=lambda s: (s[1], s[0]))
        h = j - i
        c = z - 3**h * x
        if h == 0 and c == 0:
            break
        rank = (h, c == 0, abs(c))
        if previous is not None and rank >= previous:
            return False
        previous = rank
        if h:
            bits, residue = 1, int(c == 0 or c % 2 == 1)
        elif c % 2 == 0:
            bits, residue = 1, 0
        elif c == 1:
            bits, residue = 3, 4
        else:
            bits, residue = 2, 1 if c % 4 == 1 else 2

        # The free parameter increments y by 2^free and x by 3^i.
        t = (residue - x) * pow(3**i, -1, 2**bits) % 2**bits
        y += t << free
        free += bits
        states = [advance(x + 3**i * t, i, bits), advance(z + 3**j * t, j, bits)]

    y += (1 + abs(b)) << free
    end, v = odd_path(y, i)
    other, u = odd_path((y << e) + b, j)
    total_v, m_v = coefficients(v)
    total_u, m_u = coefficients(u)
    return (
        end == other
        and len(u) == len(v)
        and total_u == total_v + e
        and m_u + 3**i * b == m_v << e
        and (u == v) == (e == b == 0)
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    limit, bound, exponents = (4, 32, 4) if args.quick else (6, 200, 8)
    check_words(limit, check)
    for e in range(exponents + 1):
        passed = sum(
            synchronize(e, b) for b in range(-bound, bound + 1) if (2**e + b) % 2
        )
        check.check(
            f'all admissible shifts at exponent {e}', passed == bound + (e == 0)
        )

    for y, x, gaps, mass in [
        (3, 1, (4, 1), Fraction(9, 1024)),
        (-5, -5, (2, 1), Fraction(9, 64)),
        (1, 1, (), Fraction(1)),
    ]:
        n = len(gaps)
        total, m = coefficients(gaps)
        check.check(
            f'reversed word for {y} at {n} returns',
            odd_path(y, n) == (x, gaps)
            and (x << total) == m + 3**n * y
            and Fraction(3**n, 4**total) == mass,
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
