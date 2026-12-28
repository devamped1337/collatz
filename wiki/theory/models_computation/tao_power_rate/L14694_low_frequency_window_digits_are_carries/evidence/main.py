"""Check the identity between window digits and carries on small cases.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14694_low_frequency_window_digits_are_carries/evidence/main.py
Allow one minute. With --quick the run takes a few seconds.

Every comparison uses Python integers. A frequency r modulo 2^n is stored
with the balanced residues Q_p = 2^n q_p. The checks are:

- clause (a) for every residue class of units modulo 3^L: the size of the
  carries, the first carry, the expansion of the unit and injectivity;
- clause (b) for every low frequency at every n through 35, and for seeded
  low frequencies with n through 400;
- that the size condition cannot be weakened from 4^L |q_j| < 1/2 to the
  same condition at L - 1;
- clause (c) for every unit modulo 3^L at five settings (n, j, L).

The cutoff 2^(theta n/2 - n^(4/5)) can be irrational. The program encloses it
between two integer powers and uses only frequencies below the lower end.
For the exhaustive range it checks that no integer lies in the enclosure.
"""

from __future__ import annotations

import random

from tools import Checker, evidence_parser


def balanced(x: int, modulus: int) -> int:
    """Return the representative of x in [-modulus/2, modulus/2)."""
    x %= modulus
    return x - modulus if 2 * x >= modulus else x


def valuation(x: int) -> int:
    """Return the exponent of three in a nonzero integer."""
    j = 0
    while x % 3 == 0:
        x //= 3
        j += 1
    return j


def cutoff(n: int, bits: int) -> tuple[int, int]:
    """Enclose the largest low |r|: return a safe value and an upper value."""
    scale = 2**bits
    # a is the least integer with a/scale >= n^(4/5)
    a = scale * n
    low, high = 0, a
    while low < high:
        mid = (low + high) // 2
        if mid**5 >= n**4 * scale**5:
            high = mid
        else:
            low = mid + 1
    a = low

    def largest(numerator: int) -> int:
        # the largest R with log_2 R <= theta n/2 - numerator/scale
        right = 3 ** (scale * n)

        def fits(size: int) -> bool:
            return size ** (2 * scale) * 4**numerator <= right

        top = 1
        while fits(top):
            top *= 2
        bottom = top // 2
        while bottom + 1 < top:
            mid = (bottom + top) // 2
            if fits(mid):
                bottom = mid
            else:
                top = mid
        return bottom

    return (largest(a), largest(a - 1))


def carries(u: int, length: int) -> list[int]:
    """Return c_0, ..., c_(length-1) for the unit u modulo 3^length."""
    out = []
    previous = 0
    power = 1
    for p in range(length):
        current = balanced(u * 4 ** (p + 1), 3 * power)
        out.append((current - 4 * previous) // power)
        previous = current
        power *= 3
    return out


def digits(r: int, n: int, count: int) -> tuple[list[int], list[int]]:
    """Return Q_0, ..., Q_count and the first count window digits of r."""
    modulus = 2**n
    step = 4 * pow(3, -1, modulus) % modulus
    residue = r % modulus
    big = []
    for _ in range(count + 1):
        big.append(balanced(residue, modulus))
        residue = residue * step % modulus
    out = []
    for p in range(count):
        digit, rest = divmod(4 * big[p] - 3 * big[p + 1], modulus)
        if rest:
            raise ValueError('a window digit is not an integer')
        out.append(digit)
    return (big, out)


def window(first: int, n: int) -> int:
    """Return the largest L with 4^L |q_j| < 1/2, where Q_j = first."""
    length = 0
    while 2 * 4 ** (length + 1) * abs(first) < 2**n:
        length += 1
    return length


def check_units(chk: Checker, length: int) -> None:
    """Check clause (a) for every unit modulo 3^length."""
    modulus = 3**length
    size = first = expansion = True
    seen = set()
    units = [u for u in range(modulus) if u % 3]
    for u in units:
        c = carries(u, length)
        size = size and all(abs(x) <= 3 for x in c)
        first = first and c[0] in (1, -1)
        total = sum(3**p * x * 4 ** (length - 1 - p) for p, x in enumerate(c))
        expansion = expansion and (total - u * 4**length) % modulus == 0
        seen.add(tuple(c))
    chk.check(f'carries modulo 3^{length} have size at most three', size)
    chk.check('the first carry is 1 or -1', first)
    chk.check('the carries expand the unit', expansion)
    chk.check('distinct units have distinct carries', len(seen) == len(units))


def test_frequency(r: int, n: int) -> tuple[bool, bool, bool, bool]:
    """Test clause (b) at one low frequency.

    The last entry tells whether the digit just past the window differs
    from the carry, for a window that ends where its condition fails.
    """
    j = valuation(r)
    first = 4**j * (r // 3**j)
    length = window(first, n)
    big, delta = digits(r, n, j + length + 1)
    modulus = 3 ** (length + 1)
    u = pow(2, -n, modulus) * first % modulus
    c = carries(u, length + 1)
    start = delta[:j] == [0] * j and delta[j] in (1, -1) and big[j] == first
    match = delta[j : j + length] == c[:length]
    # (10 L)^5 <= n^4 is the condition L <= n^(4/5)/10
    reach = length >= 1 and (10 * (length + 1)) ** 5 > n**4
    return (start, match, reach, delta[j + length] != c[length])


def check_low(chk: Checker, limit: int, runs: int) -> None:
    """Check clause (b) exhaustively for n <= limit and on seeded samples."""
    start = match = reach = complete = True
    count = beyond = 0
    for n in range(1, limit + 1):
        safe, upper = cutoff(n, 12 if n <= 32 else 15)
        complete = complete and safe == upper
        for size in range(1, safe + 1):
            for r in (size, -size):
                one, two, three, four = test_frequency(r, n)
                start, match, reach = start and one, match and two, reach and three
                beyond += four
                count += 1
    chk.check(f'the list of low frequencies is complete for n <= {limit}', complete)
    chk.check(f'first digits of {count} low frequencies', start)
    chk.check('window digits are carries while 4^L |q_j| < 1/2', match)
    chk.check('the window contains every L <= n^(4/5)/10', reach)
    chk.check('the next digit can differ from the carry', beyond > 0)
    if limit == 35:
        chk.check('the printed counts agree', (count, beyond) == (12616, 242))
    print(f'  the next digit differs from the carry at {beyond} of {count}')
    rng = random.Random(20261224)
    start = match = reach = True
    for _ in range(runs):
        n = rng.randint(60, 400)
        safe, _ = cutoff(n, 4)
        # choose the exponent of three first so that large j occur
        top = 0
        while 3 ** (top + 1) <= safe:
            top += 1
        j = rng.randint(0, top)
        r = 3**j * rng.randint(1, safe // 3**j) * rng.choice((1, -1))
        one, two, three, _ = test_frequency(r, n)
        start, match, reach = start and one, match and two, reach and three
    chk.check(f'{runs} seeded low frequencies with 60 <= n <= 400', start and match)
    chk.check('their windows contain every L <= n^(4/5)/10', reach)


def check_converse(chk: Checker, settings: tuple[tuple[int, int, int], ...]) -> None:
    """Check clause (c) for every unit modulo 3^L at each setting."""
    for n, j, length in settings:
        safe, _ = cutoff(n, 4)
        # 3^(j+L)/2 below the cutoff, and 4^(j+L) 3^L <= 2^n
        allowed = 3 ** (j + length) <= 2 * safe
        allowed = allowed and 4 ** (j + length) * 3**length <= 2**n
        modulus = 3**length
        good = True
        count = 0
        for u in range(modulus):
            if u % 3 == 0:
                continue
            count += 1
            core = balanced(pow(2, n, modulus) * pow(4, -j, modulus) * u, modulus)
            r = 3**j * core
            good = good and 0 < abs(r) <= safe and valuation(r) == j
            _, delta = digits(r, n, j + length)
            good = good and delta == [0] * j + carries(u, length)
        chk.check(f'setting n={n}, j={j}, L={length} is allowed', allowed)
        chk.check(f'all {count} units are realized there', good)


def main() -> int:
    """Run every check."""
    args = evidence_parser(__doc__ or 'Check window digits.').parse_args()
    chk = Checker()
    check_units(chk, 7 if args.quick else 10)
    check_low(chk, 30 if args.quick else 35, 200 if args.quick else 2000)
    settings = ((60, 3, 6), (80, 10, 7), (120, 20, 8), (200, 40, 6), (90, 0, 9))
    check_converse(chk, settings[:2] if args.quick else settings)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
