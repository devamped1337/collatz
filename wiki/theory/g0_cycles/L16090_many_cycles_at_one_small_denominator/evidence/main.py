"""Check the construction, prefix counts, and primitive moments in L16090.

Run from the repository root in its Python environment with
uv run --no-sync python wiki/theory/g0_cycles/L16090_many_cycles_at_one_small_denominator/evidence/main.py
Use integers and fractions on eleven small block schedules and all mixed
words through length eleven. With --quick use three schedules and length
eight. Allow a few seconds. These tests do not certify asymptotic rates.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd, isqrt, prod

from tools import Checker, evidence_parser

# Length, weight, main period, slot periods, shared factor, exact tuples.
CASES = (
    (5, 3, 2, (5,), 5, 6),
    (6, 4, 2, (17,), 17, 8),
    (5, 2, 4, (3,), 1, 48),
    (4, 2, 2, (7,), 7, 2),
    (8, 5, 2, (13,), 13, 210),
    (8, 5, 4, (3, 5), 1, 164),
    (7, 5, 2, (3, 5), 5, 0),
    (9, 6, 4, (3, 5), 1, 300),
    (8, 6, 2, (9,), 1, 18),
    (4, 2, 8, (3,), 1, 104),
    (6, 4, 4, (3,), 1, 136),
)


def carry(word: str) -> int:
    """Append bits to the affine numerator in departure order."""
    value = 0
    for i, bit in enumerate(word):
        if bit == '1':
            value = 3 * value + 2**i
    return value


def schedule(
    length: int,
    weight: int,
    r: int,
    periods: tuple[int, ...],
    shared: int,
    expected: int,
    check: Checker,
) -> tuple[int, int]:
    """Compare direct iteration and the sum of shorter periodic solutions."""
    x, y = 2**length, 3**weight
    g = r * prod(periods)
    n, k = g * length, g * weight
    slots = len(periods)
    m = length - 2 * slots

    def difference(d: int) -> int:
        return x**d - y**d

    extra = prod(difference(s) // difference(1) for s in periods)
    b = abs(difference(r)) * extra
    check.check('common multiple', difference(g) % b == 0)
    check.check('shared primes', gcd(extra, difference(1)) == shared)
    powers = [pow(3, u, b) for u in range(n + 1)]
    hits = []
    for v in range(1, n + 1):
        residue = pow(2, v, b)
        for u in range(v + 1):
            if (
                residue == powers[u]
                and 2 ** (10 * abs(length * u - weight * v)) <= b**length
            ):
                hits.append((v, u))
    check.check('strip through one period', hits == [(n, k)], str(hits))

    # Decompose the actual length n carry using one impulse per slot.
    impulses = sum(
        Fraction(2 ** (m + 2 * i) * 3 ** (slots - 1 - i) * y ** (s - 1), difference(s))
        for i, s in enumerate(periods)
    )
    choices = [
        ''.join(bits)
        for bits in product('01', repeat=m)
        if bits.count('1') == weight - slots
    ]
    marks = exact = 0
    for prefixes in product(choices, repeat=r):
        word = ''.join(
            prefixes[t % r] + ''.join('10' if t % s else '01' for s in periods)
            for t in range(g)
        )
        default = ''.join(prefix + '10' * slots for prefix in prefixes)
        site = Fraction(carry(word), difference(g))
        check.check(
            'periodic sum', site == Fraction(carry(default), difference(r)) + impulses
        )
        z = b * site
        check.check('slot units', z.denominator == 1 and gcd(z.numerator, extra) == 1)
        marks += 1
        if site.denominator == b:
            exact += 1
            # Directly walk the reduced numerator, including on the negative side.
            start = site.numerator
            current = start
            for i, bit in enumerate(word, 1):
                odd = current % 2
                if odd != int(bit):
                    check.check('departure parity', False, f'{n=}, {i=}')
                    break
                current = (3 * current + b) // 2 if odd else current // 2
                if current == start:
                    break
            check.check('least period', current == start and i == n)
    check.check('all tuples', marks == comb(m, weight - slots) ** r)
    check.check('exact denominator census', exact == expected, f'{n=}, {exact=}')
    return marks, exact


def low_window(
    rotations: set[str], k: int, b: int, determinant: int, check: Checker
) -> str:
    """Find the first eligible split by exponentiating the cost test."""
    n = len(next(iter(rotations)))
    t = (b - 1).bit_length() + 2
    p = Fraction(k, n)
    mass = p**k * (1 - p) ** (n - k)
    for word in sorted(rotations):
        if any(2 * word[-j:].count('1') > j for j in range(1, n + 1)):
            continue
        check.check('bounded height', 0 < carry(word) < 4 * determinant)
        bits = (word * (1 + t // n))[:t]
        prefix = Fraction(1)
        for j in range(t + 1):
            if (2 * prefix) ** n >= 2 ** ((t - j) * n) * mass**t:
                return bits
            if j < t:
                prefix *= p if bits[j] == '1' else 1 - p
    check.check('eligible window exists', False, f'{k=}, {b=}, {rotations=}')
    return ''


def row(n: int, k: int, check: Checker) -> int:
    """Recover the marked second moment by counting rotation classes."""
    determinant = 2**n - 3**k
    size = abs(determinant)
    factors = [d for d in range(1, isqrt(size) + 1) if size % d == 0]
    divisors = sorted(set(factors) | {size // d for d in factors})
    primitive = direct = marks = 0
    classes = []
    for sites in combinations(range(n), k):
        word = ''.join('1' if i in sites else '0' for i in range(n))
        common = gcd(carry(word), size)
        if word not in (word * 2)[1:-1]:
            primitive += 1
            direct += common**2
        rotations = {word[i:] + word[:i] for i in range(n)}
        if word == min(rotations):
            marks += len(rotations)
            classes.append((rotations, common))
    check.check('rotation counts', marks == comb(n, k))
    check.check('primitive fraction', 4 * primitive >= marks)

    mass = Fraction(k**k * (n - k) ** (n - k), n**n)
    jordan = {}
    moment = 0
    for d in divisors:
        jordan[d] = d**2 - sum(jordan[e] for e in jordan if d % e == 0)
        b = size // d
        if 2 * k <= n:
            t = (b - 1).bit_length() + 2
        else:
            base = max(2**n, 3**k)
            deleted = max(
                j for j in range(n) if j == 0 or (n + 1) ** n * base**j <= d**n
            )
            t = n - deleted
        windows = set()
        for rotations, common in classes:
            if common % d:
                continue
            if len(rotations) == n:
                moment += n * jordan[d]
            if 2 * k <= n:
                bits = low_window(rotations, k, b, determinant, check)
            else:
                word = next(
                    w
                    for w in sorted(rotations)
                    if all(n * w[:j].count('1') >= k * j for j in range(1, n + 1))
                )
                bits = word[:t]
                check.check('small suffix carry', carry(word[t:]) < d)
            check.check(
                'distinct representatives', len(bits) == t and bits not in windows
            )
            windows.add(bits)
        slack = 2 if 2 * k <= n else 1
        check.check('entropy count', len(windows) ** n * mass**t <= slack**n)
    check.check('primitive second moment', direct == moment, f'{n=}, {k=}')
    return marks


def main() -> int:
    """Run the complete or abbreviated grids."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    cases = CASES[:3] if args.quick else CASES
    totals = [schedule(*case, check) for case in cases]
    marks, exact = map(sum, zip(*totals, strict=True))
    limit = 8 if args.quick else 11
    words = sum(row(n, k, check) for n in range(2, limit + 1) for k in range(1, n))
    check.check('full mixed grid', words == 2 ** (limit + 1) - 2 - 2 * limit)
    print(f'Lengths through {limit}: {words} mixed words')
    print(f'{len(cases)} schedules: {marks} tuples, {exact} with exact denominator')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
